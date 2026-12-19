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
professional play therapy services of UK-licensed therapist Adina Ciuche
(PTUK & BAPT).

## Current State

Implemented the full UK-English (`en-GB`) multi-page website for Bright Smile
Play Therapy and Adina Ciuche (`R-SITE-001`) on `ws-play-therapy-site/uk-practice-site`:

- Changed:
  - `site/index.html`: Home page introducing child-led play therapy for SEND
    children, Adina Ciuche (PTUK & BAPT), support areas (Autism & ADHD,
    communication/sensory needs, emotional regulation/anxiety, attachment/trauma/
    loss), delivery pathways, and getting-started steps.
  - `site/services.html`: Detailed Services page covering 1:1 in-person playroom
    sessions, school & SEN setting provision, UK-wide online parent/carer
    consultations, SEND focus areas, and playroom media.
  - `site/about.html`: About Adina Ciuche page covering therapeutic philosophy,
    PTUK & BAPT clinical standards, safeguarding/supervision, and family/SENCO
    collaboration.
  - `site/faqs.html`: Accessible FAQ accordion (`<details>`/`<summary>`) with
    progressive-enhancement Expand/Collapse All control.
  - `site/contact.html`: Contact & Referrals page with UK safeguarding notice and
    an interactive enquiry summary builder (client-side copy helper without
    fabricated contact addresses).
  - `site/css/styles.css` & `site/js/main.js`: Extended the warm sunlit palette
    (`R-DESIGN-001`) with multi-page navigation, split grids, FAQ accordions,
    contact enquiry form styles, progressive UI behaviour, and soft
    semi-transparent watercolour background layers (`mix-blend-mode: multiply` +
    gradient `mask-image`).
  - `site/assets/`: Added three 16:9 watercolour illustrations:
    `bg-play-nature.jpg`, `bg-playroom-toys.jpg`, and `bg-school-garden.jpg`.
  - `site/checks/check.py` & `site/README.md`: Extended headless Chromium checks
    to verify all five HTML pages across desktop and mobile viewports.
- Requirements:
  - `R-SITE-001` (`repo-validated`)
- Validated:
  - `/opt/playwright/venv/bin/python site/checks/check.py` ->
    `OK: verified 5 page(s) across desktop (1440x920), mobile (390x844) — 0 HTTP/console/page errors, <main> rendered, 0 horizontal overflow.`
  - `/opt/playwright/venv/bin/python site/checks/check.py http://127.0.0.1:8000/` -> `OK` against live local server.
  - Interactive Playwright check on `faqs.html` (Expand All toggle) and `contact.html` (Enquiry Summary builder) -> `INTERACTIVE_OK`.
  - `git diff --check` -> clean.
- Not validated:
  - Product-owner review on `http://localhost:8000/` and confirmation of
    Adina Ciuche's exact location, email, phone, and optional registration numbers.
- External state:
  - Local preview server running on `http://localhost:8000/` (serving updated `site/`).
- Uncommitted changes:
  - None after checkpoint commit.

## Next Resumable Task

1. Review the multi-page site on `http://localhost:8000/` and add any confirmed
   practice details (UK town/county, direct email, optional phone, registration
   numbers, or fees/age range) before integrating into `main` to deploy on
   GitHub Pages.
   Requirements: `R-SITE-001`
   Done means: product owner confirms copy/details and `ws-play-therapy-site/uk-practice-site`
   is integrated into `main` and pushed to `origin/main` (triggering GitHub Pages).
   Verification: `/opt/playwright/venv/bin/python site/checks/check.py` and
   `git diff --check`.
   Reopen if: additional pages, photos, or copy revisions are requested.

## Open Threads

- Confirm Adina Ciuche's exact UK town/county (for in-person sessions), contact
  email address, optional telephone number, age range served, and optional
  PTUK/BAPT registration numbers before merging to `main`.

## Document Index

- [`intake-dispositions.md`](intake-dispositions.md) — open when checking intake history for `play-therapy-site`.
