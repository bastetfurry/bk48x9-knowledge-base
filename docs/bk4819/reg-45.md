# REG_45 — TX 300 Hz response coefficient a2

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-45.md) · [Differences](../differences.md)

**Reset:** `0x31A9`

**Notes**

[REG_44](reg-44.md) and [REG_45](reg-45.md) are the two denominator coefficients of the 300 Hz stage of the TX mic-audio response equaliser (the 3 kHz stage is [REG_74](reg-74.md)). The stage is a two-pole filter with a fixed numerator: H(z) = N(z) / (1 + a1 z^-1 + a2 z^-2), a1 = [REG_44](reg-44.md), a2 = [REG_45](reg-45.md), each a signed 16-bit word divided by 16384 (Q14), at f_s = 25.39 kHz (26 MHz / 1024). Changing the registers changes the gain by |D_old(z)| / |D_new(z)| with D(z) = 1 + a1 z^-1 + a2 z^-2; mic tones from 300 Hz to 2.9 kHz follow this within 0.1 dB rms over nine settings. N(z) cannot be seen in gain ratios. The default 0x9009 / 0x31A9 (a1 = -1.7495, a2 = +0.7759) puts a complex pole pair at radius 0.881, about 480 Hz, close to the denominator of a 2nd-order Butterworth section. The stage acts on the mic path only, and only while the [REG_2B](reg-2B.md) TX filters are on ([REG_2B&lt;2:0&gt;](reg-2B.md) = 7: no effect). Measured on the UV-K5 V1 in TX with the firmware held; on that radio the mic path passes almost nothing below 300 Hz, so the stage was not observed there. Gain relative to 0x9009 / 0x31A9 at 300 Hz / 1 kHz / 2.9 kHz: 0x8D8F/3359 +3.8 / -0.2 / -0.2 dB; 0x8F90/0x31F3 +0.9 / 0.0 / -0.1; 0x91C1/3040 -1.4 / -0.4 / +0.2; 0x935A/0x2EFF -2.8 / -0.9 / +0.2. These four pairs adjust the 300 Hz gain by about +4, +1, -1 and -3 dB and leave the band above 1 kHz within 0.4 dB.

**Usage**

Write [REG_44](reg-44.md) and [REG_45](reg-45.md) as a pair: each one moves the poles. Keep the poles stable: |a2| < 1 and |a1| < 1 + a2 for the normalized coefficients (|a2| < 16384 and |a1| < 16384 + a2 for the raw Q14 integers). To predict a setting, evaluate 20 log10(|D_old| / |D_new|) at f_s = 25.39 kHz. Small changes matter: the poles sit close to the unit circle, so a change of 0x40 in either word already moves the 300 Hz gain by about 1 dB. The new values take effect at once in TX.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`TX_300HZ_A2`](#field-bk4819-45-0-0) | `rw` / `rw` | `0b0011000110101001`<br>`0x31A9` | Filter coefficient a2, signed 16-bit / 16384; default 0x31A9 (+0.7759). |

<a id="field-bk4819-45-0-0"></a>
**Bits 15:0 · `TX_300HZ_A2` — TX 300 Hz coefficient a2**

Second denominator coefficient a2 of the TX 300 Hz stage, two's complement / 16384 (all 16 bits). With [REG_44](reg-44.md) at 0x9009: 0x3400 (a2 = +0.8125) gives -6.8 dB at 300 Hz and +3.2 dB at 1.3 kHz; 0x3029 (a2 = +0.7525, real poles near z = 0.99 and 0.76) gives +3.4 dB at 300 Hz and -2.1 dB at 1 kHz; 0x31E9: -0.9 dB at 300 Hz. 0x0000 (a2 = 0) puts a pole at z = +1.75, outside the unit circle: the stage is unstable. Not measured in TX at a tone level that resolves it; the RX counterpart [REG_55](reg-55.md) = 0x0000 is unstable in the same way.

---

[Previous: REG_44](reg-44.md) · [Next: REG_46](reg-46.md)
