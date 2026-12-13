# ADR-002 — Distributed Wheel Architecture

Revision: 0.1 | Status: Proposed; simulation permitted

## Proposal
One master and four addressed wheel ECUs; each wheel contains Nano Classic, DRV8871, MT3608, N20 and Hall sensor. RS-485 half duplex with Modbus RTU is the candidate network. Existing J1 TTL UART and mechanical release remain unchanged until approved. A two-node bench trial precedes four-node deployment.
## Alternatives
Separate TTL links: inexpensive but many pins; CAN: arbitration and diagnostics but extra hardware; RS-485: low-cost multidrop with master scheduling. Compare hardware UART vs software serial, connector packaging and power budget. Record measured latency and cost before selecting.
## Gate
Owner approves ICD-001/002/003/005 revisions, electrical schematic and test results before changing config/wiring.json or purchasing four sets.
