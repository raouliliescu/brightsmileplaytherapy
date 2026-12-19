# brightsmileplaytherapy — Static Site

Plain semantic HTML5, modern CSS, and progressive-enhancement JavaScript with no
bundler or npm runtime dependencies.

## Preview Locally

From the repository root:

```bash
python3 -m http.server 8000 --bind 0.0.0.0 --directory site
```

Open `http://localhost:8000/` (inside DevCapsule:
`devcapsule host-open http://localhost:8000/`).

## Run Browser Checks

From the repository root:

```bash
/opt/playwright/venv/bin/python site/checks/check.py
```

Pass an explicit URL to check an already-running server. The check loads the
URL exactly as given, so it may name one page:

```bash
/opt/playwright/venv/bin/python site/checks/check.py http://127.0.0.1:8000/
```

## Layout

```text
site/
  index.html         Home page (UK play therapy overview)
  services.html      In-person, school/SEN & online services
  about.html         About Adina Ciuche, PTUK & BAPT credentials
  faqs.html          Parent, carer & SENCO frequently asked questions
  contact.html       Enquiry guidance & interactive summary builder
  css/styles.css     Design tokens (:root), responsive layout, warm daylight theme
  js/main.js         Progressive-enhancement JavaScript
  assets/            Watercolour background illustrations (nature, playroom, school)
  checks/check.py    Headless Chromium check across all pages and viewports
```
