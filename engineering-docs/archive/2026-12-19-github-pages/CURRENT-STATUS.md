# Workstream Archive Status: GitHub Pages

Name: `github-pages`

Start date: `2026-12-19`

Concluded: `2026-12-19`

Outcome: **Succeeded**

Delivery method: `direct-main` via `git merge --no-ff` from `ws-github-pages/deploy-workflow` into `main`

## Summary

Added `.github/workflows/deploy-pages.yml` to deploy `site/` automatically to
GitHub Pages on pushes to `main` (and via `workflow_dispatch`), and documented the
deployment workflow in `WORKFLOW-LOCAL.md`.

## Evidence

- `git diff --check`: clean.
- `/opt/playwright/venv/bin/python site/checks/check.py`:
  `OK: verified desktop (1440x920), mobile (390x844) — 0 HTTP/console/page errors, <main> rendered, 0 horizontal overflow.`
- Verified all asset references in `site/index.html` (`css/styles.css`, `js/main.js`) are relative so subpath hosting (`/<repo>/`) works without path rewriting.

## Residual Risks

- Repository GitHub Pages settings (**Settings -> Pages -> Source: GitHub Actions**) and repository visibility (Public on the free GitHub plan) must be enabled by the repository owner on GitHub.

## Permanent Records

- [`.github/workflows/deploy-pages.yml`](../../../.github/workflows/deploy-pages.yml)
- [`WORKFLOW-LOCAL.md`](../../../WORKFLOW-LOCAL.md)
- [`intake-dispositions.md`](intake-dispositions.md)
