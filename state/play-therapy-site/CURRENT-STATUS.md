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

Workstream registered on `ws-play-therapy-site/uk-practice-site` with canonical
requirement `R-SITE-001` (`accepted`).

- Product-owner decisions captured on `2026-12-19`:
  - Language: UK English (`en-GB`).
  - Practitioner: Adina Ciuche, UK-licensed play therapist registered with PTUK
    (Play Therapy UK) and BAPT (British Association of Play Therapists).
  - Delivery formats: in-person playroom sessions (local UK practice), school &
    SEN setting sessions, and UK-wide online parent/carer consultations.
  - Core focus areas: Autism & ADHD (neurodivergent-affirming support),
    communication/speech/sensory processing needs, emotional regulation/anxiety/
    life transitions, and attachment/trauma/bereavement support.
  - Layout: multi-page static website (`index.html`, `services.html`,
    `about.html`, `faqs.html`, `contact.html`) preserving the warm daylight
    design system (`R-DESIGN-001`).

## Next Resumable Task

1. Implement the UK-English multi-page website under `site/` and extend
   `site/checks/check.py` to verify all pages across desktop and mobile
   viewports.
   Requirements: `R-SITE-001`, `R-DESIGN-001`
   Done means: all five pages render cleanly in `site/` with zero browser errors
   or horizontal overflow, and `site/checks/check.py` + `git diff --check` pass.
   Verification: `/opt/playwright/venv/bin/python site/checks/check.py` and
   `git diff --check`.
   Reopen if: Adina Ciuche supplies updated location, contact, or credential
   details requiring copy edits.

## Open Threads

- Confirm Adina Ciuche's exact UK town/county (for in-person sessions), contact
  email address, optional telephone number, age range served, and optional
  PTUK/BAPT registration numbers before final live launch.

## Document Index

- [`intake-dispositions.md`](intake-dispositions.md) — open when checking intake history for `play-therapy-site`.
