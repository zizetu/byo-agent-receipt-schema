import unittest
from verify_receipt import canonical_payload_sha256, verify_receipt


class TestVerifyReceipt(unittest.TestCase):
    def _sample(self):
        payload = {"metric": "demo_coverage", "value": 0.91, "synthetic": True}
        return {
            "schema": "ticalasi.byo-receipt.v1",
            "mission_id": "msm_demo_001",
            "agent_id": "local-verifier-demo",
            "created_utc": "2026-12-30T00:00:00Z",
            "payload": payload,
            "payload_sha256": canonical_payload_sha256(payload),
        }

    def test_valid_receipt(self):
        self.assertEqual(verify_receipt(self._sample()), [])

    def test_tampered_payload_rejected(self):
        doc = self._sample()
        doc["payload"]["value"] = 0.99
        self.assertTrue(any("mismatch" in e for e in verify_receipt(doc)))

    def test_bad_schema_rejected(self):
        doc = self._sample()
        doc["schema"] = "wrong.v0"
        self.assertTrue(any("schema" in e for e in verify_receipt(doc)))


if __name__ == "__main__":
    unittest.main()
