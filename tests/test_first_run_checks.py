"""Scenario tests: the real first_run_checks blueprint in a throw-away Home Assistant."""
from __future__ import annotations

import shutil
from pathlib import Path

import pytest
from pytest_homeassistant_custom_component.common import async_mock_service

from homeassistant.setup import async_setup_component

BLUEPRINT = Path(__file__).resolve().parent.parent / "blueprints/first_run_checks.yaml"


@pytest.fixture
def hass_config_dir(hass_tmp_config_dir: str) -> str:
    """Each test gets its own config folder."""
    return hass_tmp_config_dir


@pytest.fixture
async def checks(hass, freezer):
    """Load the blueprint with these features to check; returns the notes it posts."""
    freezer.move_to("2026-11-07 20:08:00+00:00")
    await hass.config.async_set_time_zone("Europe/Lisbon")

    async def _load(features: dict[str, str]) -> list:
        target = Path(hass.config.path("blueprints/automation/test/first_run_checks.yaml"))
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(BLUEPRINT, target)
        assert await async_setup_component(hass, "automation", {"automation": [{
            "alias": "Checks",
            "use_blueprint": {"path": "test/first_run_checks.yaml", "input": {"checks": features}},
        }]})
        await hass.async_block_till_done()
        assert hass.states.get("automation.checks").state == "on"
        return async_mock_service(hass, "persistent_notification", "create")
    return _load


async def test_an_automation_that_ran(hass, checks) -> None:
    notes = await checks({"automation.tank": "Did the tank alert arrive in time?"})
    hass.states.async_set("automation.tank", "on", {"friendly_name": "Tank - alert"})
    hass.bus.async_fire("automation_triggered", {"entity_id": "automation.tank", "name": "Tank - alert"})
    hass.bus.async_fire("automation_triggered", {"entity_id": "automation.not_in_the_list", "name": "Other"})
    await hass.async_block_till_done()
    assert len(notes) == 1
    assert notes[0].data["notification_id"] == "check_tank"
    assert notes[0].data["title"] == "🧪 Check: Tank - alert"
    assert "Just ran for real (Sat 07 Nov, 20:08)." in notes[0].data["message"]
    assert "Did the tank alert arrive in time?" in notes[0].data["message"]


@pytest.mark.parametrize("name", ["Tank alert", "tank_alert", "washer: big load"])
async def test_any_name_sent_with_the_event(hass, checks, name) -> None:
    notes = await checks({name: "Did it arrive?"})
    hass.bus.async_fire("checks_feature_ran", {"feature": name})
    await hass.async_block_till_done()
    assert [n.data["title"] for n in notes] == [f"🧪 Check: {name}"]


async def test_an_event_without_a_name_or_with_another_one(hass, checks) -> None:
    notes = await checks({"tank": "Did it arrive?"})
    hass.bus.async_fire("checks_feature_ran", {})
    hass.bus.async_fire("checks_feature_ran", {"feature": "washer"})
    await hass.async_block_till_done()
    assert notes == []


async def test_two_features_in_the_same_second_get_a_note_each(hass, checks) -> None:
    notes = await checks({"tank": "One?", "washer": "Two?"})
    for name in ("tank", "washer", "tank"):
        hass.bus.async_fire("checks_feature_ran", {"feature": name})
    await hass.async_block_till_done()
    assert sorted(n.data["notification_id"] for n in notes) == ["check_tank", "check_tank", "check_washer"]


async def test_no_features_yet(hass, checks) -> None:
    notes = await checks({})
    hass.bus.async_fire("automation_triggered", {"entity_id": "automation.tank"})
    await hass.async_block_till_done()
    assert notes == []
