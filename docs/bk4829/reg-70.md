# REG_70 — Tone1 / Tone2 enable and gain

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-70.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`TONE1_EN`](#field-bk4829-70-1-0) | `rw` / `rw` | `0b0`<br>`0x0` | 1 enables Tone1; mutes the mic path in TX. |
| `14:13`<br>`0x6000` | [`TONE1_GAIN_EXP`](#field-bk4829-70-1-1) | `rw` / `rw` | `0b00`<br>`0x0` | Tone1 gain exponent (bits 14:13); each step doubles the level. |
| `12:8`<br>`0x1F00` | [`TONE1_GAIN_LIN`](#field-bk4829-70-1-2) | `rw` / `rw` | `0b00000`<br>`0x00` | Tone1 gain mantissa (bits 12:8); adds linearly inside the exponent. |
| `7`<br>`0x0080` | [`TONE2_EN`](#field-bk4829-70-1-3) | `rw` / `rw` | `0b0`<br>`0x0` | 1 enables Tone2; needs Tone1 on. |
| `6:5`<br>`0x0060` | [`TONE2_GAIN_EXP`](#field-bk4829-70-1-4) | `rw` / `rw` | `0b00`<br>`0x0` | Tone2 gain exponent (bits 6:5); each step doubles the level. |
| `4:0`<br>`0x001F` | [`TONE2_GAIN_LIN`](#field-bk4829-70-1-5) | `rw` / `rw` | `0b00000`<br>`0x00` | Tone2 gain mantissa (bits 4:0); adds linearly inside the exponent. |

<a id="field-bk4829-70-1-0"></a>
**Bits 15 · `TONE1_EN` — Tone1 enable**

As on the BK4819 (measured), including the Tone2 gate.

<a id="field-bk4829-70-1-1"></a>
**Bits 14:13 · `TONE1_GAIN_EXP` — Tone1 gain exponent**

Upper two bits of the 7-bit Tone1 gain code; as on the BK4819 (measured), each step doubles the level. Gain 0 is not silent.

<a id="field-bk4829-70-1-2"></a>
**Bits 12:8 · `TONE1_GAIN_LIN` — Tone1 gain mantissa**

Lower five bits of the Tone1 gain code: as on the BK4819 (measured), deviation = k × (32 + mantissa) × 2^exponent within 0.12 dB up to 0x60; k about 10.97 Hz at 1 kHz on the UV-K1 ([REG_40](reg-40.md) = 0x3516). Clips above 0x60 (third harmonic -23 dB at 0x70, -18 dB at 0x7F). Halved while Tone2 is on. Not in the [REG_2C](reg-2C.md)/[REG_2F](reg-2F.md) gain stages. Streamed at 8 kHz with the phase frozen ([REG_31&lt;5&gt;](reg-31.md#field-bk4829-31-1-3)), it works as a 7-bit DAC for the modulator on this floating-point scale.

<a id="field-bk4829-70-1-3"></a>
**Bits 7 · `TONE2_EN` — Tone2 enable**

As on the BK4819 (measured). Also needs Tone1 on to reach the speaker sidetone.

<a id="field-bk4829-70-1-4"></a>
**Bits 6:5 · `TONE2_GAIN_EXP` — Tone2 gain exponent**

Upper two bits of the 7-bit Tone2 gain code; as on the BK4819 (measured).

<a id="field-bk4829-70-1-5"></a>
**Bits 4:0 · `TONE2_GAIN_LIN` — Tone2 gain mantissa**

Lower five bits of the Tone2 gain code: as on the BK4819 (measured), within 0.02 dB up to 0x60, clipping above, k about 5.53 Hz at 1 kHz with Tone1 on (UV-K1); transmitted only while [REG_70&lt;15&gt;](reg-70.md#field-bk4829-70-1-0) = 1.

---

[Previous: REG_6F](reg-6F.md) · [Next: REG_71](reg-71.md)
