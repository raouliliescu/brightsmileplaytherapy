# Workstream Current Status: Visual Theme

Name: `visual-theme`

Start date: `2026-12-19`

State: active

Definition read: local-first baseline (`WORKFLOW.md` `0.3.1`, `WORKFLOW-LOCAL.md`; no remote `coordination` branch yet)

Branch prefix: `ws-visual-theme/`

Current branch: `ws-visual-theme/bright-airy-palette`

Target branch: `main`

Delivery method: `direct-main` via `git merge --no-ff` under `WORKFLOW-LOCAL.md` local-first exception (after human visual acceptance)

## Goal

Redesign the website's visual palette, typography colors, button structure, and
layout spacing so `site/` renders consistently bright, luminous, and airy across
desktop and mobile viewports.

## Current Task

1. Implement bright, airy daylight color palette, font color hierarchy, and
   pill-structured action buttons across `site/css/styles.css` and
   `site/index.html`.
   Requirements: `R-DESIGN-001`
   Done means: `:root` uses a luminous daylight palette without dark-mode
   override; font colors maintain WCAG AA contrast; buttons use airy pill
   geometry with structured label + directional icon; generous spacing and
   ambient surfaces create an open feel; `site/checks/check.py` passes on
   desktop and mobile.
   Verification: `/opt/playwright/venv/bin/python site/checks/check.py`,
   automated WCAG contrast verification, and visual inspection via Playwright
   screenshots + live preview on `http://localhost:8000/`.
   Reopen if: any text/button pair fails contrast, dark-mode media queries
   darken the site unexpectedly, or mobile viewport introduces horizontal
   overflow.

## Next Resumable Task

Validate the redesigned palette and button structure with the product owner on
`http://localhost:8000/`, adjust hues/spacing if requested, or integrate into
local `main` with `git merge --no-ff`.

## Open Threads

- `R-BOOT-001` (replacing starter copy and defining overall domain requirements)
  remains open for subsequent product-content workstreams; this workstream is
  intentionally scoped to the visual palette, typography colors, spacing, and
  button structure requested by the user.

## Document Index

- [`intake-dispositions.md`](intake-dispositions.md) — open when checking intake history for `visual-theme`.
