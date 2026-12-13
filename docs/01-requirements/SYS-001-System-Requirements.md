# SYS-001 — System Requirements

Revision: 0.1 | Status: Draft engineering contract; review before hardware use

| ID | Requirement | Verification |
|---|---|---|
| SYS-01 | Support independently replaceable wheel modules and a master; preserve existing rover baseline | TST-01 |
| SYS-02 | Support forward/reverse/stop and bounded differential turns | TST-06 |
| SYS-03 | Program via Scratch or standard SB3 fallback | TST-07 |
| SYS-04 | Operate standalone after authorized upload | TST-08 |
| SYS-05 | Stop safely on loss of control, reset or invalid configuration | TST-03 |
| SYS-06 | Support supervised age-appropriate interaction without exposed live wiring | TST-09 |
| SYS-07 | Report distance estimate with calibration and uncertainty; never imply exact position | TST-06 |
| SYS-08 | Maintain reproducible versioned contracts and test evidence | TST-10 |

Initial target: four wheels, grass operation, low cost; mass and speed limits remain engineering targets, not verified claims. No pressurized launcher control in this baseline. See HRS-001, SRS-001, SAF-001.
