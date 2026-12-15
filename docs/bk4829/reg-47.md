# REG_47 — AF output select and options

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-47.md) · [Differences](../differences.md)

**Reset:** `0x6140`

**Notes**

Stored; AF output select and options. Bits 15, 12, 7, [REG_47&lt;5:2&gt;](reg-47.md#field-bk4829-47-1-7) are not described.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`UNDOCUMENTED15`](#field-bk4829-47-1-0) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0. |
| `14`<br>`0x4000` | [`NO_EFFECT14`](#field-bk4829-47-1-1) | `rw` / `rw` | `0b1`<br>`0x1` | No effect on RX audio (one early run). |
| `13`<br>`0x2000` | `AF_INVERSE` | `rw` / `rw` | `0b1`<br>`0x1` | Not measured; assumed as on the BK4819. |
| `12`<br>`0x1000` | [`UNDOCUMENTED12`](#field-bk4829-47-1-3) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0. |
| `11:8`<br>`0x0F00` | [`AF_SELECT`](#field-bk4829-47-1-4) | `rw` / `rw` | `0b0001`<br>`0x1` | RX relative to mode 1 at 400 Hz / 1 kHz / 2.5 kHz; TX speaker map. |
| `7`<br>`0x0080` | [`UNDOCUMENTED7`](#field-bk4829-47-1-5) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0. |
| `6`<br>`0x0040` | `UNDOCUMENTED6` | `rw` / `rw` | `0b1`<br>`0x1` | 6 cleared: up to -1.4 dB at 2.5 kHz. |
| `5:2`<br>`0x003C` | [`UNDOCUMENTED5_2`](#field-bk4829-47-1-7) | `rw` / `rw` | `0b0000`<br>`0x0` | No function described; reset 0. |
| `1`<br>`0x0002` | [`AF_GAIN`](#field-bk4829-47-1-8) | `rw` / `rw` | `0b0`<br>`0x0` | Function not established; bounded strong-level 1 kHz AF test only. |
| `0`<br>`0x0001` | [`AF_TX_BYPASS`](#field-bk4829-47-1-9) | `rw` / `rw` | `0b0`<br>`0x0` | 1 bypasses TX AF filters and mutes both tones. |

<a id="field-bk4829-47-1-0"></a>
**Bits 15 · `UNDOCUMENTED15` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4829-47-1-1"></a>
**Bits 14 · `NO_EFFECT14` — No effect found (RX audio)**

No effect on RX audio in one early run on the UV-K1; not repeated, TX not tested.

<a id="field-bk4829-47-1-3"></a>
**Bits 12 · `UNDOCUMENTED12` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4829-47-1-4"></a>
**Bits 11:8 · `AF_SELECT` — AF output select**

RX relative to mode 1 at 400 Hz / 1 kHz / 2.5 kHz: 3 +16 / +14 / +21 dB (bypasses the RX gain2 stage [REG_48&lt;9:4&gt;](reg-48.md#field-bk4829-48-1-3) and the de-emphasis, not the DAC gain [REG_48&lt;3:0&gt;](reg-48.md)); 9 = 11 = 12 about +7 to +14 dB; 13 different; 0, 2, 8, 10, 14 silent; 4, 5, 13, 15 unstable. TX: mode 2 Tone1, 10 Tone2, 8 FSK, 6/7 CTCSS on the speaker. Full table in the appendix.

<a id="field-bk4829-47-1-5"></a>
**Bits 7 · `UNDOCUMENTED7` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4829-47-1-7"></a>
**Bits 5:2 · `UNDOCUMENTED5_2` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4829-47-1-8"></a>
**Bits 1 · `AF_GAIN` — AF gain with bypass**

Function not established; a 1 kHz AF-tone test left the level unchanged 3/3 on the coarse internal AF meter of a UV-K1 when [REG_47&lt;1&gt;](reg-47.md#field-bk4829-47-1-8) was cleared. Bounded strong-level test only (one UV-K1, one frequency, RX only); the function is not otherwise established.

<a id="field-bk4829-47-1-9"></a>
**Bits 0 · `AF_TX_BYPASS` — AF TX filter bypass**

1 mutes all TX audio, including the tone generators. Do not set it.

---

[Previous: REG_46](reg-46.md) · [Next: REG_48](reg-48.md)
