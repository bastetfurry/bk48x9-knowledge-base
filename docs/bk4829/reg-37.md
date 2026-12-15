# REG_37 — LDO and reference control

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-37.md) · [Differences](../differences.md)

**Reset:** `0x1F00`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`LDO_REF`](#field-bk4829-37-1-0) | `rw` / `rw` | `0b0001111100000000`<br>`0x1F00` | Firmware initialises it; bits 15 and 4 undocumented; not tested on purpose. |

<a id="field-bk4829-37-1-0"></a>
**Bits 15:0 · `LDO_REF` — LDO and reference control**

Firmware initialises it; the BK4819 firmware also initialises it. Bits 15 and 4 undocumented. Not tested on purpose.

---

[Previous: REG_36](reg-36.md) · [Next: REG_38](reg-38.md)
