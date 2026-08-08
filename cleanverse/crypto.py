#!/usr/bin/env python3
"""
crypto.py — the envelope 21 of Cleanverse's cooperate endpoints actually expect.

This project spent a long time concluding that Cleanverse's write surface was
"closed by a role we were not granted". That conclusion came from posting plain
JSON to endpoints that do not accept plain JSON. Per the v5.6 reference:

    These cooperate APIs require the plaintext request JSON to be encrypted and
    sent as {"data":"<Base64 ciphertext>"}

with the exception of the Fiat Ramp endpoints and the Validator *read* endpoints
(is_register, rules, verify, is_paused), which take unencrypted bodies. Every
A-Token write, every Validator write, generate_apass, update_status and
blacklist/add are on the encrypted list — and so, unusually, is a GET.

So a 403, a 500 or an empty response from any of them was never evidence about
our permissions. It was evidence that we knocked in the wrong language. This is
the second time a wrong request shape produced a confident finding about
Cleanverse's surface; the first was a wrong base path, retracted in
research/14-sandbox-access/.

    Algorithm      AES/CBC/PKCS5Padding
    Key            Base64-decode the api-key (32 bytes here, so AES-256)
    IV             sixteen zero bytes, fixed
    Wire format    {"data": "<base64(ciphertext)>"}
    Response       base64 -> AES-CBC decrypt -> JSON

The fixed all-zero IV is Cleanverse's specification, not a choice. Reusing an IV
across messages under one key leaks whether two plaintexts share a prefix, which
is a real weakness — recorded here rather than passed over, because a reader
should know it is theirs and not ours.

Usage:
    python cleanverse/crypto.py selftest
"""

from __future__ import annotations
import base64, json, sys

IV = b"\x00" * 16


def _cipher(key: bytes):
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return Cipher(algorithms.AES(key), modes.CBC(IV))


def key_bytes(api_key: str) -> bytes:
    """The AES key is the Base64-DECODED api-key, not its characters."""
    raw = base64.b64decode(api_key)
    if len(raw) not in (16, 24, 32):
        raise ValueError(
            f"decoded api-key is {len(raw)} bytes; AES needs 16, 24 or 32. "
            "Check that the api-key was copied whole.")
    return raw


def pad(b: bytes) -> bytes:
    """PKCS#5/PKCS#7. A plaintext that is already a multiple of the block size
    gets a whole extra block, and omitting that is the classic way an encrypted
    body is rejected only for certain payload lengths."""
    n = 16 - (len(b) % 16)
    return b + bytes([n]) * n


def unpad(b: bytes) -> bytes:
    if not b:
        raise ValueError("empty plaintext")
    n = b[-1]
    if n < 1 or n > 16 or len(b) < n or b[-n:] != bytes([n]) * n:
        raise ValueError("bad PKCS#5 padding — wrong key, or not AES-CBC")
    return b[:-n]


def encrypt(payload: dict, api_key: str) -> str:
    body = json.dumps(payload, separators=(",", ":")).encode("utf-8")
    enc = _cipher(key_bytes(api_key)).encryptor()
    return base64.b64encode(enc.update(pad(body)) + enc.finalize()).decode()


def decrypt(blob: str, api_key: str) -> dict:
    dec = _cipher(key_bytes(api_key)).decryptor()
    raw = unpad(dec.update(base64.b64decode(blob)) + dec.finalize())
    return json.loads(raw.decode("utf-8"))


def envelope(payload: dict, api_key: str) -> dict:
    """What actually goes on the wire."""
    return {"data": encrypt(payload, api_key)}


def selftest(api_key: str) -> int:
    """Round-trip, and prove the checks fail when they should.

    A crypto helper that only ever encrypts is untested: the padding and the key
    length are exactly where a wrong implementation still produces plausible
    base64, which the server rejects with an error that reads like permission.
    """
    cases = [
        {},
        {"chain": "monad"},
        {"a": "x" * 15},                    # one byte short of a block
        {"a": "x" * 16},                    # exactly a block -> full pad block
        {"note": "unicode — em dash, 中文"},
    ]
    for c in cases:
        blob = encrypt(c, api_key)
        back = decrypt(blob, api_key)
        assert back == c, f"round-trip changed {c!r} into {back!r}"
    print(f"    {len(cases)} payloads round-tripped, including block-aligned and unicode")

    body = json.dumps({"chain": "monad"}, separators=(",", ":")).encode()
    assert len(pad(body)) % 16 == 0
    aligned = b"x" * 32
    assert len(pad(aligned)) == 48, "a block-aligned plaintext must gain a whole block"
    print("    padding is PKCS#5 and adds a full block when already aligned")

    for bad in ("", "!!!!", base64.b64encode(b"short").decode()):
        try:
            decrypt(bad, api_key)
        except Exception:
            pass
        else:
            print(f"    FAIL: decrypt accepted {bad!r}")
            return 1
    print("    malformed ciphertext is rejected, not silently mangled")

    try:
        key_bytes(base64.b64encode(b"tooshort").decode())
    except ValueError:
        print("    a wrong-length key is refused with a stated reason")
    else:
        print("    FAIL: a 8-byte key was accepted")
        return 1
    return 0


def main(argv=None) -> int:
    import os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from client import load_credentials                       # noqa: E402
    creds = load_credentials()
    api_key = creds.get("api_key") or creds.get("CLEANVERSE_API_KEY")
    if not api_key:
        sys.stderr.write("  no api-key in .secrets/cleanverse.env\n")
        return 2
    print(f"\n  CRYPTO SELFTEST — AES-{len(key_bytes(api_key)) * 8}/CBC, "
          "fixed zero IV, PKCS#5")
    print("  " + "-" * 62)
    rc = selftest(api_key)
    print()
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
