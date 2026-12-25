#!/usr/bin/env python3
"""Serve a remote HTTPS file over local HTTP, forwarding byte-range requests.

Some libraries that read indexed genomic files (pyBigWig, for example) link their
own HTTP client and ignore the session proxy environment, so a remote bigWig cannot
be opened directly even when the host is reachable with ordinary tooling. This shim
accepts range requests on localhost and forwards them upstream with urllib, which
does honour the proxy settings, so only the byte ranges the reader asks for are
transferred.

**A HEAD is forwarded as a HEAD.** An indexed-file reader usually begins with a HEAD to learn
the file's size. Forwarding that as a GET would download the whole file — for a whole-genome
bigWig, gigabytes — before a single range read, which is what this shim exists to avoid. The
upstream method mirrors the client's, and ``Content-Length`` is taken from the upstream
response rather than measured from a body that is never read.

Response bodies are streamed in chunks rather than buffered, so a large range does not have to
fit in memory.

Usage:
    python3 scripts/range_proxy.py --url https://host/path/file.bw --port 8099
then open http://127.0.0.1:8099/file in the reader.
"""

from __future__ import annotations

import argparse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

CHUNK = 1 << 20  # stream the body a megabyte at a time rather than buffering it whole


def make_handler(url: str):
    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def _forward(self, body: bool) -> None:
            headers = {}
            rng = self.headers.get("Range")
            if rng:
                headers["Range"] = rng
            # Mirror the client's method upstream. A HEAD must not become a GET, or a
            # metadata request downloads the entire remote file.
            method = "GET" if body else "HEAD"
            req = urllib.request.Request(url, headers=headers, method=method)
            try:
                with urllib.request.urlopen(req, timeout=120) as resp:
                    self.send_response(resp.status)
                    for key in ("Content-Type", "Content-Range", "Accept-Ranges"):
                        value = resp.headers.get(key)
                        if value:
                            self.send_header(key, value)
                    length = resp.headers.get("Content-Length")
                    if length:
                        self.send_header("Content-Length", length)
                    self.end_headers()
                    if body:
                        while True:
                            chunk = resp.read(CHUNK)
                            if not chunk:
                                break
                            self.wfile.write(chunk)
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
