# Requirements Register

This file is the project-level overview and index for accepted requirements.
Canonical detailed records belong under `engineering-docs/requirements/`.

## Current Requirements

### R-BOOT-001: Define Initial Requirements

Statement: Replace this bootstrap placeholder with the project's real purpose,
constraints, validation path, and accepted requirements.

Priority: current stabilization

Status: proposed

Implementation:

- `README.md`
- `REQUIREMENTS.md`

Validation:

- Future sessions can map active work to stable requirement IDs.

### R-DESIGN-001: Bright and Airy Visual Palette, Typography Colors, and Button Structure

Statement: Present a consistently bright, luminous, and airy visual theme with
soft daylight surfaces, breathable layout spacing, harmonious WCAG AA font
colors, and structured pill action buttons.

Priority: wanted

Status: manually validated

Canonical record:

- [`engineering-docs/requirements/product/R-DESIGN-001-bright-airy-palette.md`](engineering-docs/requirements/product/R-DESIGN-001-bright-airy-palette.md)

Implementation:

- `site/index.html`
- `site/css/styles.css`

Validation:

- `/opt/playwright/venv/bin/python site/checks/check.py` and visual verification across desktop and mobile viewports.
