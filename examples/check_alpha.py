"""Check whether an extracted public Alpha ZIP can run Studio and Courier."""

from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
STATIC = ROOT / "ii_pro_ui" / "static"
REQUIRED = (
    "Start-Studio.cmd",
    "ii_pro_ui/__main__.py",
    "ii_pro_ui/static/index.html",
    "ii_pro_core/__init__.py",
    "ii_pro_school/__init__.py",
    "ii_pro_local/__init__.py",
    "ii_pro_team/__init__.py",
    "ii_pro_worker/__init__.py",
    "examples/courier-mvp/Start-Courier.cmd",
    "examples/courier-mvp/run_courier.py",
    "examples/courier-mvp/app.py",
    "examples/courier-mvp/courier_store.py",
)


class Assets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = set()

    def handle_starttag(self, tag, attrs):
        field = {"script": "src", "link": "href"}.get(tag)
        if field is None:
            return
        value = dict(attrs).get(field)
        if value:
            path = urlsplit(value).path
            if path.startswith("/assets/"):
                self.paths.add(path.lstrip("/"))


def main():
    if sys.version_info < (3, 12):
        print("Install Python 3.12 or newer, then run this check again.", file=sys.stderr)
        return 2

    missing = {path for path in REQUIRED if not (ROOT / path).is_file()}
    index = STATIC / "index.html"
    if index.is_file():
        assets = Assets()
        assets.feed(index.read_text(encoding="utf-8"))
        if not any(path.endswith(".js") for path in assets.paths):
            missing.add("Studio JavaScript reference in ii_pro_ui/static/index.html")
        if not any(path.endswith(".css") for path in assets.paths):
            missing.add("Studio CSS reference in ii_pro_ui/static/index.html")
        for path in assets.paths:
            if not (STATIC / path).is_file():
                missing.add(f"ii_pro_ui/static/{path}")

    if missing:
        print("This copy is incomplete. Download and extract the full project ZIP again.", file=sys.stderr)
        for path in sorted(missing):
            print(f"  Missing: {path}", file=sys.stderr)
        return 1

    print("Public Alpha files are present for Studio (Mock) and Courier MVP.")
    print("No account, cloud DevKit, model, or existing database is needed for these modes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
