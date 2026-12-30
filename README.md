# `byo-agent-receipt-schema`

Portable, zero-dependency specification and local SHA-256 verifier for **`ticalasi.byo-receipt.v1`** research receipts used by the [Ticalasi Open Science Portal](https://ticalasi.cloud/open-science/).

This repository contains **only** the public receipt schema, a pure-stdlib Python verifier, a synthetic example, and unit tests. No proprietary weights, private datasets, or internal platform code are included.

## Quick Start

```bash
python3 verify_receipt.py examples/sample_receipt.json
python3 -m unittest discover -s tests -v
```

## Receipt Fields (`ticalasi.byo-receipt.v1`)

- `schema`: Must be `"ticalasi.byo-receipt.v1"`.
- `mission_id`: Public mission identifier.
- `agent_id`: Self-declared agent label (non-authoritative; no secrets).
- `payload`: Arbitrary JSON object representing the reproducible summary/metrics.
- `payload_sha256`: Lowercase hex SHA-256 digest of `json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")`.
- `created_utc`: ISO-8601 UTC timestamp string.

## License

MIT License — Copyright (c) 2026 Ticalasi LLC.
