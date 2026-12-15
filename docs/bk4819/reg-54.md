# REG_54 — RX 300 Hz response coefficient a1

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-54.md) · [Differences](../differences.md)

**Reset:** `0x9009`

**Notes**

[REG_54](reg-54.md) and [REG_55](reg-55.md) are the two denominator coefficients of the 300 Hz stage of the RX audio response equaliser (the 3 kHz stage is [REG_75](reg-75.md); the TX counterpart is [REG_44](reg-44.md)/[REG_45](reg-45.md), with the same law). The stage is a two-pole filter with a fixed numerator: H(z) = N(z) / (1 + a1 z^-1 + a2 z^-2), a1 = [REG_54](reg-54.md), a2 = [REG_55](reg-55.md), each a signed 16-bit word divided by 16384 (Q14), at f_s = 25.39 kHz (26 MHz / 1024). Changing the registers changes the gain by |D_old(z)| / |D_new(z)| with D(z) = 1 + a1 z^-1 + a2 z^-2; received tones from 300 Hz to 2.9 kHz follow this within 0.09 dB rms over seven settings, with no fitted parameter. N(z) cannot be seen in gain ratios. The default 0x9009 / 0x31A9 (a1 = -1.7495, a2 = +0.7759) puts a complex pole pair at radius 0.881, about 480 Hz. Measured on the UV-K5 V1 in RX (FM, strong signal) with the firmware held. Gain relative to 0x9009 / 0x31A9 at 300 Hz / 1 kHz / 2.9 kHz: 0x8D8F/3359 +3.8 / -0.1 / -0.2 dB; 0x8F90/0x31F3 +0.8 / -0.2 / 0.0; 0x91C1/3040 -1.4 / -0.5 / 0.0; 0x935A/0x2EFF -2.8 / -0.7 / +0.2. These four pairs adjust the 300 Hz gain by about +4, +1, -1 and -3 dB and leave the band above 1 kHz within 0.5 dB.

**Usage**

Write [REG_54](reg-54.md) and [REG_55](reg-55.md) as a pair: each one moves the poles. Keep the poles stable (outside that the stage oscillates): |a2| < 1 and |a1| < 1 + a2 for the normalized coefficients (|a2| < 16384 and |a1| < 16384 + a2 for the raw Q14 integers). To predict a setting, evaluate 20 log10(|D_old| / |D_new|) at f_s = 25.39 kHz. A change of 0x40 in either word already moves the 300 Hz gain by about 1 dB. The new values take effect at once in RX.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`RX_300HZ_A1`](#field-bk4819-54-0-0) | `rw` / `rw` | `0b1001000000001001`<br>`0x9009` | Filter coefficient a1, signed 16-bit / 16384; default 0x9009 (-1.7495). |

<a id="field-bk4819-54-0-0"></a>
**Bits 15:0 · `RX_300HZ_A1` — RX 300 Hz coefficient a1**

First denominator coefficient a1 of the RX 300 Hz stage, two's complement / 16384 (all 16 bits). With [REG_55](reg-55.md) at 0x31A9: 0x9409 (a1 = -1.687) moves the poles up to about 1.2 kHz: -9.9 dB at 300 Hz, -0.6 dB at 1 kHz, +3.0 dB at 1.7 kHz. 0x0000 or 0xFFFF (a1 about 0) cut 36 dB at 300 Hz and 9 dB at 3 kHz.

---

[Previous: REG_53](reg-53.md) · [Next: REG_55](reg-55.md)
