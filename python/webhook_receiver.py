"""Receive Factory Crafted webhooks and verify the signature (standard library only).

    export FC_WEBHOOK_SECRET=whsec_your-secret
    python webhook_receiver.py          # listens on :8080

Every request carries:
    X-FC-Event      task.created | task.updated | task.deleted
    X-FC-Signature  sha256=<hex HMAC-SHA256 of the raw request body, key = your webhook secret>
"""
import hashlib
import hmac
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

SECRET = os.environ.get("FC_WEBHOOK_SECRET", "")


def verify(raw_body: bytes, signature_header: str, secret: str = SECRET) -> bool:
    expected = "sha256=" + hmac.new(secret.encode(), raw_body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature_header or "")


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if not verify(raw, self.headers.get("X-FC-Signature", "")):
            self.send_response(401)
            self.end_headers()
            return
        event = json.loads(raw)
        data = event["data"]
        # data["execution_id"] is the board id: use it to route events when you have several boards
        print(event["event"], "board", data.get("execution_id"), "task", data.get("id"), data.get("title"))
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    if not SECRET:
        raise SystemExit("Set FC_WEBHOOK_SECRET first")
    print("Listening on :8080")
    HTTPServer(("", 8080), Handler).serve_forever()
