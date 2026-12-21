"""Capture a trusted loopback page with Python Playwright. No automatic setup."""

import argparse
from pathlib import Path
from urllib.parse import urlsplit


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("url", help="Local http://127.0.0.1:PORT/ page")
    cli.add_argument("ready", help="Exact visible text that indicates readiness")
    cli.add_argument("output", type=Path, help="New PNG file in an approved directory")
    cli.add_argument("--width", type=int, default=1280)
    cli.add_argument("--height", type=int, default=720)
    args = cli.parse_args()
    url = urlsplit(args.url)
    if (
        url.scheme != "http"
        or url.hostname != "127.0.0.1"
        or url.username is not None
        or url.password is not None
        or "\\" in args.url
    ):
        cli.error("Use an HTTP IPv4 loopback URL without credentials.")
    if args.output.suffix.lower() != ".png" or args.output.exists():
        cli.error("Choose a new PNG filename.")

    from playwright.sync_api import sync_playwright

    errors, blocked = [], []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        try:
            context = browser.new_context(
                viewport={"width": args.width, "height": args.height},
                service_workers="block",
            )

            def route_request(route):
                target = urlsplit(route.request.url)
                if (target.scheme, target.netloc) == (url.scheme, url.netloc):
                    route.continue_()
                else:
                    blocked.append(True)
                    route.abort()

            context.route("**/*", route_request)
            page = context.new_page()
            page.on("pageerror", lambda _: errors.append(True))
            response = page.goto(args.url, wait_until="domcontentloaded")
            if not response or not response.ok:
                raise SystemExit("Page navigation failed.")
            page.get_by_text(args.ready, exact=True).first.wait_for(state="visible")
            frame = page.screenshot(type="png")
            with args.output.open("xb") as out:
                out.write(frame)
            context.close()
        finally:
            browser.close()
    print(f"Page errors: {len(errors)}. Blocked requests: {len(blocked)}.")
    return int(bool(errors or blocked))


if __name__ == "__main__":
    raise SystemExit(main())
