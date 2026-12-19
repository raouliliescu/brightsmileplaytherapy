---
id: R-DESIGN-001
title: Bright and Airy Visual Palette, Typography Colors, and Button Structure
type: concrete-requirement
priority: wanted
status: manually validated
---

# R-DESIGN-001: Bright and Airy Visual Palette, Typography Colors, and Button Structure

## Statement

The website under `site/` must present a bright, luminous, and airy visual
identity (`color-scheme: light`) across desktop and mobile devices, using soft
warm-daylight background tones, warm coral-terracotta and honey-amber accents,
generous breathing room, softened high-contrast warm cocoa/sandstone typography
colors, and modern structured pill buttons with clear primary and secondary
hierarchy.

## Acceptance Signals

1. Background surfaces remain bright and luminous regardless of host OS
   dark-mode preference, avoiding dark-navy theme overrides.
2. Heading, body, muted text, and button labels satisfy WCAG AA contrast ratios
   against their respective surfaces while avoiding harsh pure-black ink.
3. Interactive buttons use a clean, airy component structure (pill geometry,
   label + directional indicator, subtle elevation and hover/focus states).
4. `/opt/playwright/venv/bin/python site/checks/check.py` passes with zero
   errors and zero horizontal overflow on desktop (`1440x920`) and mobile
   (`390x844`).

## Related Records

- Root overview: [`REQUIREMENTS.md`](../../../REQUIREMENTS.md)
- Archived workstream: [`engineering-docs/archive/2026-12-19-visual-theme/CURRENT-STATUS.md`](../../archive/2026-12-19-visual-theme/CURRENT-STATUS.md)
