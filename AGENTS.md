# AGENTS.md — Sysruna/factscan

`Sysruna/factscan` (`v0.1.0-spec`, `status: incubating`) defines the contract schemas, Strict Non-Goals, defamation-safe observation taxonomy, and regional Tier-0/Tier-1 source packs for provenance-first evidence collection.

## Stage-1 Execution Path
Runtime execution is incubated inside [`Sysruna/siftdex`](https://github.com/Sysruna/siftdex) (`siftdex.factscan`), exposed via `siftdex_factscan_artifact`, `siftdex_factscan_search`, and `POST /v1/factscan/scan` — avoiding duplicated SSRF/HTML scraping code before Stage-3 graduation (target reserved port `:8809`).

## Non-Negotiable Safety Invariants
1. Never emit `isFake` or binary true/false scores. Only emit observable states (`primary_aligned`, `primary_text_divergence`, `single_origin_cluster`, `no_additional_origin_in_window`, `indeterminate_due_to_outage`).
2. `headline_only` SQLite storage + `<= 120`-char `article_short_span` cap (never persist copyrighted news article bodies).
3. Fail-Closed outage semantics: `coverage.status == "failed"` -> `indeterminate_due_to_outage`.
