# REG_0A — GPIO input levels

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-0A.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`CONSTANT15_8`](#field-bk4829-0A-1-0) | `zero` / `ignored` | `0b00000000`<br>`0x00` | No function described; reset 0x0000. |
| `7:0`<br>`0x00FF` | `GPIO_IN` | `ro` / `ignored` | `0b00000000`<br>`0x00` | Not measured; assumed as on the BK4819. |

<a id="field-bk4829-0A-1-0"></a>
**Bits 15:8 · `CONSTANT15_8` — Constant**

The bits always read 0 in the read-back matrix.

---

[Previous: REG_09](reg-09.md) · [Next: REG_0B](reg-0B.md)
