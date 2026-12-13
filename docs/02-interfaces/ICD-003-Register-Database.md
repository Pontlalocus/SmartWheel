# ICD-003 — Register Database

Revision: 0.1 | Status: Draft engineering contract; review before hardware use

All addresses zero-based holding registers, 16-bit words, signed two's complement where specified. Multiword high word first, atomic snapshot on read. Candidate v0.1:

| Address | Name | Access | Encoding |
|---|---|---|---|
| 0x0000 | target | RW | int16 -1000..1000 permille |
| 0x0001 | control | RW | 0 stop/disarm, 1 arm at zero, 2 run, 3 clear fault at zero |
| 0x0002 | sequence | RW | uint16 rolling counter |
| 0x0010 | state | R | 0 boot, 1 disarmed, 2 armed, 3 running, 4 fault |
| 0x0011 | fault | R | bit0 timeout, bit1 encoder suspect, bit2 config, bit3 driver/power if observable |
| 0x0012 | rpm | R | uint16 magnitude, 65535 unavailable |
| 0x0013–14 | pulses | R | uint32 unsigned cumulative count |
| 0x0015 | last sequence | R | uint16 |
| 0x0016 | protocol version | R | 0x0001 |
| 0x0017 | address | R | 1..4 |

Motion writes must atomically write 0000–0002 via FC16. Only fresh sequence (modulo delta 1..32767) accepted while armed; initialize sequence on explicit arm at zero. Stop always accepted regardless of sequence; clear fault cannot arm. Timeout disarms/latches fault. No persistent writes in motion path. Device address set offline with motor disconnected; validate EEPROM CRC and default invalid configuration disarmed. Distance computed by master from calibrated circumference and unsigned pulse deltas; single Hall cannot determine direction. Provide protocol/registers.json and golden frames in PHS-002; this document is source contract until generated schema reviewed.
