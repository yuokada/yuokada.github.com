"""Check the generated GitHub Pages site without network access."""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


SITE_ROOT = "/build/html/"
INDEX = SITE_ROOT + "index.html"
SKILLS = SITE_ROOT + "skill.html"
TIMELINE = SITE_ROOT + "github-activity.html"
DEVELOPMENT_LOG = SITE_ROOT + "development-2026-autumn.html"

REDIRECTS = {
    "/index.html": INDEX,
    SITE_ROOT + "history.html": SITE_ROOT + "_history.html",
    SITE_ROOT + "history2.html": SITE_ROOT + "_history2.html",
    SITE_ROOT + "review/little_bets.html": SITE_ROOT + "bookreview.html",
    SITE_ROOT + "works/chef.html": INDEX,
    SITE_ROOT + "works/consul.html": INDEX,
}

NAVIGATION = {
    INDEX: {SKILLS, TIMELINE, DEVELOPMENT_LOG},
    SKILLS: {TIMELINE},
    TIMELINE: {DEVELOPMENT_LOG},
    DEVELOPMENT_LOG: set(),
}


class Page(HTMLParser):
    def __init__(self, root: Path, path: str):
        super().__init__()
        self.links: set[str] = set()
        self.stylesheets: set[str] = set()
        self.redirect: str | None = None
        self.feed((root / path.lstrip("/")).read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        href = attrs.get("href")
        if tag == "a" and href:
            self.links.add(href)
        elif tag == "link" and href and "stylesheet" in (attrs.get("rel") or "").split():
            self.stylesheets.add(href)
        elif tag == "meta" and (attrs.get("http-equiv") or "").lower() == "refresh":
            refresh = re.fullmatch(
                r"\s*\d+(?:\.\d+)?\s*;\s*url\s*=\s*(.+?)\s*",
                attrs.get("content") or "",
                re.IGNORECASE,
            )
            if refresh:
                self.redirect = refresh[1].strip("'\"")


def check_pages(root: Path) -> None:
    for path, destination in REDIRECTS.items():
        page = Page(root, path)
        if not page.redirect or urljoin(path, page.redirect) != destination:
            raise ValueError(f"{path}: expected a redirect to {destination}")
        if destination not in {urljoin(path, href) for href in page.links}:
            raise ValueError(f"{path}: missing fallback link to {destination}")
        if not (root / destination.lstrip("/")).is_file():
            raise ValueError(f"{path}: destination {destination} does not exist")

    for path, destinations in NAVIGATION.items():
        page = Page(root, path)
        missing = destinations - {urljoin(path, href) for href in page.links}
        if missing:
            raise ValueError(f"{path}: missing links to {', '.join(sorted(missing))}")

        local_stylesheets = set()
        for href in page.stylesheets:
            stylesheet = urlsplit(urljoin(path, href))
            if not (stylesheet.scheme or stylesheet.netloc):
                local_stylesheets.add(unquote(stylesheet.path))
        theme_stylesheet = SITE_ROOT + "_static/haiku.css"
        if theme_stylesheet not in local_stylesheets:
            raise ValueError(f"{path}: missing link to {theme_stylesheet}")
        for stylesheet in sorted(local_stylesheets):
            if not (root / stylesheet.lstrip("/")).is_file():
                raise ValueError(f"{path}: stylesheet {stylesheet} does not exist")


if __name__ == "__main__":
    try:
        check_pages(Path(sys.argv[1]))
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error
    print("Verified Pages navigation, legacy redirects, and stylesheets.")
