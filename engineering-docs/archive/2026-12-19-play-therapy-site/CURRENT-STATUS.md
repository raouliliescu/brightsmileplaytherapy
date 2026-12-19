# Workstream Archive Status: Play Therapy Site

Name: `play-therapy-site`

Start date: `2026-12-19`

Concluded: `2026-12-19`

Outcome: **Succeeded**

Delivery method: `direct-main` via `git merge --no-ff` from `ws-play-therapy-site/uk-practice-site` into `main`

## Summary

Delivered the UK-English (`en-GB`) multi-page website under `site/`
(`index.html`, `services.html`, `about.html`, `faqs.html`, `contact.html`,
`css/styles.css`, `js/main.js`, and `assets/`) for Bright Smile Play Therapy,
presenting UK-licensed therapist Jane Doe (PTUK Reg. 20190482 & BAPT Member
10482) with sample UK practice/contact details (`14 Meadowbrook Lane,
Guildford, Surrey GU1 4AB`, `enquiries@brightsmileplaytherapy.co.uk`,
`07700 900412`) and semi-transparent watercolour background illustrations of
playing children in nature, a sunlit playroom, and a UK school sensory garden
(`R-SITE-001`, `R-DESIGN-001`).

## Evidence

- `/opt/playwright/venv/bin/python site/checks/check.py`:
  `OK: verified 5 page(s) across desktop (1440x920), mobile (390x844) — 0 HTTP/console/page errors, <main> rendered, 0 horizontal overflow.`
- Interactive Playwright check on `faqs.html` (`#toggle-all-faqs`) and
  `contact.html` (`#enquiry-builder` + `#email-enquiry-btn` `mailto:`).
- Visual screenshot inspection across desktop and mobile viewports.
- Product-owner approval (`merge`) on `2026-12-19`.
- `git diff --check`: clean.

## Residual Risks

- The site currently displays sample practitioner details (`Jane Doe`,
  `Guildford, Surrey`, `07700 900412`, `enquiries@brightsmileplaytherapy.co.uk`,
  sample PTUK/BAPT numbers) requested by the product owner; open a new
  workstream when swapping in final live practice details.

## Permanent Records

- [`REQUIREMENTS.md`](../../../REQUIREMENTS.md)
- [`R-SITE-001`](../../requirements/product/R-SITE-001-uk-play-therapy-site.md)
- [`intake-dispositions.md`](intake-dispositions.md)
