# PHS-010 — Educational Validation

Revision: 0.1 | Status: Planned work package

## Assignment
Owner: independent agent for PHS-010; status: not started. Branch work/PHS-010-educational-validation. Read DEV-001 and PMP-001 before implementation.
## Inputs and dependencies
SYS-03/06, SRS-10, SAF-001, OSS-001. PHS-006/007 mock; PHS-009 for physical trials. Treat draft interfaces as simulation contracts, not hardware approval.
## Owned paths
docs/education/, tests/evidence/PHS-010/. Shared files require separate coordinated PR.
## Implementation tasks
Create icon-first lessons: forward, stop, turn, repeat; use mock on tablet first. Compare Scratch editor, extension prototype and SB3 import; test iPad/Android/Chromebook/Windows separately for editing, transfer and deployment. Adult handles upload/power; no personal child data in repository. Record task completion, errors and accessibility feedback; prioritize improvements.
## Deliverables and handoff
Lesson guide, platform matrix, anonymized usability report and release checklist. Provide README with exact build/test commands, dependency versions, API/schema version, sample inputs/outputs, known limitations and baseline SHA. Store logs in tests/evidence/PHS-010/. Notify downstream agents of changed assumptions through PR; no silent contract changes.
## Acceptance and definition of done
TST-09/10; physical trials only after PHS-009 approval; document unsupported platforms. Include unit tests, negative tests, traceability, review and reproducible clean checkout. Update this phase status and link evidence; mark unrun tests pending.
