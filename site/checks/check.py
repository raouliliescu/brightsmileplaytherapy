#!/usr/bin/env python3
"""Headless Chromium check for the static website under ``site/``.

Starts an ephemeral local HTTP server on ``127.0.0.1`` when no URL is given on
the command line, then verifies desktop (1440x920) and mobile (390x844)
rendering with zero HTTP/console/page errors and zero horizontal overflow.
A URL on the command line is checked exactly as given, so it may name a page
of a server that already runs: ``check.py http://127.0.0.1:8000/about.html``.
"""

from __future__ import annotations

import contextlib
import functools
import http.server
import pathlib
import sys
import threading
from typing import Iterator

try:
    from playwright.sync_api import Error as PlaywrightError
    from playwright.sync_api import sync_playwright
except ImportError as exc:
    raise SystemExit(
        "Playwright is required to run browser checks. Inside DevCapsule, run:\n"
        "  /opt/playwright/venv/bin/python site/checks/check.py"
    ) from exc

VIEWPORTS: tuple[tuple[str, int, int], ...] = (
    ("desktop", 1440, 920),
    ("mobile", 390, 844),
)


@contextlib.contextmanager
def serve_site(directory: pathlib.Path) -> Iterator[str]:
    """Serve ``directory`` on a free loopback port and yield the URL of its entry page.

    Each connection gets its own thread, so a connection that a browser opens
    ahead of need and leaves idle cannot hold back the requests behind it.
    """

    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, format: str, *args: object) -> None:
            return

    handler = functools.partial(QuietHandler, directory=str(directory))
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            yield f"http://127.0.0.1:{server.server_address[1]}/"
        finally:
            server.shutdown()


def run_checks(urls: list[str]) -> None:
    """Load each URL in ``urls`` across viewports and exit with every failure found."""
    errors: list[str] = []

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            for url in urls:
                for label, width, height in VIEWPORTS:
                    page = browser.new_page(viewport={"width": width, "height": height})
                    page.on("pageerror", lambda exc, v=label, u=url: errors.append(f"[{v} {u}] pageerror: {exc}"))
                    page.on(
                        "console",
                        lambda msg, v=label, u=url: (
                            errors.append(f"[{v} {u}] console.error: {msg.text}") if msg.type == "error" else None
                        ),
                    )
                    page.on(
                        "requestfailed",
                        lambda req, v=label, u=url: errors.append(
                            f"[{v} {u}] requestfailed: {req.url} ({req.failure})"
                        ),
                    )
                    page.on(
                        "response",
                        lambda res, v=label, u=url: (
                            errors.append(f"[{v} {u}] HTTP {res.status}: {res.url}") if res.status >= 400 else None
                        ),
                    )

                    try:
                        response = page.goto(url, wait_until="networkidle")
                        status = "no response" if response is None else str(response.status)
                        reached = response is not None and response.status < 400
                    except PlaywrightError as exc:
                        status = str(exc).splitlines()[0]
                        reached = False
                    if not reached:
                        errors.append(f"[{label} {url}] navigation failed: {status}")
                        page.close()
                        continue

                    title = page.title().strip()
                    if not title:
                        errors.append(f"[{label} {url}] document <title> is empty")

                    has_main = page.evaluate(
                        "() => { const main = document.querySelector('main'); return Boolean(main && main.innerText.trim().length > 0); }"
                    )
                    if not has_main:
                        errors.append(f"[{label} {url}] missing or empty <main> landmark")

                    overflow = page.evaluate(
                        "() => document.documentElement.scrollWidth > document.documentElement.clientWidth"
                    )
                    if overflow:
                        errors.append(f"[{label} {url}] horizontal overflow detected ({width}x{height})")

                    page.close()
        finally:
            browser.close()

    if errors:
        raise SystemExit("Browser checks failed:\n" + "\n".join(f"  - {item}" for item in errors))
    checked = ", ".join(f"{label} ({w}x{h})" for label, w, h in VIEWPORTS)
    print(f"OK: verified {len(urls)} page(s) across {checked} — 0 HTTP/console/page errors, <main> rendered, 0 horizontal overflow.")


def main() -> None:
    site_dir = pathlib.Path(__file__).resolve().parents[1]
    if len(sys.argv) > 1:
        run_checks([sys.argv[1]])
    else:
        html_pages = sorted(p.name for p in site_dir.glob("*.html"))
        if not html_pages:
            raise SystemExit(f"No HTML pages found under {site_dir}")
        with serve_site(site_dir) as base_url:
            run_checks([f"{base_url}{page}" for page in html_pages])


if __name__ == "__main__":
    main()
