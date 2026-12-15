# REG_08 — CDCSS code

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-08.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

CDCSS_SELECT, CDCSS_WORD: The 23-bit CDCSS (Golay) word is written in two halves: 15 = 0 with the low 12 bits, then 15 = 1 with the high 11 bits (bit 11 of that half included).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`CDCSS_SELECT`](#field-bk4819-08-0-0) | `zero` / `port` | `0b0`<br>`0x0` | Selects the low or high half of the 23-bit CDCSS word. |
| `14:12`<br>`0x7000` | [`RESERVED14_12`](#field-bk4819-08-0-1) | `zero` / `ignored` | `0b000`<br>`0x0` | No function described; reset 0x0000. |
| `11:0`<br>`0x0FFF` | [`CDCSS_WORD`](#field-bk4819-08-0-2) | `zero` / `port` | `0b000000000000`<br>`0x000` | CDCSS code word, written as two halves; used for RX and TX. |

<a id="field-bk4819-08-0-0"></a>
**Bits 15 · `CDCSS_SELECT` — CDCSS half select**

Write-only (reads 0). Conditions: see the layout notes.

<a id="field-bk4819-08-0-1"></a>
**Bits 14:12 · `RESERVED14_12` — Reserved**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-08-0-2"></a>
**Bits 11:0 · `CDCSS_WORD` — CDCSS code word**

Write-only (reads 0). Used for RX and TX: the receiver flags this code and its complement separately in [REG_0C&lt;15:14&gt;](reg-0C.md); another code (0xD025 vs 0xD023) is not flagged. On air the 23 bits go out bit 0 first and repeat without a gap. Conditions: see the layout notes.

---

[Previous: REG_07](reg-07.md) · [Next: REG_09](reg-09.md)
