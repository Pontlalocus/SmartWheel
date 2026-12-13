# PMP-001 — Project Master Plan

Revision: 0.1 | Status: Planning baseline; proposed contracts pending review

## Scope and baseline
SmartWheel V3.0 remains independent of the existing educational rover. This repository hosts a modular platform planning baseline; existing CAD, TTL wiring and releases remain authoritative for current hardware. ADR-001 is approved direction; ADR-002 and new bus contracts are proposals. No Scratch approval or hardware validation is claimed.
## Architecture
Official Scratch extension or SB3 import -> shared logical API/IR -> Arduino CLI or live adapter -> application master -> candidate RS485 network -> four intelligent wheels. Existing dual-controller rover remains a separate integration target. Use mocks to decouple all work packages.
## Gates and parallel execution
G0: PHS-001 owner review. G1: PHS-002/003 contract and electrical approval; PHS-004/005/006/007/008 may proceed in simulation before G1. G2: each component passes its unit tests and publishes interface version. G3: PHS-009 staged hardware integration and adult safety signoff. G4: PHS-010 usability and release review. External contribution is independent and requires owner approval. No fixed dates until staffing and hardware are known.
## Agent coordination
PHS-002 owns wire/register schema; PHS-005 owns master API implementation; PHS-006/007 consume shared logical API; PHS-008 consumes generated sketch; PHS-009 owns integration manifest. DEV-001 defines PR and evidence workflow. Assign one agent per phase, allow parallel mock work, review contract changes centrally. Weekly status: phase, PR, tests, blockers, next gate. Risks: upstream rejection, UART/USB contention, power budget, single Hall resolution, tablet upload, connector safety. Each risk owner is the relevant phase; integration owner tracks closure.
## Document register
- [ADR-001-Scratch-Architecture](../00-governance/ADR-001-Scratch-Architecture.md)
- [ADR-002-Distributed-Wheel-Architecture](../00-governance/ADR-002-Distributed-Wheel-Architecture.md)
- [DEV-001-Agent-Development-Rules](../00-governance/DEV-001-Agent-Development-Rules.md)
- [SYS-001-System-Requirements](../01-requirements/SYS-001-System-Requirements.md)
- [HRS-001-Hardware-Requirements](../01-requirements/HRS-001-Hardware-Requirements.md)
- [SRS-001-Software-Requirements](../01-requirements/SRS-001-Software-Requirements.md)
- [ICD-001-RS485-Physical-Layer](../02-interfaces/ICD-001-RS485-Physical-Layer.md)
- [ICD-002-Communication-Protocol](../02-interfaces/ICD-002-Communication-Protocol.md)
- [ICD-003-Register-Database](../02-interfaces/ICD-003-Register-Database.md)
- [ICD-004-Scratch-Extension-API](../02-interfaces/ICD-004-Scratch-Extension-API.md)
- [ICD-005-Electrical-Connectors](../02-interfaces/ICD-005-Electrical-Connectors.md)
- [SAF-001-Safety-Concept](../04-safety/SAF-001-Safety-Concept.md)
- [TST-001-Verification-Plan](../05-validation/TST-001-Verification-Plan.md)
- [TRC-001-Traceability-Matrix](../05-validation/TRC-001-Traceability-Matrix.md)
- [PRP-001-Scratch-Proposal](../06-external-contributions/PRP-001-Scratch-Proposal.md)
- [COM-001-Scratch-Communication](../06-external-contributions/COM-001-Scratch-Communication.md)
- [OSS-001-Licensing-Strategy](../06-external-contributions/OSS-001-Licensing-Strategy.md)
- [PHS-001-Project-Initiation](../03-development-phases/PHS-001-Project-Initiation.md)
- [PHS-002-Communication-Network](../03-development-phases/PHS-002-Communication-Network.md)
- [PHS-003-Smart-Wheel-Hardware](../03-development-phases/PHS-003-Smart-Wheel-Hardware.md)
- [PHS-004-Smart-Wheel-Firmware](../03-development-phases/PHS-004-Smart-Wheel-Firmware.md)
- [PHS-005-Master-Controller](../03-development-phases/PHS-005-Master-Controller.md)
- [PHS-006-Scratch-Extension](../03-development-phases/PHS-006-Scratch-Extension.md)
- [PHS-007-SB3-Compiler](../03-development-phases/PHS-007-SB3-Compiler.md)
- [PHS-008-Arduino-Deployment](../03-development-phases/PHS-008-Arduino-Deployment.md)
- [PHS-009-System-Integration](../03-development-phases/PHS-009-System-Integration.md)
- [PHS-010-Educational-Validation](../03-development-phases/PHS-010-Educational-Validation.md)

## Existing references
[Wiring](../../electronics/README.md) · [Engineering](../engineering.md) · [Dimensions](../dimensions.md).
