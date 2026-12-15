# REG_44 — TX 300 Hz response coefficient a1

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-44.md) · [Differences](../differences.md)

**Reset:** `0x9009`

**Notes**

[REG_44](reg-44.md) and [REG_45](reg-45.md) are the two denominator coefficients of the 300 Hz stage of the TX mic-audio response equaliser (the 3 kHz stage is [REG_74](reg-74.md)). The stage is a two-pole filter with a fixed numerator: H(z) = N(z) / (1 + a1 z^-1 + a2 z^-2), a1 = [REG_44](reg-44.md), a2 = [REG_45](reg-45.md), each a signed 16-bit word divided by 16384 (Q14), at f_s = 25.39 kHz (26 MHz / 1024). Changing the registers changes the gain by |D_old(z)| / |D_new(z)| with D(z) = 1 + a1 z^-1 + a2 z^-2; mic tones from 300 Hz to 2.9 kHz follow this within 0.1 dB rms over nine settings. N(z) cannot be seen in gain ratios. The default 0x9009 / 0x31A9 (a1 = -1.7495, a2 = +0.7759) puts a complex pole pair at radius 0.881, about 480 Hz, close to the denominator of a 2nd-order Butterworth section. The stage acts on the mic path only, and only while the [REG_2B](reg-2B.md) TX filters are on ([REG_2B&lt;2:0&gt;](reg-2B.md) = 7: no effect). Measured on the UV-K5 V1 in TX with the firmware held; on that radio the mic path passes almost nothing below 300 Hz, so the stage was not observed there. Gain relative to 0x9009 / 0x31A9 at 300 Hz / 1 kHz / 2.9 kHz: 0x8D8F/3359 +3.8 / -0.2 / -0.2 dB; 0x8F90/0x31F3 +0.9 / 0.0 / -0.1; 0x91C1/3040 -1.4 / -0.4 / +0.2; 0x935A/0x2EFF -2.8 / -0.9 / +0.2. These four pairs adjust the 300 Hz gain by about +4, +1, -1 and -3 dB and leave the band above 1 kHz within 0.4 dB.

**Usage**

Write [REG_44](reg-44.md) and [REG_45](reg-45.md) as a pair: each one moves the poles. Keep the poles stable: |a2| < 1 and |a1| < 1 + a2 for the normalized coefficients (|a2| < 16384 and |a1| < 16384 + a2 for the raw Q14 integers). To predict a setting, evaluate 20 log10(|D_old| / |D_new|) at f_s = 25.39 kHz. Small changes matter: the poles sit close to the unit circle, so a change of 0x40 in either word already moves the 300 Hz gain by about 1 dB. The new values take effect at once in TX.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`TX_300HZ_A1`](#field-bk4819-44-0-0) | `rw` / `rw` | `0b1001000000001001`<br>`0x9009` | Filter coefficient a1, signed 16-bit / 16384; default 0x9009 (-1.7495). |

<a id="field-bk4819-44-0-0"></a>
**Bits 15:0 · `TX_300HZ_A1` — TX 300 Hz coefficient a1**

First denominator coefficient a1 of the TX 300 Hz stage, two's complement / 16384 (all 16 bits; the low byte is part of the word, not a separate coefficient). With [REG_45](reg-45.md) at 0x31A9: 0x9409 (a1 = -1.687) moves the poles up to about 1.2 kHz: -10.0 dB at 300 Hz, -0.6 dB at 1 kHz, +2.6 to +2.8 dB at 1.3-1.7 kHz; 0x9049 (a1 = -1.7455): -0.9 dB at 300 Hz. 0x0000 or 0xFFFF (a1 about 0) push the poles to about 6.3 kHz: the law predicts about -36 dB at 300 Hz, -29 dB at 1 kHz and -9 dB at 3 kHz. Not measured in TX at a tone level that resolves such a cut; the RX counterpart [REG_54](reg-54.md) = 0x0000 measured -36 dB at 300 Hz and -9 dB at 3 kHz, as the law predicts.

---

[Previous: REG_43](reg-43.md) · [Next: REG_45](reg-45.md)
