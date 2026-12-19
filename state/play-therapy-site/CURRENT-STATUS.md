# Workstream Current Status: Play Therapy Site

Name: `play-therapy-site`

Start date: `2026-12-19`

State: active

Definition read: WORKFLOW.md@02914b52c231, WORKFLOW-LOCAL.md@fee704ce0f42

Branch prefix: `ws-play-therapy-site/`

Current branch: `ws-play-therapy-site/uk-practice-site`

Target branch: `main`

Delivery method: `direct-main` via `git merge --no-ff` (or GitHub PR; pending product-owner review)

## Goal

Build the Bright Smile Play Therapy multi-page website in UK English for children
with special educational needs and disabilities (SEND), presenting the
professional play therapy services of UK-licensed therapist Jane Doe
(PTUK & BAPT).

## Current State

Updated the UK-English (`en-GB`) multi-page website on
`ws-play-therapy-site/uk-practice-site` per product-owner feedback:

- Changed:
  - Renamed practitioner from Adina Ciuche to **Jane Doe** across all five
    pages (`site/index.html`, `site/services.html`, `site/about.html`,
    `site/faqs.html`, `site/contact.html`), `site/js/main.js`, and
    `site/README.md`.
  - Populated sample UK practice & contact details across the pages and footers:
    `14 Meadowbrook Lane, Guildford, Surrey GU1 4AB`,
    `enquiries@brightsmileplaytherapy.co.uk`, `07700 900412` (Ofcom-reserved
    placeholder range), `PTUK Reg. 20190482`, `BAPT Member 10482`, `Ages 3–14`,
    and added a pre-filled `mailto:` button alongside clipboard copy on
    `site/contact.html`.
  - Strengthened the semi-transparent watercolour background illustrations in
    `site/css/styles.css` (`opacity: 0.36–0.50` on desktop, `0.26` on mobile;
    `rgba(255, 255, 255, 0.88)` translucent cards).
- Requirements:
  - `R-SITE-001` (`repo-validated`)
- Validated:
  - `/opt/playwright/venv/bin/python site/checks/check.py` ->
    `OK: verified 5 page(s) across desktop (1440x920), mobile (390x844) — 0 HTTP/console/page errors, <main> rendered, 0 horizontal overflow.`
  - `/opt/playwright/venv/bin/python site/checks/check.py http://127.0.0.1:8000/` -> `OK` against live local server.
  - Visual screenshot verification (`home-desktop.png`, `contact-desktop.png`, `home-mobile.png`).
  - `git diff --check` -> clean.
- Not validated:
  - Product-owner review of the updated Jane Doe copy, sample contact details,
    and stronger background illustrations on `http://localhost:8000/`.
- External state:
  - Local preview server running on `http://localhost:8000/`.
- Uncommitted changes:
  - None after checkpoint commit.

## Next Resumable Task

1. Review the updated site on `http://localhost:8000/` and confirm whether to
   merge `ws-play-therapy-site/uk-practice-site` into `main` so GitHub Pages
   deploys the finished site.
   Requirements: `R-SITE-001`
   Done means: product owner confirms the preview and `ws-play-therapy-site/uk-practice-site`
   is integrated into `main` and pushed to `origin/main`.
   Verification: `/opt/playwright/venv/bin/python site/checks/check.py` and
   `git diff --check`.
   Reopen if: real practitioner details or further layout adjustments are requested.

## Open Threads

- Confirm whether the sample Jane Doe / Guildford contact details are intended for
  demonstration or will later be swapped for final live practice details.

## Document Index

- [`intake-dispositions.md`](intake-dispositions.md) — open when checking intake history for `play-therapy-site`.
