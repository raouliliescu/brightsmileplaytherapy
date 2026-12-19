---
id: R-SITE-001
title: Bright Smile Play Therapy UK Multi-Page SEND Practice Website
type: concrete-requirement
priority: gating
status: repo-validated
---

# R-SITE-001: Bright Smile Play Therapy UK Multi-Page SEND Practice Website

## Statement

The website under `site/` must serve as the UK-English (`lang="en-GB"`) public
practice site for UK-licensed play therapist Adina Ciuche, supporting children
with special educational needs and disabilities (SEND) across dedicated pages
(`index.html`, `services.html`, `about.html`, `faqs.html`, `contact.html`) while
preserving the bright, warm, luminous daylight visual system (`R-DESIGN-001`).

## Acceptance Signals

1. All pages use natural UK English spelling and SEND/UK therapy terminology
   (e.g., *special educational needs and disabilities*, *personalised*,
   *centred*, *counselling*, *practising*, *programme*, *enquiry*, *SENCO*).
2. Dedicated pages cover:
   - **Home (`index.html`)**: warm welcome, overview of play therapy for SEND
     children, Adina Ciuche's UK registration (PTUK and BAPT), delivery options,
     and clear navigation to Services and Contact.
   - **Services (`services.html`)**: in-person playroom sessions, school & SEN
     setting sessions, UK-wide online parent/carer consultations, and support for
     Autism & ADHD (neurodivergent-affirming), communication/speech/sensory
     processing needs, emotional regulation/anxiety/transitions, and
     attachment/trauma/bereavement.
   - **About Adina (`about.html`)**: Adina Ciuche's child-led therapeutic ethos,
     PTUK & BAPT professional standards, safeguarding/supervision commitment,
     and how sessions partner with parents and schools.
   - **FAQs (`faqs.html`)**: clear, parent-friendly answers on how play therapy
     works for neurodivergent and SEND children, session structure,
     confidentiality, and getting started.
   - **Contact (`contact.html`)**: enquiry process for parents, carers, and
     schools, plus an interactive enquiry preparation helper without fabricating
     unconfirmed email addresses, phone numbers, or clinic street addresses.
3. All internal links between pages and shared assets (`css/styles.css`,
   `js/main.js`) use relative paths compatible with both `http://localhost:8000/`
   and GitHub Pages project subpaths.
4. `/opt/playwright/venv/bin/python site/checks/check.py` verifies every HTML
   page under `site/` with zero HTTP/console/page errors and zero horizontal
   overflow on desktop (`1440x920`) and mobile (`390x844`).

## Related Records

- Root overview: [`REQUIREMENTS.md`](../../../REQUIREMENTS.md)
- Visual design system: [`R-DESIGN-001`](R-DESIGN-001-bright-airy-palette.md)
- Active workstream: [`engineering-docs/wip/2026-12-19-play-therapy-site/CURRENT-STATUS.md`](../../wip/2026-12-19-play-therapy-site/CURRENT-STATUS.md)
