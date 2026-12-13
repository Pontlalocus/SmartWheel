# DEV-001 — Agent Development Rules

Revision: 0.1 | Status: Draft engineering contract; review before hardware use

Read AGENTS.md, PMP-001 and assigned PHS plus all referenced contracts. Use branch work/PHS-NNN-short-name from reviewed baseline; one PR per work package. Do not edit another package's owned paths without coordination. Interface changes require a separate PR with version bump, migration notes, consumer review and owner approval. Use mocks against the same versioned contract; never infer undocumented values.

Each PR includes requirement IDs, baseline SHA, tool versions, commands, test logs, assumptions, unresolved risks, and handoff. Commit messages: PHS-NNN: concise action. Store evidence in tests/evidence/PHS-NNN/ (no personal data, secrets or child photos). CI must build and test without hardware; hardware tests marked pending until measured. Do not merge failing checks or claim physical approval from simulation. Record status in phase document and link PR; avoid editing shared master plan concurrently. Public repository: no private correspondence, credentials or child identifiers. Preserve CAD generation rules and existing release files.
