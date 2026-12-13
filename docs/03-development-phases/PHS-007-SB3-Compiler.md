# PHS-007 — SB3 Compiler

Revision: 0.1 | Status: Planned work package

## Assignment
Owner: independent agent for PHS-007; status: not started. Branch work/PHS-007-sb3-compiler. Read DEV-001 and PMP-001 before implementation.
## Inputs and dependencies
ADR-001, ICD-004, SRS-07. PHS-005 API contract; independent of upstream approval. Treat draft interfaces as simulation contracts, not hardware approval.
## Owned paths
sb3-compiler/, tests/fixtures/sb3/. Shared files require separate coordinated PR.
## Implementation tasks
Use React upload UI and bounded ZIP parser; reject traversal, oversized archives and malformed project.json. Select exactly one sprite and green-flag script for MVP; traverse next/input references with cycle detection. Support motion_movesteps, motion_turnright/left, control_wait and control_repeat with numeric literals; reject other blocks, multiple scripts, variables and unsupported reporters with block ID. Translate to versioned IR, then deterministic C++ calling shared master library; no eval or arbitrary code. Explicit arm remains adult action.
## Deliverables and handoff
Parser, IR schema fixtures, C++ generator, React UI, diagnostics and tests. Provide README with exact build/test commands, dependency versions, API/schema version, sample inputs/outputs, known limitations and baseline SHA. Store logs in tests/evidence/PHS-007/. Notify downstream agents of changed assumptions through PR; no silent contract changes.
## Acceptance and definition of done
TST-07/10; golden source and IR tests, malicious ZIP rejection, compile generated sketches with mock library. Include unit tests, negative tests, traceability, review and reproducible clean checkout. Update this phase status and link evidence; mark unrun tests pending.
