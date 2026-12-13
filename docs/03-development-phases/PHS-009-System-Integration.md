# PHS-009 — System Integration

Revision: 0.1 | Status: Planned work package

## Assignment
Owner: independent agent for PHS-009; status: not started. Branch work/PHS-009-system-integration. Read DEV-001 and PMP-001 before implementation.
## Inputs and dependencies
All ICDs, SAF-001, TST-001, TRC-001. PHS-002..008 deliverables; physical work gated by ADR-002. Treat draft interfaces as simulation contracts, not hardware approval.
## Owned paths
tests/integration/, tests/evidence/PHS-009/. Shared files require separate coordinated PR.
## Implementation tasks
Freeze compatible versions; integrate simulator first, then isolated master+one wheel, two-node bus, four raised wheels, supervised floor. Verify current budget, power cutoff, node fault and unplug, reset, wrong address, timing and distance/turn calibration. Compare existing dual-Nano rover separately; no modification without owner approval. Record regression and rollback procedure.
## Deliverables and handoff
Integration manifest, test evidence, calibration data, release candidate and residual risks. Provide README with exact build/test commands, dependency versions, API/schema version, sample inputs/outputs, known limitations and baseline SHA. Store logs in tests/evidence/PHS-009/. Notify downstream agents of changed assumptions through PR; no silent contract changes.
## Acceptance and definition of done
TST-01..08/10; owner signs hardware and safety gate before child use. Include unit tests, negative tests, traceability, review and reproducible clean checkout. Update this phase status and link evidence; mark unrun tests pending.
