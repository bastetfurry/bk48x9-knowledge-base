# REG_35 — GPIO 0-3 output function

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-35.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`GPIO_FUNC_35`](#field-bk4819-35-0-0) | `rw` / `rw` | `0b0000000000000000`<br>`0x0000` | 4-bit GPIO function per pin for GPIO0-3. |

<a id="field-bk4819-35-0-0"></a>
**Bits 15:0 · `GPIO_FUNC_35` — GPIO output function**

A 4-bit function per pin for GPIO0-3 ([REG_34](reg-34.md) holds GPIO4-6): 0 level, 1 interrupt, 2 squelch, 3 VOX, 4-6 sub-audio compare, 7 tail, 8 DTMF symbol flag, 9 sub-audio digital wave.

---

[Previous: REG_34](reg-34.md) · [Next: REG_36](reg-36.md)
