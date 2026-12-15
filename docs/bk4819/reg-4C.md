# REG_4C — Undocumented (reset 0xA520)

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-4C.md) · [Differences](../differences.md)

**Reset:** `0xA520`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`UNDOCUMENTED15_0`](#field-bk4819-4C-0-0) | `rw` / `rw` | `0b1010010100100000`<br>`0xA520` | Function unknown; not tested on this chip. Holds all 16 bits; reset 0xA520. |

<a id="field-bk4819-4C-0-0"></a>
**Bits 15:0 · `UNDOCUMENTED15_0` — Undocumented**

Function unknown and not tested on the BK4819. All 16 bits hold writes; the reset value 0xA520 is the same as on the BK4829. On the BK4829, clearing [REG_4C&lt;15&gt;](reg-4C.md) changed neither the squelch nor the glitch, noise or RSSI readings.

---

[Previous: REG_4B](reg-4B.md) · [Next: REG_4D](reg-4D.md)
