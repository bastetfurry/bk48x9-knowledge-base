# REG_6E — Undocumented status (BK4829 tone-dependent)

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-6E.md) · [Differences](../differences.md)

**Reset:** `0x4F00`

**Notes**

Unchanged by a carrier, by the squelch state and by [REG_47&lt;11:8&gt;](reg-47.md#field-bk4819-47-0-4).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`STATUS_15_13`](#field-bk4819-6E-0-0) | `status` / `ignored` | `0b010`<br>`0x2` | Undocumented status; [REG_6E&lt;15:12&gt;](reg-6E.md) read 4. |
| `12`<br>`0x1000` | [`STATUS_12`](#field-bk4819-6E-0-1) | `status` / `ignored` | `0b0`<br>`0x0` | Undocumented status; [REG_6E&lt;15:12&gt;](reg-6E.md) read 4. |
| `11:8`<br>`0x0F00` | [`DAC_GAIN_READBACK`](#field-bk4819-6E-0-2) | `alias` / `ignored` | `0b1111`<br>`0xF` | Reads back the AF DAC gain [REG_48&lt;3:0&gt;](reg-48.md#field-bk4819-48-0-4). |
| `7:0`<br>`0x00FF` | [`CONSTANT7_0`](#field-bk4819-6E-0-3) | `zero` / `ignored` | `0b00000000`<br>`0x00` | Reads 0. |

<a id="field-bk4819-6E-0-0"></a>
**Bits 15:13 · `STATUS_15_13` — Undocumented status**

[REG_6E&lt;15:12&gt;](reg-6E.md) read 4 and [REG_6E&lt;7:0&gt;](reg-6E.md#field-bk4819-6E-0-3) read 0.

<a id="field-bk4819-6E-0-1"></a>
**Bits 12 · `STATUS_12` — Undocumented status**

[REG_6E&lt;15:12&gt;](reg-6E.md) read 4 and [REG_6E&lt;7:0&gt;](reg-6E.md#field-bk4819-6E-0-3) read 0.

<a id="field-bk4819-6E-0-2"></a>
**Bits 11:8 · `DAC_GAIN_READBACK` — AF DAC gain read-back**

Not a status register: reads 0x4000 | ([REG_48&lt;3:0&gt;](reg-48.md#field-bk4819-48-0-4) << 8), i.e. [REG_6E&lt;11:8&gt;](reg-6E.md#field-bk4819-6E-0-2) read-back the AF DAC gain [REG_48&lt;3:0&gt;](reg-48.md#field-bk4819-48-0-4); [REG_6E&lt;15:12&gt;](reg-6E.md) read 4 and [REG_6E&lt;7:0&gt;](reg-6E.md#field-bk4819-6E-0-3) read 0.

<a id="field-bk4819-6E-0-3"></a>
**Bits 7:0 · `CONSTANT7_0` — Constant**

[REG_6E&lt;7:0&gt;](reg-6E.md#field-bk4819-6E-0-3) read 0.

---

[Previous: REG_6D](reg-6D.md) · [Next: REG_6F](reg-6F.md)
