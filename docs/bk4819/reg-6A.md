# REG_6A — CDCSS scan result, low

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-6A.md) · [Differences](../differences.md)

**Reset:** `0x0002`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:12`<br>`0xF000` | [`CONSTANT15_12`](#field-bk4819-6A-0-0) | `zero` / `ignored` | `0b0000`<br>`0x0` | No function described; reset 0x0002. |
| `11:0`<br>`0x0FFF` | [`BITSTREAM_6A`](#field-bk4819-6A-0-1) | `status` / `ignored` | `0b000000000010`<br>`0x002` | Sliding window of the received CDCSS bit stream. |

<a id="field-bk4819-6A-0-0"></a>
**Bits 15:12 · `CONSTANT15_12` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-6A-0-1"></a>
**Bits 11:0 · `BITSTREAM_6A` — Received bit stream**

In CDCSS mode [REG_69&lt;11:0&gt;](reg-69.md#field-bk4819-69-0-3) / [REG_6A&lt;11:0&gt;](reg-6A.md#field-bk4819-6A-0-1) show a sliding window of the received bit stream, at a different rotation in each read, not an aligned code.

---

[Previous: REG_69](reg-69.md) · [Next: REG_6B](reg-6B.md)
