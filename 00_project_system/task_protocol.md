# Task Protocol

Four-step lifecycle for every Antigravity Craft change.

```mermaid
flowchart LR
  P1["1 · Plan<br/>Card on Board #67 or bounded Issue"] --> P2["2 · Build<br/>Branch off main + commit -s"]
  P2 --> P3["3 · Verify<br/>voice_lint · integrity · CI · SHA review"]
  P3 --> P4["4 · Ship<br/>Squash merge + update tasks.md / Board #67"]
```

| Phase | Required actions |
| --- | --- |
| **1 · Plan** | Feature or improvement mini-plans go on [Project Board #67](https://github.com/orgs/Colorado-Startups/projects/67) (`Ideas`, `Next`, `Doing`, `Done` + `Priority`) with outcome, scope/non-goals, dependencies, and acceptance checks. Bugs, fact corrections, and quick fixes go to GitHub Issues off-board. |
| **2 · Build** | Branch off `origin/main`. Keep heavy `build123d`/`FreeCAD`/`OpenFOAM`/`SU2`/`Blender` builds in `.github/cloud-test.json` rather than local laptops. Sign off every commit (`git commit -s`). |
| **3 · Verify** | Run `voice_lint.py`, `check_repo_integrity.py`, and hook self-tests. Confirm Three-Clock separation, null-test and safety gates, `#001970` navy floor, and required two-line footer. Pass required CI checks plus 1 fresh independent AI review at pinned head SHA. |
| **4 · Ship** | Squash merge with `--match-head-commit <sha>`. Move Project Board #67 cards or close Issues, and add a dated row to [`tasks.md`](tasks.md). |
