# REG_36 — PA bias and gain

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-36.md) · [Differences](../differences.md)

**Reset:** `0x003F`

**Notes**

Only the bias and PACTL change the output on the BK4829; the two gain fields do almost nothing at bias 0x30, unlike the BK4819 where gain1 = 0 removes the carrier. Measured on the UV-K1 at 144.925 MHz, unmodulated carrier, SDR about 1 m away (relative levels in a 25 kHz window); the radio keyed with [REG_36](reg-36.md) = 0x0F88. 3 rounds, bias ladder rising, gain values in different orders.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`PA_BIAS`](#field-bk4829-36-1-0) | `rw` / `rw` | `0b00000000`<br>`0x00` | PA bias: output off up to 0x08, steep knee 0x0A-0x14, then about +1.5 dB per 0x10. |
| `7`<br>`0x0080` | [`PACTL_EN`](#field-bk4829-36-1-1) | `rw` / `rw` | `0b0`<br>`0x0` | 1 = PA on; 0 removes the carrier (about -48 dB). |
| `6`<br>`0x0040` | [`RESERVED6`](#field-bk4829-36-1-2) | `none` / `none` | `0b0`<br>`0x0` | No function described; reset 0x003F; no matrix access. |
| `5:3`<br>`0x0038` | [`PA_GAIN1`](#field-bk4829-36-1-3) | `rw` / `rw` | `0b111`<br>`0x7` | No significant effect at bias 0x30 (all 8 values within 0.6 dB). |
| `2:0`<br>`0x0007` | [`PA_GAIN2`](#field-bk4829-36-1-4) | `rw` / `rw` | `0b111`<br>`0x7` | No significant effect at bias 0x30 (all 8 values within 0.8 dB). |

<a id="field-bk4829-36-1-0"></a>
**Bits 15:8 · `PA_BIAS` — PA bias DAC**

Carrier level re bias 0x30 (gains 1/0): 00-08 about -47 dB (off), 0A -36, 0C -27, 0E -25, 10 -21, 12 -16, 14 -13, 18 -8.5, 1C -6.6, 20 -4.7, 28 -2.2, 30 0, 38 +0.7, 40 +1.4, 50 +2.7, 60 +3.9 dB. In the knee (0x0C-0x10) the level scatters by up to 18 dB between rounds; above 0x18 by about 1 dB. The firmware's LOW (0x0F) sits in the knee. Spectrum within ±11 kHz: no change in sideband noise relative to the carrier (within 2 dB). Not tested above 0x60. Conditions: see the layout notes.

<a id="field-bk4829-36-1-1"></a>
**Bits 7 · `PACTL_EN` — PACTL output enable**

0 at bias 0x30 drops the carrier by 47-48.5 dB (to the measurement floor), as on the BK4819. Conditions: see the layout notes.

<a id="field-bk4829-36-1-2"></a>
**Bits 6 · `RESERVED6` — Reserved**

The read-back matrix does not list this register.

<a id="field-bk4829-36-1-3"></a>
**Bits 5:3 · `PA_GAIN1` — PA gain 1**

At bias 0x30 with gain2 = 0, values 0-7 give carrier levels within -0.6 to +0.5 dB of the base (a slight fall of about 0.4 dB from 1 to 7). Unlike on the BK4819, 0 does not remove the carrier. Conditions: see the layout notes.

<a id="field-bk4829-36-1-4"></a>
**Bits 2:0 · `PA_GAIN2` — PA gain 2**

At bias 0x30 with gain1 = 1, values 0-7 give the same carrier level within -0.8 to +0.5 dB (mostly within 0.2 dB). Conditions: see the layout notes.

---

[Previous: REG_35](reg-35.md) · [Next: REG_37](reg-37.md)
