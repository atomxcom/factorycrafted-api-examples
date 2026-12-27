import hashlib
import hmac

from webhook_receiver import verify


def sign(body: bytes, secret: str) -> str:
    return "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()


def test_valid():
    body = b'{"event":"task.created","data":{"id":1}}'
    assert verify(body, sign(body, "whsec_x"), "whsec_x")


def test_tampered_or_wrong_secret():
    body = b'{"event":"task.created","data":{"id":1}}'
    assert not verify(body + b" ", sign(body, "whsec_x"), "whsec_x")
    assert not verify(body, sign(body, "other"), "whsec_x")
    assert not verify(body, "", "whsec_x")
