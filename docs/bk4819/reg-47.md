# REG_47 — AF output select and options

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-47.md) · [Differences](../differences.md)

**Reset:** `0x6140`

**Notes**

Stored; AF output select and options. Bits 15, 12, 7, [REG_47&lt;5:2&gt;](reg-47.md#field-bk4819-47-0-7) are not described.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`UNDOCUMENTED15`](#field-bk4819-47-0-0) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0. |
| `14`<br>`0x4000` | [`NO_EFFECT14`](#field-bk4819-47-0-1) | `rw` / `rw` | `0b1`<br>`0x1` | No effect in RX or TX. |
| `13`<br>`0x2000` | `AF_INVERSE` | `rw` / `rw` | `0b1`<br>`0x1` | Inverts the AF output; no level change. |
| `12`<br>`0x1000` | [`UNDOCUMENTED12`](#field-bk4819-47-0-3) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0. |
| `11:8`<br>`0x0F00` | [`AF_SELECT`](#field-bk4819-47-0-4) | `rw` / `rw` | `0b0001`<br>`0x1` | Selects what the AF output carries; RX tap order; TX changes only the speaker. |
| `7`<br>`0x0080` | [`UNDOCUMENTED7`](#field-bk4819-47-0-5) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0. |
| `6`<br>`0x0040` | [`UNDOCUMENTED6`](#field-bk4819-47-0-6) | `rw` / `rw` | `0b1`<br>`0x1` | 6 cleared: a DC step at the AF output, tones unchanged; no TX effect. |
| `5:2`<br>`0x003C` | [`UNDOCUMENTED5_2`](#field-bk4819-47-0-7) | `rw` / `rw` | `0b0000`<br>`0x0` | No function described; reset 0. |
| `1`<br>`0x0002` | [`AF_GAIN`](#field-bk4819-47-0-8) | `rw` / `rw` | `0b0`<br>`0x0` | No observed effect on the BK4819 RX audio level or noise. |
| `0`<br>`0x0001` | [`AF_TX_BYPASS`](#field-bk4819-47-0-9) | `rw` / `rw` | `0b0`<br>`0x0` | 1 bypasses TX AF filters and mutes both tones. |

<a id="field-bk4819-47-0-0"></a>
**Bits 15 · `UNDOCUMENTED15` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4819-47-0-1"></a>
**Bits 14 · `NO_EFFECT14` — No effect found (RX and TX)**

Clearing it (0x6140 to 0x2140) changed RX audio by at most 1.3 dB, within the scatter; no effect in TX.

<a id="field-bk4819-47-0-3"></a>
**Bits 12 · `UNDOCUMENTED12` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4819-47-0-4"></a>
**Bits 11:8 · `AF_SELECT` — AF output select**

Selects what the AF output (speaker DAC) carries; full mode table in the appendix. RX tap order: 4/5 = baseband after the IF mixer and AFC; 3 = 11 = 12 (and 9, +4 dB) = raw discriminator output, DC-blocked, before the 300 Hz high-pass and de-emphasis; 13 = after the high-pass; 1 = 14 = final audio; 6 = sub-audio low-pass branch; 8 = NRZ FSK slicer input (only with the FSK receiver on). In TX it changes only what the speaker hears, not the modulation.

<a id="field-bk4819-47-0-5"></a>
**Bits 7 · `UNDOCUMENTED7` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4819-47-0-6"></a>
**Bits 6 · `UNDOCUMENTED6` — Undocumented**

6 cleared: a DC step at the AF output (settles in 0.15 s), tones unchanged; no TX effect.

<a id="field-bk4819-47-0-7"></a>
**Bits 5:2 · `UNDOCUMENTED5_2` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4819-47-0-8"></a>
**Bits 1 · `AF_GAIN` — AF gain with bypass**

No observed effect: 1 vs the radio's 0 ([REG_47](reg-47.md) = 0x6140 in RX) leaves the received tone within 0.7 dB at 300, 1000 and 3000 Hz (4 rounds) and the noise spectrum within 0.7 dB. Its role in the AF bypass modes was not tested. Measured on the UV-K5 V1 in RX under register hold: a UV-K1 sends Tone1 at 300, 1000 and 3000 Hz (strong signal, RSSI about 290-297), the radio's AF output recorded; each value between two references, at least 3 rounds in different orders. The same path resolves [REG_54](reg-54.md)/55 response changes of a few tenths of a dB.

<a id="field-bk4819-47-0-9"></a>
**Bits 0 · `AF_TX_BYPASS` — AF TX filter bypass**

1 = bypass the TX AF filters (LPF2 [REG_43&lt;8:6&gt;](reg-43.md#field-bk4819-43-0-3) and the [REG_2B&lt;2:0&gt;](reg-2B.md) filters) for the mic path, as documented (about +5 dB at 1 kHz). It mutes Tone1. In TX it mutes both Tone1 and Tone2 (-38 to -51 dB).

---

[Previous: REG_46](reg-46.md) · [Next: REG_48](reg-48.md)
