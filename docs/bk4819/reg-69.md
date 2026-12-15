# REG_69 — CDCSS scan result, high

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-69.md) · [Differences](../differences.md)

**Reset:** `0x8000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`UNDOCUMENTED15`](#field-bk4819-69-0-0) | `ro` / `ignored` | `0b1`<br>`0x1` | No function described; reset 0x8000. |
| `14`<br>`0x4000` | [`CTCSS_MODE_IND_14`](#field-bk4819-69-0-1) | `status` / `ignored` | `0b0`<br>`0x0` | Reads 1 in CTCSS mode (BK4819). |
| `13:12`<br>`0x3000` | [`CONSTANT13_12`](#field-bk4819-69-0-2) | `zero` / `ignored` | `0b00`<br>`0x0` | No function described; reset 0x8000. |
| `11:0`<br>`0x0FFF` | [`BITSTREAM_69`](#field-bk4819-69-0-3) | `status` / `ignored` | `0b000000000000`<br>`0x000` | Sliding window of the received CDCSS bit stream. |

<a id="field-bk4819-69-0-0"></a>
**Bits 15 · `UNDOCUMENTED15` — Undocumented status**

The read-back matrix lists the bits as read-only status.

<a id="field-bk4819-69-0-1"></a>
**Bits 14 · `CTCSS_MODE_IND_14` — CTCSS mode indicator**

[REG_69&lt;14&gt;](reg-69.md#field-bk4819-69-0-1) read 1 in CTCSS mode.

<a id="field-bk4819-69-0-2"></a>
**Bits 13:12 · `CONSTANT13_12` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-69-0-3"></a>
**Bits 11:0 · `BITSTREAM_69` — Received bit stream**

In CDCSS mode [REG_69&lt;11:0&gt;](reg-69.md#field-bk4819-69-0-3) / [REG_6A&lt;11:0&gt;](reg-6A.md#field-bk4819-6A-0-1) show a sliding window of the received bit stream, at a different rotation in each read, not an aligned code.

---

[Previous: REG_68](reg-68.md) · [Next: REG_6A](reg-6A.md)
