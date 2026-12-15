# REG_0F — AGC state (status)

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-0F.md) · [Differences](../differences.md)

**Reset:** `0x63DE`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`AGC_INDEX`](#field-bk4829-0F-1-0) | `status` / `ignored` | `0b011`<br>`0x3` | AGC index; read-only. |
| `12:10`<br>`0x1C00` | [`CONSTANT12_10`](#field-bk4829-0F-1-1) | `zero` / `ignored` | `0b000`<br>`0x0` | The index is not repeated; reads 0. |
| `9:0`<br>`0x03FF` | [`AGC_GAIN_WORD`](#field-bk4829-0F-1-2) | `status` / `ignored` | `0b1111011110`<br>`0x3DE` | Gain word of the selected AGC index. |

<a id="field-bk4829-0F-1-0"></a>
**Bits 15:13 · `AGC_INDEX` — AGC index**

Read-only: (AGC index << 13) | the gain word of that index.

<a id="field-bk4829-0F-1-1"></a>
**Bits 12:10 · `CONSTANT12_10` — Constant**

Unlike the BK4819 the index is not repeated in [REG_0F&lt;12:10&gt;](reg-0F.md#field-bk4829-0F-1-1).

<a id="field-bk4829-0F-1-2"></a>
**Bits 9:0 · `AGC_GAIN_WORD` — AGC gain word in use**

10-13 for indices 0-3, 0x0000 for 4-6, 14 for 7 (all eight measured with the index fixed, dark and with a carrier).

---

[Previous: REG_0E](reg-0E.md) · [Next: REG_10](reg-10.md)
