# REG_0A — GPIO input levels

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-0A.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`CONSTANT15_8`](#field-bk4819-0A-0-0) | `zero` / `ignored` | `0b00000000`<br>`0x00` | No function described; reset 0x0000. |
| `7:0`<br>`0x00FF` | `GPIO_IN` | `ro` / `ignored` | `0b00000000`<br>`0x00` | Read-only level of each GPIO pin. |

<a id="field-bk4819-0A-0-0"></a>
**Bits 15:8 · `CONSTANT15_8` — Constant**

The bits always read 0 in the read-back matrix.

---

[Previous: REG_09](reg-09.md) · [Next: REG_0B](reg-0B.md)
