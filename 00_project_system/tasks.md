# Tasks

*Canonical work ledger for Antigravity Craft. Features and improvements live as mini-plan cards on [Project Board #67 ("Antigravity Craft")](https://github.com/orgs/Colorado-Startups/projects/67) (`Ideas`, `Next`, `Doing`, `Done` + `Priority`). Bounded bugs, fact corrections, and quick fixes live in [GitHub Issues](https://github.com/Colorado-Startups/antigravity-craft/issues) (off-board). Lifecycle: [`task_protocol.md`](task_protocol.md).*

```mermaid
flowchart LR
  BOARD["Project Board #67<br/>15 mini-plan cards"] --> PR["Branch + Signed Commit<br/>CI + Pinned-SHA Review"]
  ISSUES["GitHub Issues (Off-Board)<br/>#8-#10, #14 bounded fixes"] --> PR
  PR --> DONE["Merged to main<br/>Wiki mirror via wiki.yml"]
```

## Active queue ([Project Board #67](https://github.com/orgs/Colorado-Startups/projects/67))

- **1 Done (`P0`):** Foundation, Governance, CC0 1.0 Licensing, Honesty Charter, Vision, CH-01..CH-10 & Wiki Plan
- **3 Next (`P0`):** Combined Benchtop Kit CAD Pack (`craft_chassis.py`), EAD Ionic-Wind & Ozone-Budget Starter, Open Torsion-Balance Null-Test Error-Budget Simulator
- **4 Next (`P1`):** YBCO/MHD Reality-Check Starter, Interactive Three.js 3D Explorer & Pages, Headless Blender Pipeline & Provenance, HV/Ozone/LN2 Safety Interlock Spec
- **1 Next (`P2`):** Acoustic-Metamaterial Quiet Propulsor Spec & 100 ft dBA Protocol
- **6 Ideas (`P2`/`P3` & `P1`):** Physical v0.1 bench demonstrator (`P1`), FAA Part 107 / Part 194 SFAR Roadmap, Open Telemetry Schema, OpenFOAM/SU2 Cloud CFD Bridge, Atmospheric MHD Trade Study, Gravitomagnetic Bounds & GR Metric Review

## Open bounded issues (off-board)

| Issue | Scope | Labels |
| --- | --- | --- |
| [#8](https://github.com/Colorado-Startups/antigravity-craft/issues/8) | Add `cloud-test.json` smoke job once `build123d` `craft_chassis.py` lands | `tooling`, `good first issue`, `P2` |
| [#9](https://github.com/Colorado-Startups/antigravity-craft/issues/9) | Re-verify 2027 CERN ALPHA-g laser-cooled `g_bar` and MIT/Whisper Aero benchmarks | `fact-correction`, `good first issue`, `P2` |
| [#10](https://github.com/Colorado-Startups/antigravity-craft/issues/10) | Add automated WCAG 2.2 AA and zero-console-error check when `pages.yml` lands | `accessibility`, `tooling`, `P2` |
| [#14](https://github.com/Colorado-Startups/antigravity-craft/issues/14) | Enable GitHub Pages (Actions source) once `viewer/` PR merges | `tooling`, `P2` |

## Seeded GitHub Discussions

- [#3 Announcements](https://github.com/Colorado-Startups/antigravity-craft/discussions/3): Welcome to Antigravity Craft (Graviton Upland)
- [#4 Ideas](https://github.com/Colorado-Startups/antigravity-craft/discussions/4): 5/10/20-year breakthroughs and scaling tiers
- [#5 Q&A](https://github.com/Colorado-Startups/antigravity-craft/discussions/5): Physics constraints, guardrails, and getting started
- [#6 Show and tell](https://github.com/Colorado-Startups/antigravity-craft/discussions/6): 3D renders, CAD, simulations, and bench prototypes

## Done ledger

| Date | Milestone | Outcome |
| --- | --- | --- |
| `2026-12-27` | Repository, Board #67 & Ruleset (`PR #2`) | Public `Colorado-Startups/antigravity-craft` created; ruleset `#30667345` (`ci / ci-ok`, `voice-check`, `secret scan`, `DCO`) active; Project Board #67 live (15 cards after deduplication); Discussions `#3` to `#6`; open Issues `#8`, `#9`, `#10`, `#14` (duplicate `#7` & `#13` closed) |
| `2026-12-27` | Hooks, Gates & Graviton Upland Governance (`PR #11`, `5f38c03`) | Renamed `pm-*` hooks to `ac-*`, added `check_repo_integrity.py`, templates, `cloud-test.yml`, and aligned Graviton Upland *(formerly Aero Plateau)* links |
| `2026-12-27` | Vision, Challenges & Visual Wiki (`PR #15`, `ccdc3f0`) | Shipped 5 `01_vision/` docs, `02_challenges/` (`CH-01` to `CH-10`, 5 headings each), and 8 visual `wiki/` pages; `wiki.yml` mirrored cleanly |
| `2026-12-30` | Zero-CDN Viewer, `pages.yml`, `03_hardware/` & `05_3d_vision/` (`feat/launch-blockers-viewer-and-specs`, draft PR pending) | Added vendored Three.js `0.170.0` 3D Explorer, `pages.yml`, `LICENSES/MIT-threejs.txt`, `craft_chassis.py`, `ead_and_torsion_sim.py`, `ybco_mhd_reality_check.py`, `generate_craft_scenes.py`, `provenance.json`, and CI dry-run/self-test steps (closes `#14`) |
