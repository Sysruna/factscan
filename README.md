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

<!-- sysruna-ecosystem-v022 -->
## Sysruna Agent-Native Control Plane (31 Modular Repositories)

Every module in the **[Sysruna](https://github.com/Sysruna)** ecosystem is **100% standalone**, vendor-neutral, licensed under **Apache-2.0**, and shares **byte-pinned `v0.2.2` Draft 2020-12 JSON Schema contracts**, **RFC 9457 Problem Details**, and **stateless MCP `2026-07-28`**. Compose any subset independently or orchestrate **29 registered downstream services** behind [`Sysruna/ereon`](https://github.com/Sysruna/ereon) (`factscan` incubates Stage-1 inside `siftdex`).

- **Identity & Secrets**: [`ufq-id`](https://github.com/Sysruna/ufq-id) · [`safedok`](https://github.com/Sysruna/safedok) · [`sigpass`](https://github.com/Sysruna/sigpass)
- **Governance, Evaluation, Grants & Discovery**: [`rolemd`](https://github.com/Sysruna/rolemd) · [`vestmd`](https://github.com/Sysruna/vestmd) · [`agentapis`](https://github.com/Sysruna/agentapis) · [`toolskim`](https://github.com/Sysruna/toolskim) · [`gorigate`](https://github.com/Sysruna/gorigate) · [`spanproof`](https://github.com/Sysruna/spanproof) · [`seednow`](https://github.com/Sysruna/seednow) · [`factscan`](https://github.com/Sysruna/factscan)
- **Memory, Kinship & Routing**: [`memseal`](https://github.com/Sysruna/memseal) · [`wayve`](https://github.com/Sysruna/wayve) · [`fromfive`](https://github.com/Sysruna/fromfive) · [`folkdex`](https://github.com/Sysruna/folkdex)
- **Execution, Browser, Voice, KVM, Spatial & Alerts**: [`kaged`](https://github.com/Sysruna/kaged) · [`leowser`](https://github.com/Sysruna/leowser) · [`clearsip`](https://github.com/Sysruna/clearsip) · [`knokup`](https://github.com/Sysruna/knokup) · [`brefin`](https://github.com/Sysruna/brefin) · [`cellvane`](https://github.com/Sysruna/cellvane) · [`siftdex`](https://github.com/Sysruna/siftdex) · [`keyhelm`](https://github.com/Sysruna/keyhelm) · [`tiltmo`](https://github.com/Sysruna/tiltmo)
- **Orchestration, Stage, Intents, Intake & Settlement**: [`ereon`](https://github.com/Sysruna/ereon) · [`syncdok`](https://github.com/Sysruna/syncdok) · [`relaypad`](https://github.com/Sysruna/relaypad) · [`vroker`](https://github.com/Sysruna/vroker) · [`mimeroom`](https://github.com/Sysruna/mimeroom) · [`podtap`](https://github.com/Sysruna/podtap) · [`askbay`](https://github.com/Sysruna/askbay)

Indexes: [Portal (`www.sysruna.com/oss`)](https://www.sysruna.com/oss) · [Org Profile](https://github.com/Sysruna) · [OSS Benchmarks](https://github.com/Sysruna/.github/blob/main/docs/OSS_BENCHMARKS.md) · [`llms.txt`](https://www.sysruna.com/llms.txt) · [`llms-full.txt`](https://www.sysruna.com/llms-full.txt)
<!-- /sysruna-ecosystem-v022 -->
