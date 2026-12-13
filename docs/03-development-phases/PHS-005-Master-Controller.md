# PHS-005 — Master Controller

Revision: 0.1 | Status: Planned work package

## Assignment
Owner: independent agent for PHS-005; status: not started. Branch work/PHS-005-master-controller. Read DEV-001 and PMP-001 before implementation.
## Inputs and dependencies
SYS-02/07, SRS-06, ICD-002/003/004. PHS-002/004 contracts; mocks before hardware. Treat draft interfaces as simulation contracts, not hardware approval.
## Owned paths
firmware/master/, simulator/, tests/master/. Shared files require separate coordinated PR.
## Implementation tasks
Implement cooperative scheduler, node inventory and explicit arm, per-wheel refresh, stop-all on missing/faulted node. Differential drive: calibrate wheel circumference and track width, normalize motor orientation; estimate turn from left/right travel with slip caveat. Enforce command deadline, speed cap and no automatic rearm. Implement logical API and mock four wheel nodes; isolate turret firmware until pin/backup review.
## Deliverables and handoff
Master library, API adapter, simulated vehicle, calibration procedure, tests. Provide README with exact build/test commands, dependency versions, API/schema version, sample inputs/outputs, known limitations and baseline SHA. Store logs in tests/evidence/PHS-005/. Notify downstream agents of changed assumptions through PR; no silent contract changes.
## Acceptance and definition of done
TST-03/05/06; all four nodes stop on injected fault; measured timing margin. Include unit tests, negative tests, traceability, review and reproducible clean checkout. Update this phase status and link evidence; mark unrun tests pending.
