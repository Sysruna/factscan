<p align="center"><img src="assets/banner.svg" alt="Sysruna factscan banner" width="100%"></p>

# Sysruna / factscan

**Provenance-First News & Media Evidence Scanner Specification, Citation-DAG Contracts & Regional Source Packs**

> **Incubation Status (Stage-1 in `Sysruna/siftdex`):** This repository reserves the `Sysruna/factscan` namespace and publishes the canonical JSON Schemas, `packs/{kr,us}.json`, Fail-Closed contracts, and graduation gates. Active Stage-1 execution runs inside [`Sysruna/siftdex`](https://github.com/Sysruna/siftdex) (`siftdex.factscan`) to avoid duplicating SSRF/HTML scraping engines prior to standalone graduation (reserved port `:8809`).

[한국어 README (README.ko.md)](README.ko.md) · [Agent Spec (`llms.txt`)](llms.txt) · [Evidence Schema](schemas/evidence-card.v0.1.schema.json) · [Showcase](https://www.sysruna.com/oss/factscan)

## 7 Strict Non-Goals (Hard Safety Boundaries)
1. **No binary `isFake` or truth percentage scores** — report observable divergence/clustering only (`primary_text_divergence`, `single_origin_cluster`, `indeterminate_due_to_outage`, etc.).
2. **No automated media outlet trustworthiness rankings or blacklists.**
3. **No copyrighted article body persistence** (`headline_only` SQLite storage + `<= 120`-char span limit).
4. **No local small-LLM (1.5B–3B) factuality adjudication** — rely on deterministic Primary-Source Diff, citation DAG, and C2PA crypto telemetry.
5. **No pixel-level deepfake hallucination guessing** where C2PA cryptographic provenance is stripped by social platforms (`provenance_likely_stripped_by_platform`).
6. **No paywall / authentication / `robots.txt` bypass.**
7. **No premature standalone microservice fork** until Stage-2/3 KPIs pass:

## 3-Stage Graduation Gate
| Stage | Milestones & KPI Gate | Runtime Location |
|---|---|---|
| **Stage 1 (Current)** | Pilot-tested `origin_dag`, `primary_diff`, `c2pa_status`, Fail-Closed `0%` leak | `Sysruna/siftdex` (`siftdex.factscan`) |
| **Stage 2** | Monthly external agent scans >= 500, F1 >= 0.85, daily corpus ops validated | Standalone opt-in profile |
| **Stage 3** | Independent `factscan` MCP `:8809` daemon promoted in `Sysruna/ereon` registry | `Sysruna/factscan` (`v1.0.0`) |
