# PHS-006 — Scratch Extension

Revision: 0.1 | Status: Deployment prototype in progress

The [local editor prototype](../../scratch-extension/README.md) generates a repeating LED sketch, opens it in Arduino IDE and displays live serial port detection. The Windows editor build passed. Scratch displayed COM4 as a possible Nano using a CH340/CH341 adapter. Movement blocks, ICD-004 integration and upstream review are pending.

## Assignment
Branch work/PHS-006-scratch-extension. Read DEV-001 and PMP-001 before implementation.
## Inputs and dependencies
ADR-001, ICD-004, PRP-001, OSS-001. PHS-001 upstream guidance for submission; PHS-005 API mock. Treat draft interfaces as simulation contracts, not hardware approval.
## Owned paths
scratch-extension/, tests/extension/. Shared files require separate coordinated PR.
## Implementation tasks
Pin official Scratch editor commit and build clean; study existing hardware extension registration, localization and transport. Implement minimal movement/status blocks with mock adapter; separate live transport from upload mode; no unofficial loading claim on official site. Document upstream patch footprint, accessibility and tablet constraints; test compatibility against pinned and newer upstream versions.
## Deliverables and handoff
Extension proof of concept, mock demo, upstream proposal patch, compatibility report. Provide README with exact build/test commands, dependency versions, API/schema version, sample inputs/outputs, known limitations and baseline SHA. Store logs in tests/evidence/PHS-006/. Notify downstream agents of changed assumptions through PR; no silent contract changes.
## Acceptance and definition of done
TST-07/09/10; no dependency on physical robot for mock tests; upstream acceptance separate. Include unit tests, negative tests, traceability, review and reproducible clean checkout. Update this phase status and link evidence; mark unrun tests pending.
