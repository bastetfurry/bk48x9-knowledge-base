# REG_77 — Undocumented (strong-input squelch bit)

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-77.md) · [Differences](../differences.md)

**Reset:** `0xA8FF`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`NO_EFFECT15_8`](#field-bk4819-77-0-0) | `rw` / `rw` | `0b10101000`<br>`0xA8` | No effect found in RX. |
| `7`<br>`0x0080` | [`SQ_STRONG_CLOSE`](#field-bk4819-77-0-1) | `rw` / `rw` | `0b1`<br>`0x1` | 0 closes the squelch at very strong input only (RSSI above about 300). |
| `6:0`<br>`0x007F` | [`NO_EFFECT6_0`](#field-bk4819-77-0-2) | `rw` / `rw` | `0b1111111`<br>`0x7F` | No effect found in RX. |

<a id="field-bk4819-77-0-0"></a>
**Bits 15:8 · `NO_EFFECT15_8` — No effect found (RX)**

Holds writes; no effect found in RX.

<a id="field-bk4819-77-0-1"></a>
**Bits 7 · `SQ_STRONG_CLOSE` — Strong-input squelch close**

[REG_77&lt;7&gt;](reg-77.md#field-bk4819-77-0-1) = 0 closes the squelch only at very strong input (RSSI above about 300, roughly -10 dBm), whatever the AGC index; the squelch then stays closed 2-3 s after the bit is set again.

<a id="field-bk4819-77-0-2"></a>
**Bits 6:0 · `NO_EFFECT6_0` — No effect found (RX)**

Holds writes; no effect found in RX.

---

[Previous: REG_76](reg-76.md) · [Next: REG_78](reg-78.md)
