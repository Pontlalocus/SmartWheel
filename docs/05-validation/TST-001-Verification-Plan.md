# TST-001 — Verification Plan

Revision: 0.1 | Status: Draft engineering contract; review before hardware use

| Test | Procedure and acceptance |
|---|---|
| TST-01 | Inspect actual BOM, CAD, pinout and keyed harness; no interference or polarity errors; measured fit/retention |
| TST-02 | Current-limited supply; measure idle/start/load/stall under controlled fixture, VM droop/overshoot, thermal and branch current; within documented component limits |
| TST-03 | Inject reset, cable loss, malformed frames, stale sequence, brownout; outputs disabled within 300 ms of last valid command; no auto restart |
| TST-04 | Two then four RS485 nodes; 1000 transactions at load, no unintended responses; log CRC errors, max latency, watchdog margin |
| TST-05 | Unit tests register boundaries, CRC, endian, rollover, state transitions and fault injection |
| TST-06 | Raised wheel then floor: forward/reverse/stop, calibrated straight distance and turns; report error distribution and surface, set tolerance before acceptance |
| TST-07 | SB3 fixtures valid/invalid, extension mock, equivalent IR; unsupported blocks rejected with IDs |
| TST-08 | Mock CLI then isolated real board; compile/upload, wrong board/port and failure handling; no motor energization |
| TST-09 | Adult supervised usability on tablet/PC; no private child data; document observed difficulties |
| TST-10 | Clean checkout build, pinned versions, cross-contract tests, traceability and review |

Evidence: timestamp, commit, equipment, configuration, procedure, raw readings, expected/actual, pass/fail and reviewer. No physical test is currently marked passed.
