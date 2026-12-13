# ADR-001 — Scratch Architecture

Revision: 0.1 | Status: Internally approved direction; external approval pending

## Decision
Use official Scratch editor architecture for an independently maintained Arduino robotics extension. Seek upstream guidance before major changes; no official endorsement or acceptance. Keep a separate standard SB3 compiler and Arduino CLI deployment path so the robot remains usable if upstream declines.
## Boundaries
David's application controller and existing dual-Nano rover remain separate from SmartWheel V3.0. Preserve original turret wiring and firmware until a backup and pin audit are complete. Never require a fork of OpenBlock. Scratch Link is a candidate for live control, not an established Arduino uploader.
## Acceptance
Record upstream commit, extension API, supported hardware and licensing in PHS-006. Revisit if upstream rejects the proposal or API changes.
