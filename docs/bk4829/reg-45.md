# REG_45 — TX 300 Hz response coefficient a2

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-45.md) · [Differences](../differences.md)

**Reset:** `0x31A9`

**Notes**

Not measured on the BK4829. Assumed to work as on the BK4819: same address, same read/write access on all 16 bits, same reset value. The filter law and f_s are not checked on this chip, and its mic path has not been measured.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`TX_300HZ_A2`](#field-bk4829-45-1-0) | `rw` / `rw` | `0b0011000110101001`<br>`0x31A9` | Filter coefficient a2, signed 16-bit / 16384; default 0x31A9 (+0.7759). |

<a id="field-bk4829-45-1-0"></a>
**Bits 15:0 · `TX_300HZ_A2` — TX 300 Hz coefficient a2**

Not measured on the BK4829. Assumed to work as on the BK4819: same address, same read/write access on all 16 bits, same reset value. Second denominator coefficient a2 of the TX 300 Hz stage, two's complement / 16384 (all 16 bits). With [REG_44](reg-44.md) at 0x9009: 0x3400 (a2 = +0.8125) gives -6.8 dB at 300 Hz and +3.2 dB at 1.3 kHz; 0x3029 (a2 = +0.7525, real poles near z = 0.99 and 0.76) gives +3.4 dB at 300 Hz and -2.1 dB at 1 kHz; 0x31E9: -0.9 dB at 300 Hz. 0x0000 (a2 = 0) puts a pole at z = +1.75, outside the unit circle: the stage is unstable. Not measured in TX at a tone level that resolves it; the RX counterpart [REG_55](reg-55.md) = 0x0000 is unstable in the same way.

---

[Previous: REG_44](reg-44.md) · [Next: REG_46](reg-46.md)
