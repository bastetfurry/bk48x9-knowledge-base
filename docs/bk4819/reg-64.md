# REG_64 — Voice amplitude (VOX)

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-64.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`CONSTANT15`](#field-bk4819-64-0-0) | `zero` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0x0000. |
| `14:0`<br>`0x7FFF` | [`VOX_AMPLITUDE`](#field-bk4819-64-0-1) | `status` / `ignored` | `0b000000000000000`<br>`0x0000` | VOX amplitude; coarse readings; constant 0x0004 with VOX off. |

<a id="field-bk4819-64-0-0"></a>
**Bits 15 · `CONSTANT15` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-64-0-1"></a>
**Bits 14:0 · `VOX_AMPLITUDE` — VOX amplitude**

VOX amplitude (needs [REG_31&lt;2&gt;](reg-31.md#field-bk4819-31-0-6) = 1). 1 kHz mic tone at -30 / -20 / -10 dBFS reads about 0x4F-0xAA / 0x110-0x13C / 0x2A0-0x307 (coarse); idle 0x03-0x77. Not changed by the mic gain fields in RX. [REG_64](reg-64.md) reads a constant 0x0004 in RX with VOX off.

---

[Previous: REG_63](reg-63.md) · [Next: REG_65](reg-65.md)
