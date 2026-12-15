# Overview

[Index](index.md) · [BK4819 registers](bk4819/index.md) · [BK4829 registers](bk4829/index.md) · [Differences](differences.md)

The **BK4819** and **BK4829** are single-chip FM/AM transceivers used in the Quansheng UV-K5 / UV-K6 / UV-K5(8) / 5R+ and Radtel RT-890 (BK4819), and in the Quansheng UV-K5 V3 / UV-K1 (BK4829).

Beken has published a register list for the BK4819 only. The BK4829 has no published register list. This reference combines register information from Beken documents, working open-source firmware, and bench measurements.

All 128 16-bit registers are covered. The per-chip register indexes lead to one page per register, and each register page gives the reset value, read/write behavior, bitfields with masks and per-field reset values, and field descriptions. A generated [differences page](differences.md) compares both chips.

## Chips and devices

| Chip | Devices |
|---|---|
| BK4819 | Quansheng UV-K5 / UV-K6 / UV-K5(8) / 5R+, Radtel RT-890 |
| BK4829 | Quansheng UV-K5 V3 / UV-K1 |

## Reading the reference

- [BK4819 registers](bk4819/index.md) and [BK4829 registers](bk4829/index.md) contain the full register documentation.
- [Chip differences](differences.md) lists differing reset values and field layouts.
- Register fields use the Beken notation `REG_43<14:12>` (high:low).
- Masks and per-field reset values are derived from the bit positions and the register reset value.
- Read and write columns use separate codes because readback is not always the written value.
