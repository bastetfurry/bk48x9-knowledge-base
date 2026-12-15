# REG_54 — RX 300 Hz response coefficient a1

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-54.md) · [Differences](../differences.md)

**Reset:** `0x9009`

**Notes**

Not measured on the BK4829. Assumed to work as on the BK4819: same address, same read/write access on all 16 bits, same reset value. The filter law and f_s are not checked on this chip.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`RX_300HZ_A1`](#field-bk4829-54-1-0) | `rw` / `rw` | `0b1001000000001001`<br>`0x9009` | Filter coefficient a1, signed 16-bit / 16384; default 0x9009 (-1.7495). |

<a id="field-bk4829-54-1-0"></a>
**Bits 15:0 · `RX_300HZ_A1` — RX 300 Hz coefficient a1**

Not measured on the BK4829. Assumed to work as on the BK4819: same address, same read/write access on all 16 bits, same reset value. First denominator coefficient a1 of the RX 300 Hz stage, two's complement / 16384 (all 16 bits). With [REG_55](reg-55.md) at 0x31A9: 0x9409 (a1 = -1.687) moves the poles up to about 1.2 kHz: -9.9 dB at 300 Hz, -0.6 dB at 1 kHz, +3.0 dB at 1.7 kHz. 0x0000 or 0xFFFF (a1 about 0) cut 36 dB at 300 Hz and 9 dB at 3 kHz.

---

[Previous: REG_53](reg-53.md) · [Next: REG_55](reg-55.md)
