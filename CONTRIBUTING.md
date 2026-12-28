# Contributing to Antigravity Craft

Thank you for helping build an open, honest, community-designed exploration of silent, solid-state, field-propulsion flying craft. Everyone follows the [Code of Conduct](CODE_OF_CONDUCT.md).

```mermaid
flowchart LR
  FORK["Fork & branch from main<br/>enable .githooks + commit -s"] --> LOCAL["Fast local checks<br/>voice_lint · integrity · hooks"]
  LOCAL --> PR["Pull Request<br/>CI + pinned-SHA review"]
  PR --> MERGE["Squash merge to main<br/>Wiki & Board sync"]
```

## Ways to contribute

| Track | Folder | What helps most |
| --- | --- | --- |
| **Propulsion physics & null tests** | `01_vision/`, `02_challenges/` | Verify lab breakthroughs, sharpen error budgets, publish reproducible null runs |
| **Benchtop Kit CAD (planned)** | `03_hardware/mechanical_cad/` | Parametric `build123d` Open Propulsion & Null-Test Lab Core and 3 physical tiers |
| **EAD, torsion & MHD sims (planned)** | `03_hardware/` | Stdlib `--dry-run` electroaerodynamic, torsion-balance, and flux-pinning/MHD starters |
| **3D vision & web viewer (planned)** | `05_3d_vision/`, `viewer/` | Headless Blender scripts, provenance metadata, vendored Three.js explorer |
| **Fact checks & tooling** | `04_tools/`, `.github/` | Catch stale claims, tighten safety/null-test gates, improve cloud CI |

## Work tracking rules

- **Feature or improvement mini-plans:** track on [Project Board #67](https://github.com/orgs/Colorado-Startups/projects/67) (`Ideas`, `Next`, `Doing`, `Done` + `Priority`).
- **Bugs, fact corrections, and quick fixes:** open a GitHub Issue using one of the structured forms in `.github/ISSUE_TEMPLATE/`.
- **Architecture ideas, null-test logs, and sci-fi concepts:** post in [GitHub Discussions](https://github.com/Colorado-Startups/antigravity-craft/discussions).

## Open-source 3D and AI-disclosure policy

- Every submitted 3D model or CAD assembly must be compatible with **CC0 1.0** (`LICENSING.md`).
- Record every asset in `05_3d_vision/provenance.json` with `asset`, `tool`, `license`, `ai_generated`, and `source_notes`.
- Open CAD and 3D tools (`build123d`, `FreeCAD`, `OpenFOAM`, `SU2`, `Blender`) are preferred. Defer paid Meshy credits per Brand ToS 2.6.

## Submitting a pull request

1. Fork and branch from `main` using a prefix (`vision/`, `challenge/`, `cad/`, `sim/`, `viewer/`, `wiki/`, `tooling/`, `fix/`).
2. Enable local hooks once per clone:

   ```bash
   git config core.hooksPath .githooks
   ```

3. Run local checks:

   ```bash
   python3 04_tools/voice_lint.py --self-test
   python3 04_tools/check_repo_integrity.py --self-test
   python3 04_tools/check_repo_integrity.py
   bash .claude/hooks/ac-check-voice.sh --self-test
   bash .claude/hooks/ac-guard-bypass.sh --self-test
   bash .githooks/pre-commit --self-test
   ```

4. Sign off every commit (`git commit -s`) to certify the [Developer Certificate of Origin](https://developercertificate.org/).
5. Open a pull request and complete the checklist honestly.

## Honesty and safety rules

1. Zero em dashes and zero spaced en dashes everywhere.
2. Attribute every figure to a verified source, or label it a goal or horizon target.
3. Keep Clock 1 (operating today, 2026), Clock 2 (piloting or standing up, 2026 to 2028), and Clock 3 (5 to 20+ year horizon) strictly apart.
4. Pair every exotic propulsion claim with a conservation-of-momentum audit and null-test protocol.
5. Keep `#001970` as the darkest ink floor in `viewer/` and rendered docs.

## Licensing

Contributions enter under **CC0 1.0** for docs, specs, CAD, and 3D assets, and **CC0 1.0 OR 0BSD** for code. See [LICENSING.md](LICENSING.md) for third-party exceptions.
