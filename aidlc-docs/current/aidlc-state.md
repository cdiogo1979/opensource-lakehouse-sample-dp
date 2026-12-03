# AI-DLC State Tracking

## Project Information
- Project Type: Brownfield
- Start Date: 2026-11-30T17:46:35Z
- Current Stage: DEPLOY - handoff (PR into uat)
- Intent: The first semantic model as code: the TPC-H star schema of the `tpch` subproject (all silver tables, business descriptions, data types, relationships and typical metrics) in `semantic_models/tpch/tpch.yml`, an Apache Ossie 0.3.0.dev0 document, deployed by the platform to Metabase and an AI agent.
- Intent ID: 20261130-tpch-semantic-model
- Previous Intent: aidlc-docs/archive/20261202-tpch-silver-lineage (closed)
- Paired intent: opensource-lakehouse-infra `20261130-metabase-semantic-model` (Metabase and the deployer; its contract becomes Apache Ossie instead of `lakehouse.local/semantic-model/v1`)
- Depth: Minimal (one model file and its tests; the contract is the platform's)

## Pause (2026-12-02)
- Paused by the user ("lets stop this. before we need to enable lineage in spark jobs"). Resume after the Spark lineage work. Work kept on this branch: requirements (tool-neutral contract v1 with relationships and verified queries), the model `semantic_models/tpch/tpch.yml`.

## Resumed (2026-12-03)
- The user resumed the intent to make the model Apache Ossie compatible (requirements TR-8). Branch rebased onto main.

## Workspace State
- **Existing Code**: Yes. Branch `tpch-semantic-model` from main.
- **Findings (2026-11-30, uat, read-only)**:
  - 8 silver tables with 77 columns: orders 15000, line items 60175, customers 1500, parts 2000, suppliers 100, part suppliers 8000 (4 per part), nations 25, regions 5.
  - The code values in the descriptions were checked against the data: return flag A/N/R; line status F/O; order status F/O/P; priorities 1-URGENT to 5-LOW; ship modes, instructions and segments; discount 0.00 to 0.10; tax 0.00 to 0.08; line numbers 1 to 7; order dates 1992-01-01 to 1998-08-02; 139 customers with a negative balance.
  - `mv_tpch_*` are acceleration only (user) and are not modelled.

## Stage Progress
### INCEPTION PHASE
- [x] Workspace Detection
- [x] Requirements Analysis — approved 2026-11-30 with the model draft
- [x] Workflow Planning — follows the platform intent's sequence (trial, design, platform code, then this model in uat)
### CONSTRUCTION PHASE
- [x] Code Generation — Ossie 0.3.0.dev0 model, `tests/tpch/test_semantic_model.py`, README (approved 2026-12-03)
- [ ] Build and Test (platform validator; deployed model in uat Metabase)
### DEPLOY PHASE
- [ ] Deploy handoff

## Extension Configuration
| Extension | Enabled | Decided At |
|---|---|---|
| Security Baseline | Yes | Requirements Analysis |
| Resiliency Baseline | No (PoC) | Requirements Analysis |
| Property-Based Testing | No (a data file) | Requirements Analysis |

## Intent Lifecycle
<!-- intent-lifecycle:start -->
```json
{
  "current_stage": "DEPLOY - handoff (PR into uat)",
  "intent_id": "20261130-tpch-semantic-model",
  "name": "TPC-H Semantic Model",
  "previous_intent": "aidlc-docs/archive/20261202-tpch-silver-lineage",
  "status": "ACTIVE"
}
```
<!-- intent-lifecycle:end -->
