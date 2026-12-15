# REG_56 — Undocumented (reset 0x1021)

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-56.md) · [Differences](../differences.md)

**Reset:** `0x1021`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`UNDOCUMENTED15_0`](#field-bk4829-56-1-0) | `rw` / `rw` | `0b0001000000100001`<br>`0x1021` | Undocumented; clearing [REG_56&lt;0&gt;](reg-56.md) changed neither squelch nor readings. |

<a id="field-bk4829-56-1-0"></a>
**Bits 15:0 · `UNDOCUMENTED15_0` — Undocumented**

Clearing [REG_4C&lt;15&gt;](reg-4C.md) or [REG_56&lt;0&gt;](reg-56.md) (both 1 after the firmware initialises them) changed neither the squelch nor the glitch, noise or RSSI readings, with a centred strong carrier and permissive or normal squelch thresholds.

---

[Previous: REG_55](reg-55.md) · [Next: REG_57](reg-57.md)
