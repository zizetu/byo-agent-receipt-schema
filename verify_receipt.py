#!/usr/bin/env python3
"""Zero-dependency verifier for ticalasi.byo-receipt.v1 JSON receipts."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

REQUIRED_KEYS = {"schema", "mission_id", "agent_id", "created_utc", "payload", "payload_sha256"}
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")


def canonical_payload_sha256(payload: dict[str, Any]) -> str:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def verify_receipt(doc: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if not isinstance(doc, dict):
        return ["Receipt root must be a JSON object."]
    missing = REQUIRED_KEYS - set(doc.keys())
    extra = set(doc.keys()) - REQUIRED_KEYS
    if missing:
        errors.append(f"Missing required keys: {sorted(missing)}")
    if extra:
        errors.append(f"Unexpected keys: {sorted(extra)}")
    if doc.get("schema") != "ticalasi.byo-receipt.v1":
        errors.append("schema must equal 'ticalasi.byo-receipt.v1'")
    for key in ("mission_id", "agent_id", "created_utc"):
        val = doc.get(key)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"{key} must be a non-empty string")
    payload = doc.get("payload")
    digest = doc.get("payload_sha256")
    if not isinstance(payload, dict):
        errors.append("payload must be a JSON object")
    if not isinstance(digest, str) or not HEX64_RE.match(digest):
        errors.append("payload_sha256 must be a 64-character lowercase hex digest")
    elif isinstance(payload, dict):
        actual = canonical_payload_sha256(payload)
        if actual != digest:
            errors.append(f"payload_sha256 mismatch: expected {actual}, got {digest}")
    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: verify_receipt.py <receipt.json>", file=sys.stderr)
        return 2
    path = Path(argv[1])
    doc = json.loads(path.read_text(encoding="utf-8"))
    errors = verify_receipt(doc)
    if errors:
        for err in errors:
            print(f"INVALID: {err}", file=sys.stderr)
        return 1
    print(f"VALID: {doc['mission_id']} sha256={doc['payload_sha256']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
