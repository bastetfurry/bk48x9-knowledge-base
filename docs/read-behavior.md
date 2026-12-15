# Read behavior

[Index](index.md) · [BK4819 registers](bk4819/index.md) · [BK4829 registers](bk4829/index.md) · [Differences](differences.md)

Several registers mean one thing when written and another when read. Never infer a field from a read-back alone, and never restore a register from a read of it: keep the value you wrote.

| Register | Behaviour |
|---|---|
| 02 | read = interrupt flags; a write clears them |
| 07, 08, 09 | write-only (read 0); 09 is a write port into the DTMF/SelCall coefficient table |
| 0F | status (AGC state), not storage |
| 20 | BK4829: status (AGC index); BK4819: plain storage |
| 3D | BK4829: reads 0; the tested writes (2AAB/0000/5556) did not move the RX passband (the IF register is 1D) |
| 4B<4:0> | BK4819: in TX reads the effective mic gain index (written + 4 unless 4B<5> = 1) |
| 5C | the firmware's 5665 reads back as 56F9 |
| 7E<14:12> | under auto AGC reads the live AGC index, not the written value |
| 1C, 1D, 17, 16 | BK4829 only: read 0 on the BK4819 (not implemented) |
| 26, 27, 50 | BK4819 only: read 0 on the BK4829 |
