"""Check the built Pages artifact, including navigation and links to excluded files."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, path: Path):
        super().__init__()
        self.links = set()
        self.ids = set()
        self.canonical = ""
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs["href"]
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.add(attrs[key])


def main():
    site = Path("site")
    pages = {p.relative_to(site).as_posix(): Page(p) for p in site.rglob("*.html")}
    if "index.html" not in pages or not pages["index.html"].canonical:
        raise SystemExit("Missing site/index.html or its canonical URL. Build the site first.")

    # Resolve paths as a browser would on the project subpath, including the 404 page.
    base = urlsplit(pages["index.html"].canonical)
    errors = set()
    for source, page in pages.items():
        url = urljoin(base.geturl(), source)
        for link in page.links:
            target = urlsplit(urljoin(url, link))
            if target.netloc != base.netloc:
                continue
            if not target.path.startswith(base.path):
                errors.add(f"{source}: outside the Pages project: {link}")
                continue
            path = unquote(target.path.removeprefix(base.path))
            if not path or path.endswith("/"):
                path += "index.html"
            if not (site / path).is_file():
                errors.add(f"{source}: missing file: {link}")
            elif target.fragment and path in pages and unquote(target.fragment) not in pages[path].ids:
                errors.add(f"{source}: missing anchor: {link}")

    if errors:
        raise SystemExit("Built site link check failed:\n" + "\n".join(sorted(errors)))
    print(f"Checked internal links and anchors in {len(pages)} HTML files under {base.path}.")


if __name__ == "__main__":
    main()
