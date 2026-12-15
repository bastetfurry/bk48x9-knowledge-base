# REG_08 — CDCSS code

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-08.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`CDCSS_SELECT`](#field-bk4829-08-1-0) | `zero` / `port` | `0b0`<br>`0x0` | Selects the low or high half of the 23-bit CDCSS word. |
| `14:12`<br>`0x7000` | [`RESERVED14_12`](#field-bk4829-08-1-1) | `zero` / `ignored` | `0b000`<br>`0x0` | No function described; reset 0x0000. |
| `11:0`<br>`0x0FFF` | [`CDCSS_WORD`](#field-bk4829-08-1-2) | `zero` / `port` | `0b000000000000`<br>`0x000` | CDCSS code word, written as two halves; used for RX and TX. |

<a id="field-bk4829-08-1-0"></a>
**Bits 15 · `CDCSS_SELECT` — CDCSS half select**

As on the BK4819 (two halves, RX and TX; code and complement flagged separately).

<a id="field-bk4829-08-1-1"></a>
**Bits 14:12 · `RESERVED14_12` — Reserved**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-08-1-2"></a>
**Bits 11:0 · `CDCSS_WORD` — CDCSS code word**

As on the BK4819 (two halves, RX and TX; code and complement flagged separately; another code not flagged; on air bit 0 first, repeated without a gap).

---

[Previous: REG_07](reg-07.md) · [Next: REG_09](reg-09.md)
