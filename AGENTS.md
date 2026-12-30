# Antigravity Craft: Agent Instructions

Canonical guide for AI coding agents and automated contributors working in `Colorado-Startups/antigravity-craft`. [`CLAUDE.md`](CLAUDE.md) points here.

Parent region: **[Graviton Upland](https://github.com/Colorado-Startups/graviton-upland)** (live hub at [`graviton-upland.coloradostartups.org`](https://graviton-upland.coloradostartups.org)).

## Precedence

| Rule | Winner |
| --- | --- |
| House rules | Writing, gates, delegation, keys, and compute spend |
| Repo truth | `01_vision/falsifiability_and_null_test_standard.md`, `01_vision/three_clock_roadmap.md`, `00_project_system/MASTER_PLAN.md`, and `LICENSING.md` |
| Voice | Zero em dashes and zero spaced en dashes everywhere (prose, code, viewer, YAML, JSON) |

## Core rules (non-negotiable)

1. **Scientific honesty on line 1.** State plainly that true gravitational shielding and negative-mass antigravity are unproven in physics today. Never blur failed claims (EMDrive, vacuum Biefeld-Brown, Podkletnov shielding, Mach-Effect Thruster) or unreplicated claims (IVO Quantum Drive; BARRY-1 host satellite failed in Feb 2024 before turn-on) with proven propulsion physics.
2. **No em dashes, ever.** Replace with commas, semicolons, periods, or parentheses. Spaced en dashes are blocked across prose and code.
3. **Never invent a figure, institution, status, or quote.** Cite a verified dated source or label the number a goal or horizon target.
4. **Keep the three clocks apart.** Clock 1 (operating today, 2026), Clock 2 (piloting or standing up, 2026 to 2028), and Clock 3 (5 to 20+ year horizon) never blur.
5. **Mandatory null-test and safety gates.** Solid-state ion-wind (EHD) pushes against air molecules and produces zero thrust in vacuum. Every exotic propulsion claim requires a conservation-of-momentum audit and null-test budget. Hardware specs must document HV (20 to 40 kV DC) interlocks, OSHA ozone `0.1 ppm` 8-hr TWA / NIOSH `0.1 ppm` ceiling monitoring, 77 K LN2 oxygen-depletion ventilation and pressure relief, and FAA Part 107 / Part 194 SFAR No. 120 compliance.
6. **Canonical Colorado Startups Brand palette (`brand@v6.1.0`, Decisions 152 and 153).** `#001970` is the darkest ink floor anywhere in `viewer/` and rendered docs. Never use `#000`, `#000000`, `#000f`, `rgb(0,0,0)`, `black`, `#131A33`, or the CSS keyword `navy` (which resolves to `#000080`). On light grounds (`#FFFFFF`, `#F6F7FB`), use Red Rocks glow `#FD7276` for graphics/fills (`#001970` text on it at 5.71:1), State Red ink `#C3002F` (6.25:1 on white) for AA accent text/buttons, Violet Deep `#5636D6`, and Gold Deep `#8A6212`.
7. **Required footer lines.** Every public landing surface (`README.md`, `wiki/Home.md`, and future `viewer/index.html`) ends with `"a Colorado Startups project"` followed by `"A joint effort with Colorado Compute"`. Never call them a coalition or merge their marks.
8. **Cloud-first compute and $0 spend.** Keep heavy `build123d`, `FreeCAD`, `OpenFOAM`, `SU2`, and Blender Cycles jobs off local laptops; wire them into `.github/cloud-test.json`. Defer paid Meshy credits per Brand ToS 2.6. Spend `$0` across all lanes.

## Work tracking split

| Item | Where it lives | Content rule |
| --- | --- | --- |
| **Features & improvements** | [Project Board #67](https://github.com/orgs/Colorado-Startups/projects/67) (`Ideas`, `Next`, `Doing`, `Done` + `Priority`) | Session-sized mini-plans: outcome, scope and non-goals, dependencies, acceptance checks |
| **Bugs, errors, quick fixes** | GitHub Issues (off-board) | Bounded reproduction or evidence, expected vs actual, acceptance |
| **Open vision & research debate** | GitHub Discussions | Announcements, Ideas, Q&A, Show and tell |

## Git and pull requests

- Work on a dedicated branch off `origin/main` and sign off every commit (`git commit -s`, DCO).
- Enable local hooks once per clone: `git config core.hooksPath .githooks`.
- Never push directly to `main`, force-push, use `--no-verify`, or commit secrets.
- Every pull request passes `ci / ci-ok`, `voice-check`, `secret scan`, and `DCO`, plus 1 fresh independent AI review at pinned head SHA before squash merge (`--match-head-commit <sha>`). Poll checks via `gh pr view --json statusCheckRollup`, never hang on `gh pr checks --watch`.

## Commands

| Task | Command |
| --- | --- |
| Voice lint self-test | `python3 04_tools/voice_lint.py --self-test` |
| Integrity, ink-floor & dash check | `python3 04_tools/check_repo_integrity.py --self-test && python3 04_tools/check_repo_integrity.py` |
| Voice hook self-test | `bash .claude/hooks/ac-check-voice.sh --self-test` |
| Bypass guard self-test | `bash .claude/hooks/ac-guard-bypass.sh --self-test` |
| Pre-commit self-test | `bash .githooks/pre-commit --self-test` |
| Cloud jobs | `gh workflow run cloud-test.yml --ref <branch> -f script=<name>` |
