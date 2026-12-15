# REG_1F — PLL charge pump

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-1F.md) · [Differences](../differences.md)

**Reset:** `0x5454`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:4`<br>`0xFFF0` | [`RESERVED15_4`](#field-bk4819-1F-0-0) | `none` / `none` | `0b010101000101`<br>`0x545` | No function described; reset 0x5454; no matrix access. |
| `3:0`<br>`0x000F` | [`PLL_CP`](#field-bk4819-1F-0-1) | `rw` / `rw` | `0b0100`<br>`0x4` | PLL charge-pump setting; the firmware writes it. |

<a id="field-bk4819-1F-0-0"></a>
**Bits 15:4 · `RESERVED15_4` — Reserved**

The read-back matrix does not list this register.

<a id="field-bk4819-1F-0-1"></a>
**Bits 3:0 · `PLL_CP` — PLL charge pump**

PLL charge-pump setting. The firmware writes it.

---

[Previous: REG_1E](reg-1E.md) · [Next: REG_20](reg-20.md)
