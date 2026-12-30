# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import unittest
from pathlib import Path

from factscan.validator import load_pack_file, validate_evidence_card, validate_pack

ROOT = Path(__file__).resolve().parent.parent


class FactscanSpecTests(unittest.TestCase):
    def test_regional_packs_valid(self) -> None:
        for fn in ("kr.json", "us.json"):
            pack = load_pack_file(ROOT / "packs" / fn)
            self.assertEqual(validate_pack(pack), [], f"pack failed: {fn}")

    def test_evidence_card_bans_binary_truth_and_enforces_fail_closed(self) -> None:
        bad_fake = {
            "schema_version": "factscan.evidence_card/0.1",
            "card_id": "c1",
            "evidence_state": "single_origin_cluster",
            "independent_origin_count": 1,
            "headline": "Test",
            "article_short_span": "short",
            "isFake": True,
            "coverage": {"status": "complete", "mode": "deterministic"},
            "provenance_signals": {"c2pa_status": "missing", "ocsp_checked": False, "domain_spoof_suspected": False},
            "disclaimer": "Observable provenance telemetry only; not a legal determination.",
            "receipt_id": "rcpt-1",
            "created_at": "2026-12-30T00:00:00Z",
        }
        self.assertTrue(any("non-goal" in e for e in validate_evidence_card(bad_fake)))

        bad_outage = dict(bad_fake)
        bad_outage.pop("isFake")
        bad_outage["coverage"] = {"status": "failed", "mode": "deterministic"}
        self.assertTrue(any("Fail-Closed" in e for e in validate_evidence_card(bad_outage)))

        good = dict(bad_outage)
        good["evidence_state"] = "indeterminate_due_to_outage"
        self.assertEqual(validate_evidence_card(good), [])


if __name__ == "__main__":
    unittest.main()
