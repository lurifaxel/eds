#!/usr/bin/env python3
"""Serve a remote HTTPS file over local HTTP, forwarding byte-range requests.

Some libraries that read indexed genomic files (pyBigWig, for example) link their
own HTTP client and ignore the session proxy environment, so a remote bigWig cannot
be opened directly even when the host is reachable with ordinary tooling. This shim
accepts range requests on localhost and forwards them upstream with urllib, which
does honour the proxy settings, so only the byte ranges the reader asks for are
transferred.

Usage:
    python3 scripts/range_proxy.py --url https://host/path/file.bw --port 8099
then open http://127.0.0.1:8099/file in the reader.
"""

from __future__ import annotations

import argparse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def make_handler(url: str):
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def _forward(self, body: bool) -> None:
            headers = {}
            rng = self.headers.get("Range")
            if rng:
                headers["Range"] = rng
            req = urllib.request.Request(url, headers=headers, method="GET")
            try:
                with urllib.request.urlopen(req, timeout=120) as resp:
                    payload = resp.read() if body or not rng else resp.read()
                    self.send_response(resp.status)
                    for key in ("Content-Type", "Content-Range", "Accept-Ranges"):
                        value = resp.headers.get(key)
                        if value:
                            self.send_header(key, value)
                    self.send_header("Content-Length", str(len(payload)))
                    self.end_headers()
                    if body:
                        self.wfile.write(payload)
            except Exception as exc:  # pragma: no cover - network failure path
                self.send_error(502, str(exc))

        def do_GET(self) -> None:  # noqa: N802 - http.server API
            self._forward(body=True)

        def do_HEAD(self) -> None:  # noqa: N802 - http.server API
            self._forward(body=False)

        def log_message(self, *args) -> None:  # silence per-request logging
            return

    return Handler


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True)
    parser.add_argument("--port", type=int, default=8099)
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), make_handler(args.url))
    server.serve_forever()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
