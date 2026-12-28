# How to Contribute

1. **Features & improvements:** Pick a card from **[Project Board #67](https://github.com/orgs/Colorado-Startups/projects/67)** (`Ideas`, `Next`, `Doing`, `Done` + `Priority`).
2. **Bugs, fact corrections & quick fixes:** Open or claim an off-board [GitHub Issue](https://github.com/Colorado-Startups/antigravity-craft/issues).
3. **Ideas, null-test logs & sci-fi concepts:** Join [GitHub Discussions](https://github.com/Colorado-Startups/antigravity-craft/discussions).

## Local setup and checks

```bash
git config core.hooksPath .githooks
python3 04_tools/voice_lint.py --self-test
python3 04_tools/check_repo_integrity.py --self-test
python3 04_tools/check_repo_integrity.py
bash .claude/hooks/ac-check-voice.sh --self-test
bash .claude/hooks/ac-guard-bypass.sh --self-test
bash .githooks/pre-commit --self-test
```

Sign off every commit with `git commit -s` (DCO). Never push directly to `main`, never use `--no-verify`, keep `#001970` as the darkest ink floor, and include zero em dashes and zero spaced en dashes. All contributions enter under **CC0 1.0** (docs/CAD/3D) and **CC0 1.0 OR 0BSD** (code).
