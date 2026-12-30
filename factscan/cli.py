# SPDX-License-Identifier: Apache-2.0
"""Specification & Source-Pack validator CLI for Sysruna/factscan."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from factscan.validator import load_pack_file, validate_evidence_card, validate_pack


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="factscan", description="Validate FactScan source packs and evidence cards")
    sub = p.add_subparsers(dest="cmd", required=True)
    vp = sub.add_parser("validate-pack")
    vp.add_argument("path")
    vc = sub.add_parser("validate-card")
    vc.add_argument("path")

    args = p.parse_args(argv)
    if args.cmd == "validate-pack":
        errs = validate_pack(load_pack_file(args.path))
    else:
        errs = validate_evidence_card(json.loads(Path(args.path).read_text(encoding="utf-8")))
    if errs:
        for e in errs:
            print("ERROR:", e)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
