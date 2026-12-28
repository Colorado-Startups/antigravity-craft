# Contributing to Antigravity Craft

Thank you for helping build an open, honest, community-designed **Antigravity Craft**. Everyone follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## Work tracking

- **Feature or improvement mini-plans:** track on the [Antigravity Craft Project Board](https://github.com/orgs/Colorado-Startups/projects/67).
- **Bugs, fact corrections, and quick fixes:** open a [GitHub Issue](https://github.com/Colorado-Startups/antigravity-craft/issues).
- **Research ideas, physics debate, and 3D showcases:** post in [Discussions](https://github.com/Colorado-Startups/antigravity-craft/discussions).

## Submitting a pull request

1. Fork and branch from `main`.
2. Enable local hooks once per clone: `git config core.hooksPath .githooks`.
3. Run fast checks:
   ```bash
   python3 04_tools/voice_lint.py --self-test
   bash .claude/hooks/pm-check-voice.sh --self-test
   bash .claude/hooks/pm-guard-bypass.sh --self-test
   bash .githooks/pre-commit --self-test
   ```
4. Sign off every commit (`git commit -s`) to certify the Developer Certificate of Origin.
5. Open a pull request. Complete honest verification notes and keep zero em dashes and zero spaced en dashes.

## Honesty rules

- Strict physics honesty: solid-state ion-wind (EHD) pushes against air molecules and DOES NOT work in vacuum. Never conflate EHD with spacetime or gravity control.
- True propellantless / gravity-coupling lift remains unproven (Clock 3 hypothesis). Any anomaly must clear thermal, electrostatic, seismic, magnetic, and air-current null checks.
- High-voltage safety: document kV power-supply isolation, interlocks, and ozone ventilation on every EHD experiment.

## Licensing

Contributions enter under **CC0 1.0** for docs, specs, CAD, and 3D, and **CC0 1.0 OR 0BSD** for code. See [LICENSING.md](LICENSING.md).
