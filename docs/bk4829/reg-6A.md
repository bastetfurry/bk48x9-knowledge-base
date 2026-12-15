# REG_6A — CDCSS scan result, low

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-6A.md) · [Differences](../differences.md)

**Reset:** `0x0FA5`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:12`<br>`0xF000` | [`CONSTANT15_12`](#field-bk4829-6A-1-0) | `zero` / `ignored` | `0b0000`<br>`0x0` | No function described; reset 0x0FA5. |
| `11:0`<br>`0x0FFF` | [`BITSTREAM_6A`](#field-bk4829-6A-1-1) | `status` / `ignored` | `0b111110100101`<br>`0xFA5` | Sliding window of the received CDCSS bit stream. |

<a id="field-bk4829-6A-1-0"></a>
**Bits 15:12 · `CONSTANT15_12` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-6A-1-1"></a>
**Bits 11:0 · `BITSTREAM_6A` — Received bit stream**

[REG_69](reg-69.md)/[REG_6A](reg-6A.md) a sliding bit-stream window as on the BK4819.

---

[Previous: REG_69](reg-69.md) · [Next: REG_6B](reg-6B.md)
