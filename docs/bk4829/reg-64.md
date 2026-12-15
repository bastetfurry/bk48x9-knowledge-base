# REG_64 — Voice amplitude (VOX)

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-64.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`CONSTANT15`](#field-bk4829-64-1-0) | `zero` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0x0000. |
| `14:0`<br>`0x7FFF` | [`VOX_AMPLITUDE`](#field-bk4829-64-1-1) | `status` / `ignored` | `0b000000000000000`<br>`0x0000` | VOX amplitude; not measured; constant 0x0D9A with VOX off. |

<a id="field-bk4829-64-1-0"></a>
**Bits 15 · `CONSTANT15` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-64-1-1"></a>
**Bits 14:0 · `VOX_AMPLITUDE` — VOX amplitude**

Not measured; assumed as on the BK4819. [REG_64](reg-64.md) reads a constant 0x0D9A in RX with VOX off.

---

[Previous: REG_63](reg-63.md) · [Next: REG_65](reg-65.md)
