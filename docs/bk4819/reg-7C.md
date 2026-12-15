# REG_7C — Undocumented (RSSI table in firmware)

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-7C.md) · [Differences](../differences.md)

**Reset:** `0x8000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`NO_EFFECT15_0`](#field-bk4819-7C-0-0) | `rw` / `rw` | `0b1000000000000000`<br>`0x8000` | Undocumented; all bits hold writes and no value has an effect. |

<a id="field-bk4819-7C-0-0"></a>
**Bits 15:0 · `NO_EFFECT15_0` — No effect found (RX)**

All bits hold writes; no effect of any value on audio, RSSI, noise, raw taps or FSK reception.

---

[Previous: REG_7B](reg-7B.md) · [Next: REG_7D](reg-7D.md)
