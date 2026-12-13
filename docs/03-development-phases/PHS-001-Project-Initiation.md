# PHS-001 — Project Initiation

Revision: 0.1 | Status: Planned work package

## Assignment
Owner: independent agent for PHS-001; status: not started. Branch work/PHS-001-project-initiation. Read DEV-001 and PMP-001 before implementation.
## Inputs and dependencies
ADR-001, ADR-002, DEV-001, SYS-001, PRP-001, COM-001, OSS-001. None; all other phases can use draft contracts for mocks. Treat draft interfaces as simulation contracts, not hardware approval.
## Owned paths
docs/00-governance and docs/06-external-contributions. Shared files require separate coordinated PR.
## Implementation tasks
Inventory existing repository and pin baseline; review scope, contracts and risks with owner; identify current upstream contribution channel; prepare proposal and license review; establish issue/PR workflow.
## Deliverables and handoff
Documented approval matrix, upstream contact draft, contract review checklist, dependency inventory. Provide README with exact build/test commands, dependency versions, API/schema version, sample inputs/outputs, known limitations and baseline SHA. Store logs in tests/evidence/PHS-001/. Notify downstream agents of changed assumptions through PR; no silent contract changes.
## Acceptance and definition of done
Owner approves scope and interface freeze or records blockers; no external submission without approval. Include unit tests, negative tests, traceability, review and reproducible clean checkout. Update this phase status and link evidence; mark unrun tests pending.
