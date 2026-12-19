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

### R-SITE-001: Bright Smile Play Therapy UK Multi-Page SEND Practice Website

Statement: Deliver a UK-English (`en-GB`) multi-page website under `site/`
offering play therapy services for children with special educational needs and
disabilities (SEND) from UK-licensed therapist Adina Ciuche (PTUK & BAPT).

Priority: gating

Status: repo-validated

Canonical record:

- [`engineering-docs/requirements/product/R-SITE-001-uk-play-therapy-site.md`](engineering-docs/requirements/product/R-SITE-001-uk-play-therapy-site.md)

Implementation:

- `site/index.html`, `site/services.html`, `site/about.html`, `site/faqs.html`, `site/contact.html`
- `site/css/styles.css`, `site/js/main.js`

Validation:

- `/opt/playwright/venv/bin/python site/checks/check.py` across all HTML pages and desktop/mobile viewports.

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
