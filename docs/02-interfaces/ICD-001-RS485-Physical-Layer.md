# ICD-001 — RS485 Physical Layer

Revision: 0.1 | Status: Draft engineering contract; review before hardware use

Candidate bench profile: 38400 baud, 8E1, half-duplex two-wire RS-485 plus common reference. Master only initiates; addressed node alone replies. Use twisted pair, linear trunk, short stubs, termination matched to cable (typically 120 ohm at two ends only), one bias network if transceiver requires it. Verify A/B naming against actual datasheet. DE defaults inactive via resistor; assert before transmit, wait for final stop bit then release; receiver enabled when idle. Use hardware UART for reliable timing where possible; Nano D0/D1 conflict with USB, isolate transceiver during flashing and evaluate alternate board or validated software UART. Existing D10/D11 TTL link is NOT multidrop. Measure idle levels, common-mode range, turnaround, errors and loaded bus. No star or hot plug until tested. References: ICD-002, ICD-005, PHS-002. All parameters provisional.
