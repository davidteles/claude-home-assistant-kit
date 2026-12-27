# Changelog

All notable changes to this project. Versions follow [semantic versioning](https://semver.org/); each entry links to its full release notes on GitHub, which also say how each change was tested.

## [0.3.2] — 2026-12-27

House rules for restarts and dropouts ([#13](https://github.com/davidteles/claude-home-assistant-kit/pull/13)).

- **House rules:** a new section, *Restarts and dropouts*: eight things to check in every automation, and how to handle each one. `/ha-review` now looks for them too.
- **Testing guide:** run each scenario across a restart and a dropout, give the test clock a fixed start time, and test on the oldest supported version and the one the house uses.
- **First-run checks blueprint:** it now has 7 scenario tests, on Home Assistant 2026.10.4 and 2026.12.3. No fault was found, so the blueprint itself is unchanged.
- **Housekeeping:** SDLC rules and an AI-agent guide ([#10](https://github.com/davidteles/claude-home-assistant-kit/pull/10)), Dependabot for the GitHub Actions ([#11](https://github.com/davidteles/claude-home-assistant-kit/pull/11)), and checks on Python 3.14 ([#12](https://github.com/davidteles/claude-home-assistant-kit/pull/12)). US spelling in the docs and skills.

_Upgrading:_ update the plugin in Claude Code. Nothing else to change.

## [0.3.1] — 2026-11-29

Docs only.

- **Trust and permissions**, a worked example and workflow checks ([#4](https://github.com/davidteles/claude-home-assistant-kit/pull/4)).
- **README:** *Remove it*, tested versions and links ([#5](https://github.com/davidteles/claude-home-assistant-kit/pull/5)).
- **"No config" is not "no control"**, three kinds of test, and reusable patterns ([#6](https://github.com/davidteles/claude-home-assistant-kit/pull/6)).
- **Testing guide:** an isolated instance by default, and a preflight before any live simulation ([#7](https://github.com/davidteles/claude-home-assistant-kit/pull/7)).
- **New `CHANGELOG.md`** with every release so far ([#8](https://github.com/davidteles/claude-home-assistant-kit/pull/8)).
- The plugin version in `.claude-plugin/plugin.json` is now 0.3.1.

## [0.3.0] — 2026-11-17

Lessons from a week of real use.

- Back up before changing anything.
- Presence automations: ignore phone-app blips, respect a **Guest at home** switch, and give each job **one owner** (not Apple Home *and* Home Assistant). Find who sent a command from the logbook context.
- Template traps: text `false` in automation variables is truthy; read state when a queued run starts; pair readings from two devices by time.
- Guided test sessions that the user starts, one step at a time; progress and rollback rules for shadow tests.
- Bump the version on every new file; a since-last-version note, a real-life check table, a review page and NEW / UPDATED badges.
- Check an OK (release, merge) hasn't already happened before asking for it.

## [0.2.0] — 2026-11-09

First public release.

- **Skills:** house rules (guardrails, naming, real testing, HomeKit Bridge hygiene), notification conventions, first-run feedback checks, the Now / Later / Ignore triage PDF, wall-tablet and phone dashboard design, statistics repair and backfill, small custom integrations.
- **Commands:** `/ha-review` (read-only, ranked health review), `/ha-checks`, `/ha-triage-pdf`.
- **Blueprint:** first-run feedback checks (import button in the README).

[0.3.2]: https://github.com/davidteles/claude-home-assistant-kit/releases/tag/v0.3.2
[0.3.1]: https://github.com/davidteles/claude-home-assistant-kit/releases/tag/v0.3.1
[0.3.0]: https://github.com/davidteles/claude-home-assistant-kit/releases/tag/v0.3.0
[0.2.0]: https://github.com/davidteles/claude-home-assistant-kit/releases/tag/v0.2.0
