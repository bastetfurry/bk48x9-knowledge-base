# REG_37 — LDO and reference control

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-37.md) · [Differences](../differences.md)

**Reset:** `0x1F00`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`LDO_REF`](#field-bk4819-37-0-0) | `rw` / `rw` | `0b0001111100000000`<br>`0x1F00` | LDO voltage, DSP voltage, crystal and bandgap enables; not tested on purpose. |

<a id="field-bk4819-37-0-0"></a>
**Bits 15:0 · `LDO_REF` — LDO and reference control**

LDO voltage and bypass bits, DSP voltage, crystal and bandgap enables (Beken doc). Not tested on purpose: wrong values can stop the chip.

---

[Previous: REG_36](reg-36.md) · [Next: REG_38](reg-38.md)
