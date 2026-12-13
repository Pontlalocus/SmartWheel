# PHS-002 — Communication Network

Revision: 0.1 | Status: Planned work package

## Assignment
Owner: independent agent for PHS-002; status: not started. Branch work/PHS-002-communication-network. Read DEV-001 and PMP-001 before implementation.
## Inputs and dependencies
ADR-002, ICD-001/002/003/005, SRS-03/04. PHS-001 review for hardware; mock immediately. Treat draft interfaces as simulation contracts, not hardware approval.
## Owned paths
protocol/, firmware/common/ and tests/protocol/. Shared files require separate coordinated PR.
## Implementation tasks
Create register schema, CRC and frame codec, master transaction scheduler and slave simulator. Test address filtering, CRC, malformed length, timing, stale sequence, broadcast stop and duplicate address provisioning. Bench two transceivers only after electrical review; capture logic analyzer traces and measure cycle budget.
## Deliverables and handoff
registers.json, C++ codec, host simulator, golden frames, timing report. Provide README with exact build/test commands, dependency versions, API/schema version, sample inputs/outputs, known limitations and baseline SHA. Store logs in tests/evidence/PHS-002/. Notify downstream agents of changed assumptions through PR; no silent contract changes.
## Acceptance and definition of done
TST-04/05; publish versioned contract and mock interface; hardware results separately. Include unit tests, negative tests, traceability, review and reproducible clean checkout. Update this phase status and link evidence; mark unrun tests pending.
