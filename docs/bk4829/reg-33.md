# REG_33 — GPIO output enable and value

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-33.md) · [Differences](../differences.md)

**Reset:** `0xFF00`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`GPIO_OE`](#field-bk4829-33-1-0) | `rw` / `rw` | `0b11111111`<br>`0xFF` | GPIO output disable per pin (1 = off). |
| `7:0`<br>`0x00FF` | [`GPIO_VALUE`](#field-bk4829-33-1-1) | `rw` / `rw` | `0b00000000`<br>`0x00` | GPIO output level. |

<a id="field-bk4829-33-1-0"></a>
**Bits 15:8 · `GPIO_OE` — GPIO output disable**

Not measured; assumed as on the BK4819.

<a id="field-bk4829-33-1-1"></a>
**Bits 7:0 · `GPIO_VALUE` — GPIO output level**

Not measured; assumed as on the BK4819.

---

[Previous: REG_32](reg-32.md) · [Next: REG_34](reg-34.md)
