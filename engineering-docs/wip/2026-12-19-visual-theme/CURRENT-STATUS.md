# Workstream Current Status: Visual Theme

Name: `visual-theme`

Start date: `2026-12-19`

State: active

Definition read: WORKFLOW.md@02914b52c231, WORKFLOW-LOCAL.md@3700a1fe2b09

Branch prefix: `ws-visual-theme/`

Current branch: `ws-visual-theme/bright-airy-palette`

Target branch: `main`

Delivery method: `direct-main` via `git merge --no-ff` or GitHub PR (pending human visual acceptance)

## Goal

Redesign the website's visual palette, typography colors, button structure, and
layout spacing so `site/` renders consistently bright, warm, luminous, and airy
across desktop and mobile viewports.

## Current State

Updated the bright and airy visual theme slice (`R-DESIGN-001`) to use warm
sunlit accents per product-owner feedback:

- Changed:
  - `site/css/styles.css`: shifted accents and surface undertones from cool
    ocean-teal to a warm sunlit palette — porcelain-ivory canvas
    (`--bg: #fffdf9`), golden honey & soft peach ambient hero glows
    (`--bg-sun: #fff4da`, `--bg-peach: #ffefe5`), warm champagne muted surface
    (`--bg-muted: #fdf7ef`), warm coral-terracotta primary accent & button
    gradient (`--accent: #c24829`, `#c74d2e -> #b33f22`), honey-amber eyebrow
    badge (`--sun-soft: #fff3d6`, `--sun-ink: #965008`), warm cocoa/sandstone
    typography (`--ink-heading: #2f231d`, `--ink: #4a3b32`,
    `--ink-muted: #6d5a4e`), and delicate almond borders (`--border: #f1e5d8`).
  - Preserved pill-structured action buttons (`site/index.html`,
    `site/css/styles.css`) and daylight-only `color-scheme: light`.
- Requirements:
  - `R-DESIGN-001` (`repo-validated`)
- Validated:
  - `/opt/playwright/venv/bin/python site/checks/check.py` ->
    `OK: verified desktop (1440x920), mobile (390x844) — 0 HTTP/console/page errors, <main> rendered, 0 horizontal overflow.`
  - `/opt/playwright/venv/bin/python site/checks/check.py http://127.0.0.1:8000/`
    against live preview server -> `OK` on desktop (`1440x920`) and mobile
    (`390x844`).
  - WCAG 2.1 contrast check across all warm foreground/background pairs -> all
    pass AA (`4.64:1` to `14.99:1`).
  - Visual screenshot verification across desktop and mobile viewports.
  - `git diff --check` -> clean.
- Not validated:
  - Human aesthetic confirmation of the warm accents on
    `http://localhost:8000/`.
- External state:
  - Local preview server running (`python3 -m http.server 8000 --bind 0.0.0.0 --directory site`, PID 476).
  - Git `origin` remote configured (`git@github.com:raouliliescu/brightsmileplaytherapy.git`) with `main`, `ws-visual-theme/bright-airy-palette`, and `coordination` pushed (ending the local-first no-remote condition in `WORKFLOW-LOCAL.md`).
- Uncommitted changes:
  - None after checkpoint commit.

## Next Resumable Task

1. Confirm product-owner visual acceptance of the warm palette on
   `http://localhost:8000/`.
   Requirements: `R-DESIGN-001`
   Done means: either apply further hue/button refinements on
   `ws-visual-theme/bright-airy-palette`, or conclude `visual-theme` and
   integrate into `main` (and push to `origin`).
   Verification: `/opt/playwright/venv/bin/python site/checks/check.py` and
   `git diff --check`.
   Reopen if: the product owner requests further palette or typography changes.

## Open Threads

- Confirm whether the warm coral-terracotta + honey-amber palette is ready to
  integrate into `main` so work can proceed to domain content (`R-BOOT-001`).

## Document Index

- [`intake-dispositions.md`](intake-dispositions.md) — open when checking intake history for `visual-theme`.
