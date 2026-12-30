<p align="center"><img src="assets/banner.svg" alt="Sysruna factscan banner" width="100%"></p>

# Sysruna / factscan (팩트스캔)

**출처 계보(Citation DAG)·1차 원문 대조(Primary-Source Diff)·C2PA 미디어 무결성 증거 카드 표준 스펙 및 국가별 공식 소스팩 저장소**

> **인큐베이션 상태 (`Sysruna/siftdex` 1단계 내장):** 본 저장소는 `Sysruna/factscan` 네임스페이스를 공식 선점하고 스키마(`evidence-card.v0.1`), 7대 비목표 원칙, `packs/{kr,us}.json` 및 승격 게이트를 관리합니다. 실제 1단계 실행 모듈은 중복 크롤링·SSRF 코드 방지를 위해 [`Sysruna/siftdex`](https://github.com/Sysruna/siftdex) (`siftdex.factscan`) 내부에 구현되어 있습니다(독립 승격 시 예약 포트 `:8809`).

[English README](README.md) · [에이전트 스펙 (`llms.txt`)](llms.txt) · [소개 페이지](https://www.sysruna.com/oss/factscan)

## 7대 절대 비목표(Non-Goals) 및 명예훼손 방지 원칙
1. **이진 `isFake` 또는 진실 점수 산출 금지** — `primary_text_divergence`, `single_origin_cluster`, `indeterminate_due_to_outage` 등 객관적 관측 상태만 출력합니다.
2. **언론사 신뢰도 등급표/블랙리스트 자동 생성 금지.**
3. **기사 본문 DB 영구 저장 금지** (`headline_only` + 최대 120자 짧은 스팬만 허용).
4. **소형 로컬 LLM 단독 진위 판별 금지** — 결정론적 원문 비교·인용 DAG·C2PA 서명 검증 우선.
5. **SNS 재업로드 스트립을 위변조로 오판 금지** (`provenance_likely_stripped_by_platform`).
6. **페이월/로그인/`robots.txt` 우회 금지.**
7. **단계별 KPI 통과 전 성급한 별도 서버 분리 금지** (`siftdex` 내 1단계 검증 후 승격).
