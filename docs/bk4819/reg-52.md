# REG_52 — Sub-audio detection settings

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-52.md) · [Differences](../differences.md)

**Reset:** `0x028F`

**Notes**

CTCSS detection window and phase-shift tail. The window was measured with 88.5 Hz set and the received tone offset by 0 to 4 Hz; same behaviour on both chips. Measured between a UV-K5 V1 (BK4819) and a UV-K1 (BK4829), each receiving the other, 3 rounds in different orders, status read from [REG_0C](reg-0C.md). TAIL_EN, TAIL_MODE: Measured between a UV-K5 V1 (BK4819) and a UV-K1 (BK4829), each sending to the other at a strong signal, 3 rounds in different orders.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`TAIL_EN`](#field-bk4819-52-0-0) | `rw` / `rw` | `0b0`<br>`0x0` | 1 = send the tail selected by bits 14:13: a CTCSS phase jump, or a 134.4 Hz tone in CDCSS mode. |
| `14:13`<br>`0x6000` | [`TAIL_MODE`](#field-bk4819-52-0-1) | `rw` / `rw` | `0b00`<br>`0x0` | With bit 15 = 1: 00 = 134.4 Hz tail (CDCSS mode), 01/10/11 = 120/180/240 degree CTCSS phase jump. |
| `12`<br>`0x1000` | [`CTCSS_THRESH_UNIT`](#field-bk4819-52-0-2) | `rw` / `rw` | `0b0`<br>`0x0` | Unit of bits 11:6 and 5:0: 0 = 0.1 Hz, 1 = about 0.1 % of the tone. |
| `11:6`<br>`0x0FC0` | [`CTCSS_FOUND_THRESH`](#field-bk4819-52-0-3) | `rw` / `rw` | `0b001010`<br>`0x0A` | Largest frequency error at which a CTCSS tone is detected (0.1 Hz units with bit 12 = 0). |
| `5:0`<br>`0x003F` | [`CTCSS_LOST_THRESH`](#field-bk4819-52-0-4) | `rw` / `rw` | `0b001111`<br>`0x0F` | Frequency error at which a detected CTCSS tone is dropped (0.1 Hz units with bit 12 = 0). |

<a id="field-bk4819-52-0-0"></a>
**Bits 15 · `TAIL_EN` — Phase-shift tail enable**

TX. In CTCSS mode with bits 14:13 = 01/10/11, the 0-to-1 edge of this bit makes one phase jump of the CTCSS tone, which the receiver reports in [REG_0C&lt;13:12&gt;](reg-0C.md#field-bk4819-0C-0-2) (see [REG_0C](reg-0C.md) CTCSS_PHASE). In CDCSS mode with [REG_52&lt;14:13&gt;](reg-52.md#field-bk4819-52-0-1) = 00 (0x828F), the sender replaces the CDCSS code with a steady 134.4 Hz tone for as long as the bit stays set (at least 1.3 s observed): the receiver loses the CDCSS match ([REG_0C&lt;15:14&gt;](reg-0C.md)), flags [REG_0C&lt;10&gt;](reg-0C.md#field-bk4819-0C-0-4) and reads 134.2-134.7 Hz in [REG_68](reg-68.md) (see [REG_0C](reg-0C.md) CTCSS_MATCH). Both chips as sender. On the receiving side this bit does not block detection of a phase jump. Conditions: see the layout notes.

<a id="field-bk4819-52-0-1"></a>
**Bits 14:13 · `TAIL_MODE` — Tail mode**

01, 10 and 11 give 120, 180 and 240 degree jumps, reported by the receiver as the same codes in [REG_0C&lt;13:12&gt;](reg-0C.md#field-bk4819-0C-0-2). 00 in CDCSS mode sends the 134.4 Hz tail tone; 00 in CTCSS mode (0x828F) produced no phase jump and no new [REG_0C&lt;13:12&gt;](reg-0C.md#field-bk4819-0C-0-2) code. Only valid with bit 15 = 1. Conditions: see the layout notes.

<a id="field-bk4819-52-0-2"></a>
**Bits 12 · `CTCSS_THRESH_UNIT` — CTCSS threshold unit**

0 = thresholds in 0.1 Hz, 1 = in about 0.1 % of the tone frequency. With 1 (0x128F) the window is narrower than with 0 (0x028F): a tone 1.5 Hz off is not flagged (88.5 Hz × 0.1 % × 0x0A = 0.9 Hz), and 1 Hz off was lost in 1 of 3 rounds on the BK4819. Conditions: see the layout notes.

<a id="field-bk4819-52-0-3"></a>
**Bits 11:6 · `CTCSS_FOUND_THRESH` — CTCSS found threshold**

With 0x0A (and lost 0x0F) tones up to 1 Hz off are flagged, 1.5 Hz off sits at the edge, 2.5 Hz off is not; with 0x1E (and lost 0x3F) up to 2.5 Hz off are flagged, 4 Hz off not (flagged once in 3 rounds on the BK4829). This fits 0.1 Hz units. Not isolated from the lost threshold: 0x04 with lost 0x0F kept a 1 Hz-off tone flagged once it was flagged. Conditions: see the layout notes.

<a id="field-bk4819-52-0-4"></a>
**Bits 5:0 · `CTCSS_LOST_THRESH` — CTCSS lost threshold**

Hysteresis for an already detected tone: with found 0x04 and lost 0x0F, a tone 1 Hz off stayed flagged after it was detected under a wider setting, so the lost threshold sets how long a match is kept. With 0x3F (found 0x1E) the window reached 2.5 Hz. Conditions: see the layout notes.

---

[Previous: REG_51](reg-51.md) · [Next: REG_53](reg-53.md)
