# AI-driven API test generator — design

- **Artifacts:** `docs/generator-diagram.mmd` (Mermaid source) & `evidence/generator-diagram.png` (rendered architecture diagram)
- **Skill implementation:** `skills/api-test-generator/SKILL.md`
- **Deterministic replay demo:** `scripts/generator-demo.py` (`python scripts/generator-demo.py --feature FR04`)

## 1. Architectural Decisions & Rationale

1. **Multi-stage sequential pipeline (Stages A–G) vs. single-pass prompt:** A single LLM prompt loses intermediate reasoning and hallucinates status codes/schemas. Splitting into Stages A (Contract & Unknowns) → B (Equivalence Partitioning) → C (Sourced BVA) → D (State/Sequence) → E (Security) → F (Schema) → G (Consolidation) preserves traceability back to `api_specification.md` and `README.md`.
2. **Source Drift Guard (`source-manifest.json`):** Computes SHA-256 hashes of the spec and SUT source files before generation; if drift is detected, generation halts for re-analysis instead of reusing a stale suite.
3. **Uncertainty Handling (`UNSPECIFIED` → `BLOCKED`):** Requirements missing from the spec (28 cases) are routed into an Uncertainty Register and excluded from the passing Newman suite rather than fabricating implementation-derived oracles.
4. **Human Audit Gate placement:** Positioned *after* Stage G (`cases.original.json` + `corrections.proposed.json`) and *before* Postman rendering (`build-collection.cjs`). Human reviewers classify `VALID / INVALID / INCOMPLETE`, repair fixture aliasing (`cases.corrected.ai.json`), and add ≥5 extended cases per API (`cases.student.json`).
5. **JSON Provenance + Separated Deterministic Renderer & Isolated Executor:** Provenance is stored in structured JSON contracts; `build-collection.cjs` deterministically renders `postman/collection.json` (injecting central `X-Student-Id` pre-request script and mock examples), and `run-suite.cjs` runs against an isolated copy of `backend/` in `.runtime/` while verifying the original `database.sqlite` SHA-256 remains unchanged.

## 2. Architecture Diagram (`docs/generator-diagram.mmd` / `evidence/generator-diagram.png`)

```mermaid
flowchart TD
    subgraph S1["1. Source Ingestion & Drift Guard"]
        IN["Inputs: api_specification.md, README.md (SRS/SEC-01..07), Allocation M5 (FR-04, FR-11, FR-16)"]
        SL["Source Loader & Hasher<br/>(evidence/source-manifest.json)"]
        DRIFT{"Source SHA-256<br/>Drift Detected?"}
        BLOCK_DRIFT["BLOCKED: Re-analyze Spec<br/>(Do not reuse stale suite)"]
        IN --> SL --> DRIFT
        DRIFT -- "Yes" --> BLOCK_DRIFT
    end

    subgraph S2["2. AI Multi-Stage Design Pipeline (Stages A–G)"]
        ST_A["Stage A: Contract & Unknown Extractor<br/>(SPECIFIED vs IMPLEMENTATION_ONLY vs UNSPECIFIED)"]
        UNC["Uncertainty Register<br/>(UNSPECIFIED / CONFLICTING)"]
        BLK_CASE["BLOCKED / Exploratory Bucket<br/>(28 cases excluded from Newman pass)"]
        ST_BF["Stages B–F Designers<br/>B: Equivalence Partitioning | C: Sourced BVA<br/>D: State/Sequence | E: Security SEC-01..07 | F: Min Schema"]
        ST_G["Stage G: Consolidator & Contract Validator<br/>(>=35 cases/API, Scope Guard, Provenance JSON)"]
        ORIG["Draft Artifacts:<br/>cases.original.json + corrections.proposed.json"]

        DRIFT -- "No" --> ST_A
        ST_A -- "Unknown Oracle" --> UNC --> BLK_CASE
        ST_A -- "Grounded Contract" --> ST_BF --> ST_G --> ORIG
    end

    subgraph S3["3. Human Audit Gate & Student Extensions"]
        AUD["Human Reviewer<br/>Classify VALID / INVALID / INCOMPLETE<br/>Fix Fixtures (cases.corrected.ai.json)"]
        EXT["Extended Cases Authoring<br/>(>=5 cases/API -> cases.student.json)"]
        GATE{"All 105 AI Cases<br/>HUMAN_APPROVED?"}
        REWORK["Revise / Fix Invalid Fixtures<br/>(tests/fixture-corrections.json)"]

        ORIG --> AUD --> GATE
        EXT --> GATE
        GATE -- "No" --> REWORK --> AUD
    end

    subgraph S4["4. Deterministic Renderer, Isolated Executor & Evidence"]
        REN["Deterministic Renderer (build-collection.cjs)<br/>Postman Collection + X-Student-Id Pre-request + Mock Examples"]
        EXEC["Isolated Sandbox Executor (run-suite.cjs)<br/>Copy backend/ -> .runtime/ SQLite | Verify Original DB SHA-256"]
        EVID["Evidence Collector & CI/CD<br/>Newman HTML/JSON, SQLite Sidecar, Test_Cases.xlsx RTM,<br/>GitHub Issues (#1-#8), GitHub Actions (All-Pass & 1-Fail)"]

        GATE -- "Yes (105 Approved + 15 Extended)" --> REN --> EXEC --> EVID
        BLK_CASE -. "Tracked in RTM & Audit" .-> EVID
    end
```

## 3. Pseudocode

```text
load sources and compute hashes (evidence/source-manifest.json)
if source SHA-256 drift detected:
  block generation and require spec re-analysis
for each selected feature in [FR-04, FR-11, FR-16]:
  extract inputs, outputs, constraints and unknowns; save Stage A
  route UNSPECIFIED / CONFLICTING items to Uncertainty Register (BLOCKED)
  partition every meaningful parameter; save Stage B
  derive only sourced boundaries; save Stage C
  derive state transitions & read-after-write sequences; save Stage D
  map applicable security requirements (SEC-01..SEC-07); save Stage E
  separate specified schema from minimum derived schema; save Stage F
  consolidate cases with IDs, sources, oracle and provenance; save Stage G
validate unique IDs, min count (>=35/API), M5 scope, required fields
write cases.original.json and audit proposals (corrections.proposed.json)
wait for Human Audit Gate (classify VALID/INVALID/INCOMPLETE, repair fixtures, author >=5/API extensions)
if all 105 AI cases HUMAN_APPROVED and 15 extensions ready:
  deterministically render Postman collections (build-collection.cjs) with X-Student-Id header
  execute only on isolated .runtime/ SUT copy (run-suite.cjs); verify original DB SHA-256 unchanged
  collect Newman HTML/JSON, SQLite sidecar checks, RTM Excel, Bug Reports & CI/CD artifacts
```

## 4. Verification Replay

Run from `hw06-m5/`:

```powershell
python scripts/generator-demo.py --feature FR04
```

Outputs deterministic replay validation to `reports/generator-demo/FR04.json`.
