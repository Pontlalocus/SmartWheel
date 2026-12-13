# PHS-003 — Smart Wheel Hardware

Revision: 0.1 | Status: Planned work package

## Assignment
Owner: independent agent for PHS-003; status: not started. Branch work/PHS-003-smart-wheel-hardware. Read DEV-001 and PMP-001 before implementation.
## Inputs and dependencies
HRS-001, ICD-001/005, SAF-001, existing electronics/README.md. PHS-002 candidate pinout; can measure existing module now. Treat draft interfaces as simulation contracts, not hardware approval.
## Owned paths
electronics/, config/, cad/, tests/evidence/PHS-003/. Shared files require separate coordinated PR.
## Implementation tasks
Inventory exact boards and motor; preserve existing V3 CAD. Measure current and dimensions; design branch protection, keyed connector and transceiver adapter; audit D0/D1 USB conflicts, D5/D6 PWM and D2 Hall; verify boost regulation and regenerative overshoot. Update assembly/wiring JSON and regenerate CAD/reports only after approved change. Check captive magnet, shaft retention, strain relief and load.
## Deliverables and handoff
BOM, schematic, pin map, measured power budget, CAD review and bench report. Provide README with exact build/test commands, dependency versions, API/schema version, sample inputs/outputs, known limitations and baseline SHA. Store logs in tests/evidence/PHS-003/. Notify downstream agents of changed assumptions through PR; no silent contract changes.
## Acceptance and definition of done
TST-01/02; owner approves connector and electrical limits before four modules. Include unit tests, negative tests, traceability, review and reproducible clean checkout. Update this phase status and link evidence; mark unrun tests pending.
