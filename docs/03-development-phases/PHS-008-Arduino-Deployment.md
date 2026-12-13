# PHS-008 — Arduino Deployment

Revision: 0.1 | Status: Planned work package

## Assignment
Owner: independent agent for PHS-008; status: not started. Branch work/PHS-008-arduino-deployment. Read DEV-001 and PMP-001 before implementation.
## Inputs and dependencies
SRS-08/09, ICD-004, SAF-001. PHS-007 generated sketch contract; mock immediately. Treat draft interfaces as simulation contracts, not hardware approval.
## Owned paths
deployment/, tests/deployment/. Shared files require separate coordinated PR.
## Implementation tasks
Local Node service invokes pinned Arduino CLI using argument arrays (no shell interpolation). Detect board list, require explicit board/FQBN and port selection, compile isolated generated sketch then upload only after adult confirmation and motor isolation. Candidate Nano FQBN arduino:avr:nano; verify bootloader variant. Restrict to loopback initially; tablet LAN requires authentication, origin checks, TLS or approved secure local pairing, no public exposure. Limit request size/time, clean temporary files, capture sanitized logs; mock subprocess for CI.
## Deliverables and handoff
CLI adapter, local API, UI status, install guide and mock tests. Provide README with exact build/test commands, dependency versions, API/schema version, sample inputs/outputs, known limitations and baseline SHA. Store logs in tests/evidence/PHS-008/. Notify downstream agents of changed assumptions through PR; no silent contract changes.
## Acceptance and definition of done
TST-08/10; failed compile never uploads, wrong port rejected, real upload evidence separate. Include unit tests, negative tests, traceability, review and reproducible clean checkout. Update this phase status and link evidence; mark unrun tests pending.
