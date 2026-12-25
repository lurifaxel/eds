"""Offline tests for the local byte-range shim.

An upstream HTTP server is started on localhost and the shim is pointed at it, so the tests
exercise real sockets but reach no external host. The upstream records every request it
receives, which is how the central property is checked: a client HEAD must arrive upstream as
a HEAD, never as a GET that downloads the whole file.
"""

from __future__ import annotations

import http.client
import os
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import range_proxy  # noqa: E402

PAYLOAD = bytes(range(256)) * 64  # 16,384 bytes


class _Upstream(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    seen: list[tuple[str, str | None]] = []
    bytes_sent = 0

    def _respond(self, body: bool) -> None:
        type(self).seen.append((self.command, self.headers.get("Range")))
        rng = self.headers.get("Range")
        if rng:
            start, end = rng.removeprefix("bytes=").split("-")
            chunk = PAYLOAD[int(start) : int(end) + 1]
            self.send_response(206)
            self.send_header("Content-Range", f"bytes {start}-{end}/{len(PAYLOAD)}")
        else:
            chunk = PAYLOAD
            self.send_response(200)
        self.send_header("Content-Type", "application/octet-stream")
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(len(chunk)))
        self.end_headers()
        if body:
            type(self).bytes_sent += len(chunk)
            self.wfile.write(chunk)

    def do_GET(self):  # noqa: N802
        self._respond(body=True)

    def do_HEAD(self):  # noqa: N802
        self._respond(body=False)

    def log_message(self, *args):
        return


class RangeProxyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.upstream = ThreadingHTTPServer(("127.0.0.1", 0), _Upstream)
        threading.Thread(target=cls.upstream.serve_forever, daemon=True).start()
        upstream_url = f"http://127.0.0.1:{cls.upstream.server_address[1]}/file"

        cls.shim = ThreadingHTTPServer(
            ("127.0.0.1", 0), range_proxy.make_handler(upstream_url)
        )
        threading.Thread(target=cls.shim.serve_forever, daemon=True).start()
        cls.port = cls.shim.server_address[1]

    @classmethod
    def tearDownClass(cls):
        cls.shim.shutdown()
        cls.upstream.shutdown()

    def setUp(self):
        _Upstream.seen = []
        _Upstream.bytes_sent = 0

    def _request(self, method: str, headers: dict | None = None):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        self.addCleanup(connection.close)
        connection.request(method, "/file", headers=headers or {})
        return connection.getresponse()

    def test_a_head_is_forwarded_as_a_head_and_transfers_no_body(self):
        # The bug this guards: forwarding HEAD as GET downloads the whole remote file just to
        # learn its size, which for a whole-genome bigWig is gigabytes.
        response = self._request("HEAD")
        self.assertEqual(response.status, 200)
        self.assertEqual(response.read(), b"")
        self.assertEqual(_Upstream.seen, [("HEAD", None)])
        self.assertEqual(_Upstream.bytes_sent, 0)

    def test_a_head_reports_the_upstream_content_length_not_a_measured_body(self):
        response = self._request("HEAD")
        self.assertEqual(response.getheader("Content-Length"), str(len(PAYLOAD)))

    def test_a_range_request_transfers_only_that_range(self):
        response = self._request("GET", {"Range": "bytes=10-19"})
        self.assertEqual(response.status, 206)
        self.assertEqual(response.read(), PAYLOAD[10:20])
        self.assertEqual(_Upstream.seen, [("GET", "bytes=10-19")])
        self.assertEqual(_Upstream.bytes_sent, 10)

    def test_the_content_range_header_is_passed_through(self):
        response = self._request("GET", {"Range": "bytes=0-3"})
        self.assertEqual(
            response.getheader("Content-Range"), f"bytes 0-3/{len(PAYLOAD)}"
        )
        self.assertEqual(response.getheader("Accept-Ranges"), "bytes")

    def test_a_plain_get_returns_the_whole_file(self):
        response = self._request("GET")
        self.assertEqual(response.status, 200)
        self.assertEqual(response.read(), PAYLOAD)

    def test_a_body_larger_than_one_chunk_is_streamed_intact(self):
        # PAYLOAD is smaller than CHUNK, so shrink CHUNK to force more than one iteration and
        # prove the loop reassembles the body rather than truncating at the first read.
        original = range_proxy.CHUNK
        range_proxy.CHUNK = 1024
        self.addCleanup(setattr, range_proxy, "CHUNK", original)
        response = self._request("GET")
        self.assertEqual(response.read(), PAYLOAD)


if __name__ == "__main__":
    unittest.main()
