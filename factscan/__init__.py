# SPDX-License-Identifier: Apache-2.0
"""Sysruna factscan — Provenance-First News & Media Evidence Specification (Stage-1 Incubating in Sysruna/siftdex)."""

__version__ = "0.1.0-spec"
__contracts_version__ = "0.2.2"
FORBIDDEN_TRUTH_KEYS = frozenset({"isFake", "is_fake", "truthScore", "truth_score", "verdict_fake"})
VALID_EVIDENCE_STATES = frozenset({
    "primary_aligned",
    "primary_text_divergence",
    "single_origin_cluster",
    "no_additional_origin_in_window",
    "indeterminate_due_to_outage",
})
