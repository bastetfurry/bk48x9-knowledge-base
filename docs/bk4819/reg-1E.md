# REG_1E — Undocumented (front end and tone path)

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-1E.md) · [Differences](../differences.md)

**Reset:** `0x4C51`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`TONE_PATH_15_14`](#field-bk4819-1E-0-0) | `rw` / `rw` | `0b01`<br>`0x1` | No effect for 00 and 01. |
| `13:12`<br>`0x3000` | [`FRONT_END_13_12`](#field-bk4819-1E-0-1) | `rw` / `rw` | `0b00`<br>`0x0` | Undocumented front-end bits 13:12; see the [REG_1E&lt;11:8&gt;](reg-1E.md) group for the deafening law. |
| `11:10`<br>`0x0C00` | [`TONE_PATH_11_10`](#field-bk4819-1E-0-2) | `rw` / `rw` | `0b11`<br>`0x3` | Must be 11 in TX; other values remove or move the carrier. |
| `9`<br>`0x0200` | [`TONE_PATH_9`](#field-bk4819-1E-0-3) | `rw` / `rw` | `0b0`<br>`0x0` | No effect alone; an early RT-890 run reported -1.8 dB. |
| `8`<br>`0x0100` | [`FRONT_END_8`](#field-bk4819-1E-0-4) | `rw` / `rw` | `0b0`<br>`0x0` | Front-end bit 8; part of the [REG_1E&lt;11:8&gt;](reg-1E.md) group; isolated alone at strong signal with no material RSSI/ex-noise change. |
| `7:0`<br>`0x00FF` | `FRONT_END_7_0` | `rw` / `rw` | `0b01010001`<br>`0x51` | [REG_1E&lt;7:0&gt;](reg-1E.md) no effect on audio or FSK. |

<a id="field-bk4819-1E-0-0"></a>
**Bits 15:14 · `TONE_PATH_15_14` — Tone path**

[REG_1E&lt;15:14&gt;](reg-1E.md#field-bk4819-1E-0-0) = 00/01: no effect.

<a id="field-bk4819-1E-0-1"></a>
**Bits 13:12 · `FRONT_END_13_12` — Undocumented front end**

All bits hold writes. Deaf when 11 = 0, when [REG_1E&lt;11:8&gt;](reg-1E.md) = 1000, or when 15 = 1; normal for [REG_1E&lt;11:8&gt;](reg-1E.md) = A/C/E and [REG_1E&lt;15:12&gt;](reg-1E.md) = 0/4/6. [REG_1E&lt;7:0&gt;](reg-1E.md) no effect on audio or FSK.

<a id="field-bk4819-1E-0-2"></a>
**Bits 11:10 · `TONE_PATH_11_10` — Tone path**

TX (UV-K5 V1): [REG_1E&lt;11:10&gt;](reg-1E.md#field-bk4819-1E-0-2) must be 11; any other value leaves no carrier within 100 kHz. 10/11: the carrier drops by about 30 dB and moves 1.6 to 4.7 kHz, unstable (once the full carrier without modulation)

<a id="field-bk4819-1E-0-3"></a>
**Bits 9 · `TONE_PATH_9` — Tone path**

9 and 14 alone: no effect (below 0.2 dB); an early RT-890 run reported -1.8 dB (9) and -2.5 dB (14).

<a id="field-bk4819-1E-0-4"></a>
**Bits 8 · `FRONT_END_8` — Undocumented front end**

Part of the [REG_1E&lt;11:8&gt;](reg-1E.md) front-end group: the receiver is deaf when [REG_1E&lt;11:8&gt;](reg-1E.md) = 1000. Bit 8 alone ([REG_1E&lt;11:8&gt;](reg-1E.md) 1100 -> 1101) left RSSI and ex-noise within 1 count 3/3 at strong signal; the group 1111 was also within 1 count. Bit 8 is group-only at this level; see the [REG_1E&lt;13:12&gt;](reg-1E.md#field-bk4819-1E-0-1) field for the group law.

---

[Previous: REG_1D](reg-1D.md) · [Next: REG_1F](reg-1F.md)
