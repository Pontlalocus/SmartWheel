# ICD-005 — Electrical Connectors

Revision: 0.1 | Status: Draft engineering contract; review before hardware use

Existing J1 is provisional 5-position 2.54 mm TTL header: 1=5V, 2=GND, 3=host TX, 4=host RX, 5=spare. Do not repurpose it silently. Candidate new keyed J2: 1=5V, 2=GND, 3=RS485 A, 4=RS485 B. Distinct incompatible mating connector and revision label required. Select rated connector after measuring branch peak and continuous current; verify polarity, contact sequencing, strain relief and enclosure clearance. Audio TRS insertion can short contacts; no live use. Power and data ground common; protect branch shorts and USB backfeed. Internal motor OUT1/OUT2 never tied to ground. PHS-003 owns schematic, wiring configuration and mechanical review after ADR-002 approval.
