# REG_69 — CDCSS scan result, high

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-69.md) · [Differences](../differences.md)

**Reset:** `0x8A5D`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`CTCSS_MODE_IND_15`](#field-bk4829-69-1-0) | `status` / `ignored` | `0b1`<br>`0x1` | Reads 1 in CTCSS mode (BK4829). |
| `14:12`<br>`0x7000` | [`CONSTANT14_12`](#field-bk4829-69-1-1) | `zero` / `ignored` | `0b000`<br>`0x0` | No function described; reset 0x8A5D. |
| `11:0`<br>`0x0FFF` | [`BITSTREAM_69`](#field-bk4829-69-1-2) | `status` / `ignored` | `0b101001011101`<br>`0xA5D` | Sliding window of the received CDCSS bit stream. |

<a id="field-bk4829-69-1-0"></a>
**Bits 15 · `CTCSS_MODE_IND_15` — CTCSS mode indicator**

[REG_69&lt;15&gt;](reg-69.md#field-bk4829-69-1-0) (not [REG_69&lt;14&gt;](reg-69.md)) read 1 in CTCSS mode.

<a id="field-bk4829-69-1-1"></a>
**Bits 14:12 · `CONSTANT14_12` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-69-1-2"></a>
**Bits 11:0 · `BITSTREAM_69` — Received bit stream**

[REG_69](reg-69.md)/[REG_6A](reg-6A.md) a sliding bit-stream window as on the BK4819.

---

[Previous: REG_68](reg-68.md) · [Next: REG_6A](reg-6A.md)
