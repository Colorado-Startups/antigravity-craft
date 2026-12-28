# Security

## Scope

This repository holds open-source documentation, vision architecture, physics challenges, safety specs, CI workflows, and future planned hardware/CAD scripts and static browser viewer assets. There is no database, login flow, user tracking, or stored secret.

```mermaid
flowchart LR
  DEV["Commit + Local Hooks<br/>.githooks/ & .claude/hooks/"] --> CI["Required PR Checks<br/>ci-ok · voice-check · secret scan · DCO"]
  CI --> PUBLIC["Public Repo & Wiki<br/>Future static GitHub Pages viewer"]
```

## Reporting a vulnerability

Use [GitHub private vulnerability reporting](https://github.com/Colorado-Startups/antigravity-craft/security/advisories/new) first so only maintainers see the report, or email **paul@coloradostartups.org**. Never open a public issue for a suspected secret leak or an unsafe hardware hazard.

If you spot a committed secret, report its path without pasting its value. We treat exposed credentials as compromised and rotate them immediately. First reply goal: within seven days (no bug bounty).

## Physical lab safety

This project covers high-voltage (20 to 40 kV DC) electroaerodynamic rigs, ozone/NOx generation, and 77 K liquid nitrogen cryogenics. Every hardware spec enforces documented interlocks, current-limited supplies, bleed resistors, ventilation, oxygen-depletion monitoring, and pressure-relief warnings. Report safety hazards immediately via [GitHub private vulnerability reporting](https://github.com/Colorado-Startups/antigravity-craft/security/advisories/new) or email **paul@coloradostartups.org** (do not open a public issue).

## Controls in place

| Control | Scope | Implementation |
| --- | --- | --- |
| **Secret scanning** | Git history and PR diffs | `gitleaks` binary (`8.30.1`, SHA-256 verified) in `.github/workflows/secret-scan.yml` |
| **Branch protection** | Required checks on `main` | No direct push or force-push; squash-only merge after required CI checks pass |
| **Supply chain** | Action pinning and updates | Full commit SHA pins on every workflow `uses:`; weekly Dependabot updates |
| **Least privilege** | Workflow permissions | Top-level `contents: read`; write scope restricted to publish jobs only |
| **Local hooks** | Stdlib gates | `.githooks/pre-commit`, `.claude/hooks/`, and `04_tools/` |

## Known gaps

- **Single human maintainer:** GitHub does not let a PR author approve their own pull request, so CI checks plus independent AI review at pinned head SHA serve as the merge gate.
- **Client hooks are advisory for humans:** Local `--no-verify` skips client hooks only; server rulesets enforce checks on pull requests.

## Licensing

Owned content and designs are dedicated under `CC0 1.0` (`CC0 1.0 OR 0BSD` for code). See [LICENSING.md](LICENSING.md).
