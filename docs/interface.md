# Interface

[Index](index.md) · [BK4819 registers](bk4819/index.md) · [BK4829 registers](bk4829/index.md) · [Differences](differences.md)

- 128 registers of 16 bits, 7-bit address, over a 3-wire serial interface (SCK, SDATA, SCN): a read/write bit, address A6..A0, then data D15..D0, MSB first. Open firmware sets bit 7 of the address byte (0x80) for a read.
- The chip latches SDATA on the rising SCK edge and drives it on the falling edge; SCK up to 8 MHz; at least 1 µs between the address and the data phase. The BK4829 driver in F4HWN uses slower timing (about 35 NOPs per edge).
- Frequency words assume a 26 MHz crystal: RF frequency = Hz / 10 ([REG_38](bk4819/reg-38.md)/39), tone and FSK rate words = f × 10.32444 ([REG_71](bk4819/reg-71.md)/72, 0.0969 Hz per LSB), CTCSS = f × 20.64888 ([REG_07](bk4819/reg-07.md)).
- A new RF frequency takes effect only at a link restart through [REG_30](bk4819/reg-30.md) (write 0200, then the RX or TX value). Tone words ([REG_71](bk4819/reg-71.md)/72) and gains ([REG_70](bk4819/reg-70.md)) act at once.
