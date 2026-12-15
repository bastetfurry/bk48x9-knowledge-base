# REG_4C — Undocumented (reset 0xA520)

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-4C.md) · [Differences](../differences.md)

**Reset:** `0xA520`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`UNDOCUMENTED15_0`](#field-bk4829-4C-1-0) | `rw` / `rw` | `0b1010010100100000`<br>`0xA520` | Undocumented; clearing [REG_4C&lt;15&gt;](reg-4C.md) changed neither squelch nor readings. |

<a id="field-bk4829-4C-1-0"></a>
**Bits 15:0 · `UNDOCUMENTED15_0` — Undocumented**

Clearing [REG_4C&lt;15&gt;](reg-4C.md) or [REG_56&lt;0&gt;](reg-56.md) (both 1 after the firmware initialises them) changed neither the squelch nor the glitch, noise or RSSI readings, with a centred strong carrier and permissive or normal squelch thresholds.

---

[Previous: REG_4B](reg-4B.md) · [Next: REG_4D](reg-4D.md)
