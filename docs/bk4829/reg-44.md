# REG_44 — TX 300 Hz response coefficient a1

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-44.md) · [Differences](../differences.md)

**Reset:** `0x9009`

**Notes**

Not measured on the BK4829. Assumed to work as on the BK4819: same address, same read/write access on all 16 bits, same reset value. The filter law and f_s are not checked on this chip, and its mic path has not been measured.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`TX_300HZ_A1`](#field-bk4829-44-1-0) | `rw` / `rw` | `0b1001000000001001`<br>`0x9009` | Filter coefficient a1, signed 16-bit / 16384; default 0x9009 (-1.7495). |

<a id="field-bk4829-44-1-0"></a>
**Bits 15:0 · `TX_300HZ_A1` — TX 300 Hz coefficient a1**

Not measured on the BK4829. Assumed to work as on the BK4819: same address, same read/write access on all 16 bits, same reset value. First denominator coefficient a1 of the TX 300 Hz stage, two's complement / 16384 (all 16 bits; the low byte is part of the word, not a separate coefficient). With [REG_45](reg-45.md) at 0x31A9: 0x9409 (a1 = -1.687) moves the poles up to about 1.2 kHz: -10.0 dB at 300 Hz, -0.6 dB at 1 kHz, +2.6 to +2.8 dB at 1.3-1.7 kHz; 0x9049 (a1 = -1.7455): -0.9 dB at 300 Hz. 0x0000 or 0xFFFF (a1 about 0) push the poles to about 6.3 kHz: the law predicts about -36 dB at 300 Hz, -29 dB at 1 kHz and -9 dB at 3 kHz. Not measured in TX at a tone level that resolves such a cut; the RX counterpart [REG_54](reg-54.md) = 0x0000 measured -36 dB at 300 Hz and -9 dB at 3 kHz, as the law predicts.

---

[Previous: REG_43](reg-43.md) · [Next: REG_45](reg-45.md)
