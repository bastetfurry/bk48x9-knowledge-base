# REG_56 — Undocumented (reset 0x1021)

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-56.md) · [Differences](../differences.md)

**Reset:** `0x1021`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`UNDOCUMENTED15_0`](#field-bk4819-56-0-0) | `rw` / `rw` | `0b0001000000100001`<br>`0x1021` | Function unknown; not tested on this chip. Holds all 16 bits; reset 0x1021. |

<a id="field-bk4819-56-0-0"></a>
**Bits 15:0 · `UNDOCUMENTED15_0` — Undocumented**

Function unknown and not tested on the BK4819. All 16 bits hold writes; the reset value 0x1021 is the same as on the BK4829. On the BK4829, clearing [REG_56&lt;0&gt;](reg-56.md) changed neither the squelch nor the glitch, noise or RSSI readings.

---

[Previous: REG_55](reg-55.md) · [Next: REG_57](reg-57.md)
