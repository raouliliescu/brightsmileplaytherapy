# Workstream Current Status: Visual Theme

Name: `visual-theme`

Start date: `2026-12-19`

State: active

Definition read: local-first baseline (`WORKFLOW.md` `0.3.1`, `WORKFLOW-LOCAL.md`; no remote `coordination` branch yet)

Branch prefix: `ws-visual-theme/`

Current branch: `ws-visual-theme/bright-airy-palette`

Target branch: `main`

Delivery method: `direct-main` via `git merge --no-ff` under `WORKFLOW-LOCAL.md` local-first exception (pending human visual acceptance)

## Goal

Redesign the website's visual palette, typography colors, button structure, and
layout spacing so `site/` renders consistently bright, luminous, and airy across
desktop and mobile viewports.

## Current State

Implemented the bright and airy visual theme slice (`R-DESIGN-001`):

- Changed:
  - `site/css/styles.css`: replaced the starter grayscale/navy palette and
    `prefers-color-scheme: dark` override with a daylight-first luminous palette
    (`--bg: #fbfdff`, sunlit warm ivory `--bg-warm: #fffaf0`, sky-mist
    `--bg-sky: #eaf7fb`, breeze `--bg-muted: #f2f9fc`), softened ocean-slate
    typography tokens (`--ink-heading: #1b3b4f`, `--ink: #2f4c5f`,
    `--ink-muted: #506c7e`), ocean-teal + sunbeam accents (`--accent: #0c7783`,
    `--sun-accent: #f3a833`), translucent frosted sticky header, generous
    vertical rhythm/card padding, and pill-shaped buttons with circular icon
    badges (`.button-primary`, `.button-secondary`, `.button-ghost`).
  - `site/index.html`: set `<meta name="color-scheme" content="light">`, added
    warm sunbeam `.brand-mark`, structured action buttons with `.button-label` +
    `.button-icon` inline SVGs, and added a tertiary "Back to top" ghost pill
    action.
  - `site/README.md`: updated CSS layout summary to reflect the bright & airy
    theme.
- Requirements:
  - `R-DESIGN-001` (`repo-validated`)
- Validated:
  - `/opt/playwright/venv/bin/python site/checks/check.py` ->
    `OK: verified desktop (1440x920), mobile (390x844) — 0 HTTP/console/page errors, <main> rendered, 0 horizontal overflow.`
  - `/opt/playwright/venv/bin/python site/checks/check.py http://127.0.0.1:8000/`
    against live preview server -> `OK` on desktop (`1440x920`) and mobile
    (`390x844`).
  - WCAG 2.1 contrast check across all foreground/background token pairs -> all
    pass AA (`4.68:1` to `11.54:1`).
  - Visual screenshot inspection across desktop (even under OS dark-mode
    preference) and mobile viewports.
  - `git diff --check` -> clean.
- Not validated:
  - Human aesthetic review in the host browser (`http://localhost:8000/`).
- External state:
  - Local preview server running (`python3 -m http.server 8000 --bind 0.0.0.0 --directory site`, PID 476).
  - No Git `origin` remote configured yet; operating under `WORKFLOW-LOCAL.md`
    local-first exception.
- Uncommitted changes:
  - None after checkpoint commit.

## Next Resumable Task

1. Collect product-owner visual validation on `http://localhost:8000/`.
   Requirements: `R-DESIGN-001`
   Done means: either apply requested hue/spacing tweaks on
   `ws-visual-theme/bright-airy-palette`, or conclude the `visual-theme`
   workstream and integrate into local `main` via `git merge --no-ff`.
   Verification: `/opt/playwright/venv/bin/python site/checks/check.py` and
   `git diff --check`.
   Reopen if: the product owner requests palette, typography, or button
   adjustments.

## Open Threads

- Does the product owner want to keep this ocean-teal + warm-sunbeam daylight
  palette as final and merge `ws-visual-theme/bright-airy-palette` into `main`,
  or adjust any accent shade before replacing starter copy (`R-BOOT-001`)?

## Document Index

- [`intake-dispositions.md`](intake-dispositions.md) — open when checking intake history for `visual-theme`.
