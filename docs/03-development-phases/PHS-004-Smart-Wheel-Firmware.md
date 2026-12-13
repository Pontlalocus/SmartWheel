# PHS-004 — Smart Wheel Firmware

Revision: 0.1 | Status: Planned work package

## Assignment
Owner: independent agent for PHS-004; status: not started. Branch work/PHS-004-smart-wheel-firmware. Read DEV-001 and PMP-001 before implementation.
## Inputs and dependencies
SRS-01..05, ICD-002/003, SAF-001. PHS-002 mock codec and PHS-003 pinout; mock immediately. Treat draft interfaces as simulation contracts, not hardware approval.
## Owned paths
firmware/smart-wheel/, tests/wheel/. Shared files require separate coordinated PR.
## Implementation tasks
Implement HAL for PWM, encoder, timer, EEPROM and serial; initialize outputs low before enabling interrupts. State machine boot/disarmed/armed/running/fault; atomic register validation and sequence; local watchdog; bounded PWM ramp and reversal dead time validated against driver. Count Hall edges atomically, filter measured bounce, report magnitude only. Use fake clock and motor HAL; compile Nano profile and record flash/RAM.
## Deliverables and handoff
Wheel sketch, HAL, state tests, simulator adapter, firmware version and flashing guide. Provide README with exact build/test commands, dependency versions, API/schema version, sample inputs/outputs, known limitations and baseline SHA. Store logs in tests/evidence/PHS-004/. Notify downstream agents of changed assumptions through PR; no silent contract changes.
## Acceptance and definition of done
TST-03/05; no auto restart, stale frames cannot extend timeout; hardware pending until PHS-003. Include unit tests, negative tests, traceability, review and reproducible clean checkout. Update this phase status and link evidence; mark unrun tests pending.
