"""Run Courier MVP on this computer using Python's standard library."""

import argparse
from pathlib import Path
import webbrowser
from wsgiref.simple_server import make_server

from app import create_app


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path.home() / "II-PRO-Courier" / "courier.sqlite3")
    parser.add_argument("--port", type=int, default=0, help="Local port, 0 selects a free port")
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()
    args.data.parent.mkdir(parents=True, exist_ok=True)
    with make_server("127.0.0.1", args.port, create_app(str(args.data))) as server:
        url = f"http://127.0.0.1:{server.server_port}/"
        print(f"Courier MVP: {url}", flush=True)
        print(f"Database: {args.data}", flush=True)
        if not args.no_browser:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
