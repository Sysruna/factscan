# SPDX-License-Identifier: Apache-2.0
"""Zero-dependency validator for FactScan v0.1 Evidence Cards and Regional Source Packs."""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from factscan import FORBIDDEN_TRUTH_KEYS, VALID_EVIDENCE_STATES

_VALID_TIERS = {"tier0_official", "tier1_wire", "tier2_media"}
_DOMAIN_RE = re.compile(r"^[a-z0-9][a-z0-9.-]{1,250}\.[a-z]{2,24}$")


def validate_pack(pack: dict[str, Any]) -> list[str]:
    errs: list[str] = []
    if not isinstance(pack, dict):
        return ["pack must be a JSON object"]
    for req in ("pack_id", "version", "jurisdiction", "sources"):
        if req not in pack:
            errs.append(f"missing required key: {req}")
    sources = pack.get("sources")
    if not isinstance(sources, list) or len(sources) < 3:
        errs.append("sources must contain at least 3 entries")
        return errs
    seen: set[str] = set()
    for idx, src in enumerate(sources):
        dom = str(src.get("domain") or "").lower().strip()
        if not _DOMAIN_RE.match(dom):
            errs.append(f"sources[{idx}].domain invalid: {dom!r}")
        if dom in seen:
            errs.append(f"duplicate domain in pack: {dom}")
        seen.add(dom)
        if src.get("tier") not in _VALID_TIERS:
            errs.append(f"sources[{idx}].tier invalid: {src.get('tier')!r}")
        if not src.get("organization"):
            errs.append(f"sources[{idx}].organization empty")
    return errs


def validate_evidence_card(card: dict[str, Any]) -> list[str]:
    errs: list[str] = []
    if not isinstance(card, dict):
        return ["card must be JSON object"]
    bad_keys = set(card.keys()) & FORBIDDEN_TRUTH_KEYS
    if bad_keys:
        errs.append(f"non-goal violation (binary truth labels banned): {sorted(bad_keys)}")
    if card.get("schema_version") != "factscan.evidence_card/0.1":
        errs.append("schema_version must be 'factscan.evidence_card/0.1'")
    if card.get("evidence_state") not in VALID_EVIDENCE_STATES:
        errs.append(f"invalid evidence_state: {card.get('evidence_state')!r}")
    span = str(card.get("article_short_span") or "")
    if len(span) > 120:
        errs.append(f"article_short_span exceeds 120-char copyright safety cap ({len(span)})")
    cov = card.get("coverage") or {}
    if cov.get("status") == "failed" and card.get("evidence_state") != "indeterminate_due_to_outage":
        errs.append("Fail-Closed violation: coverage.status=='failed' must emit indeterminate_due_to_outage")
    if len(str(card.get("disclaimer") or "")) < 20:
        errs.append("disclaimer must be present and >= 20 chars")
    return errs


def load_pack_file(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))
