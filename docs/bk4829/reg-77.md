# REG_77 — Undocumented (strong-input squelch bit)

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-77.md) · [Differences](../differences.md)

**Reset:** `0xA8FF`

**Notes**

The firmware initialises [REG_77](reg-77.md) on this chip.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`UNDOCUMENTED15_8`](#field-bk4829-77-1-0) | `rw` / `rw` | `0b10101000`<br>`0xA8` | Function unknown; not tested on this chip. |
| `7`<br>`0x0080` | [`SQ_STRONG_CLOSE`](#field-bk4829-77-1-1) | `rw` / `rw` | `0b1`<br>`0x1` | 0 closes the squelch at the strongest level tested only (RSSI about 300), as on the BK4819. |
| `6:5`<br>`0x0060` | [`NO_EFFECT6_5`](#field-bk4829-77-1-2) | `rw` / `rw` | `0b11`<br>`0x3` | No effect found in RX. |
| `4:0`<br>`0x001F` | [`UNDOCUMENTED4_0`](#field-bk4829-77-1-3) | `rw` / `rw` | `0b11111`<br>`0x1F` | Function unknown; not tested on this chip. |

<a id="field-bk4829-77-1-0"></a>
**Bits 15:8 · `UNDOCUMENTED15_8` — Undocumented**

Holds writes; not tested on the BK4829.

<a id="field-bk4829-77-1-1"></a>
**Bits 7 · `SQ_STRONG_CLOSE` — Strong-input squelch close**

[REG_77&lt;7&gt;](reg-77.md#field-bk4829-77-1-1) = 0 closes the squelch only at the strongest level tested (RSSI about 300), as on the BK4819.

<a id="field-bk4829-77-1-2"></a>
**Bits 6:5 · `NO_EFFECT6_5` — No effect found (RX)**

[REG_77&lt;6&gt;](reg-77.md) and [REG_77&lt;5&gt;](reg-77.md): no effect found in RX.

<a id="field-bk4829-77-1-3"></a>
**Bits 4:0 · `UNDOCUMENTED4_0` — Undocumented**

Holds writes; not tested on the BK4829.

---

[Previous: REG_76](reg-76.md) · [Next: REG_78](reg-78.md)
