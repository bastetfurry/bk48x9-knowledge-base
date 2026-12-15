# REG_55 — RX 300 Hz response coefficient a2

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-55.md) · [Differences](../differences.md)

**Reset:** `0x31A9`

**Notes**

Not measured on the BK4829. Assumed to work as on the BK4819: same address, same read/write access on all 16 bits, same reset value. The filter law and f_s are not checked on this chip.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`RX_300HZ_A2`](#field-bk4829-55-1-0) | `rw` / `rw` | `0b0011000110101001`<br>`0x31A9` | Filter coefficient a2, signed 16-bit / 16384; default 0x31A9 (+0.7759). |

<a id="field-bk4829-55-1-0"></a>
**Bits 15:0 · `RX_300HZ_A2` — RX 300 Hz coefficient a2**

Not measured on the BK4829. Assumed to work as on the BK4819: same address, same read/write access on all 16 bits, same reset value. Second denominator coefficient a2 of the RX 300 Hz stage, two's complement / 16384 (all 16 bits). With [REG_54](reg-54.md) at 0x9009: 0x3400 (a2 = +0.8125) gives -6.8 dB at 300 Hz and +2.5 dB at 1 kHz; 0x3029 (a2 = +0.7525, real poles near z = 0.99 and 0.76) gives +3.3 dB at 300 Hz and -2.2 dB at 1 kHz. 0x0000 puts a pole outside the unit circle: the stage is unstable (received tones drop 40 dB or more and a 12.7 kHz oscillation appears).

---

[Previous: REG_54](reg-54.md) · [Next: REG_56](reg-56.md)
