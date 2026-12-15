# REG_33 — GPIO output enable and value

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-33.md) · [Differences](../differences.md)

**Reset:** `0xFF00`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`GPIO_OE`](#field-bk4819-33-0-0) | `rw` / `rw` | `0b11111111`<br>`0xFF` | GPIO output disable per pin (1 = off). |
| `7:0`<br>`0x00FF` | [`GPIO_VALUE`](#field-bk4819-33-0-1) | `rw` / `rw` | `0b00000000`<br>`0x00` | GPIO output level. |

<a id="field-bk4819-33-0-0"></a>
**Bits 15:8 · `GPIO_OE` — GPIO output disable**

[REG_33&lt;15:8&gt;](reg-33.md#field-bk4819-33-0-0) output disable per pin (1 = off), [REG_33&lt;7:0&gt;](reg-33.md#field-bk4819-33-0-1) output level.

<a id="field-bk4819-33-0-1"></a>
**Bits 7:0 · `GPIO_VALUE` — GPIO output level**

[REG_33&lt;15:8&gt;](reg-33.md#field-bk4819-33-0-0) output disable per pin (1 = off), [REG_33&lt;7:0&gt;](reg-33.md#field-bk4819-33-0-1) output level.

---

[Previous: REG_32](reg-32.md) · [Next: REG_34](reg-34.md)
