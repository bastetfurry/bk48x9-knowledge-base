# REG_70 — Tone1 / Tone2 enable and gain

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-70.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`TONE1_EN`](#field-bk4819-70-0-0) | `rw` / `rw` | `0b0`<br>`0x0` | 1 enables Tone1; mutes the mic path in TX. |
| `14:13`<br>`0x6000` | [`TONE1_GAIN_EXP`](#field-bk4819-70-0-1) | `rw` / `rw` | `0b00`<br>`0x0` | Tone1 gain exponent (bits 14:13); each step doubles the level. |
| `12:8`<br>`0x1F00` | [`TONE1_GAIN_LIN`](#field-bk4819-70-0-2) | `rw` / `rw` | `0b00000`<br>`0x00` | Tone1 gain mantissa (bits 12:8); adds linearly inside the exponent. |
| `7`<br>`0x0080` | [`TONE2_EN`](#field-bk4819-70-0-3) | `rw` / `rw` | `0b0`<br>`0x0` | 1 enables Tone2; needs Tone1 on. |
| `6:5`<br>`0x0060` | [`TONE2_GAIN_EXP`](#field-bk4819-70-0-4) | `rw` / `rw` | `0b00`<br>`0x0` | Tone2 gain exponent (bits 6:5); each step doubles the level. |
| `4:0`<br>`0x001F` | [`TONE2_GAIN_LIN`](#field-bk4819-70-0-5) | `rw` / `rw` | `0b00000`<br>`0x00` | Tone2 gain mantissa (bits 4:0); adds linearly inside the exponent. |

<a id="field-bk4819-70-0-0"></a>
**Bits 15 · `TONE1_EN` — Tone1 enable**

1 = Tone1 on. In TX it is transmitted and the mic path is muted while it is on. It also gates Tone2: with 0, Tone2 is not transmitted either.

<a id="field-bk4819-70-0-1"></a>
**Bits 14:13 · `TONE1_GAIN_EXP` — Tone1 gain exponent**

Upper two bits of the 7-bit Tone1 floating gain code; each step doubles the level. Gain 0 is not silent (1/8 of 0x60).

<a id="field-bk4819-70-0-2"></a>
**Bits 12:8 · `TONE1_GAIN_LIN` — Tone1 gain mantissa**

Lower five bits of the Tone1 gain code: deviation = k × (32 + mantissa) × 2^exponent, within 0.12 dB from 0x00 to 0x60. Above 0x60 the tone clips (third harmonic about -23 dB at 0x70, -14 dB at 0x7F on the UV-K5 V1, where 0x7F gives less level than 0x70): use 0x60 or less for a clean tone, as with the sub-audio level [REG_51&lt;6:0&gt;](reg-51.md). k is about 8.35 Hz at 1 kHz on the UV-K5 V1 with [REG_40](reg-40.md) = 0x34D0; it depends on the board and on [REG_40](reg-40.md). An earlier RT-890 law, 1107 Hz + 34.6 Hz × gain for gains 1-16, is this law below 0x20. While Tone2 is on, Tone1 has half its level. Takes effect at once.

<a id="field-bk4819-70-0-3"></a>
**Bits 7 · `TONE2_EN` — Tone2 enable**

1 = Tone2 on. Transmitted only while [REG_70&lt;15&gt;](reg-70.md#field-bk4819-70-0-0) = 1; while both are on, Tone1 has half its level and Tone2 the same scale.

<a id="field-bk4819-70-0-4"></a>
**Bits 6:5 · `TONE2_GAIN_EXP` — Tone2 gain exponent**

Upper two bits of the 7-bit Tone2 gain code, same floating-point code as Tone1.

<a id="field-bk4819-70-0-5"></a>
**Bits 4:0 · `TONE2_GAIN_LIN` — Tone2 gain mantissa**

Lower five bits of the Tone2 gain code: deviation = k × (32 + mantissa) × 2^exponent, within 0.14 dB up to 0x60, clipping above. Tone2 is transmitted only while Tone1 is enabled ([REG_70&lt;15&gt;](reg-70.md#field-bk4819-70-0-0) = 1); its scale then equals Tone1's while both are on, half of Tone1 alone (UV-K5 V1: k about 4.20 Hz at 1 kHz). The firmware also uses it as the FSK modulator gain.

---

[Previous: REG_6F](reg-6F.md) · [Next: REG_71](reg-71.md)
