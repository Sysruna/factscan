# Changelog

All notable changes to **`Sysruna/factscan`** are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and Semantic Versioning.

## [0.1.0] - 2026-12-30
### Added
- Strict Non-Goals: zero binary isFake/truth scores, zero outlet blacklists, headline_only WAL + <=120-char span cap
- Defamation-safe taxonomy: primary_text_divergence, single_origin_cluster, indeterminate_due_to_outage
- Versioned KR/US Tier-0 official & Tier-1 wire source packs with Fail-Closed outage guarantees
- Stage-1 working pilot runtime incubated in Sysruna/siftdex (siftdex_factscan_artifact / POST /v1/factscan/scan)
- Byte-pinned `v0.2.2` shared contracts (`schemas/contracts/contracts.lock.json`) and CI conformance checks.
- Machine-readable AI discovery files (`AGENTS.md`, `llms.txt`, `llms-full.txt`, `CITATION.cff`, and `README.ko.md`).
- Automated supply-chain hardening (`.github/dependabot.yml` and pinned OpenSSF Scorecard workflow).
