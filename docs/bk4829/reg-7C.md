# REG_7C — Undocumented (RSSI table in firmware)

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-7C.md) · [Differences](../differences.md)

**Reset:** `0x8000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`NO_EFFECT15_0`](#field-bk4829-7C-1-0) | `rw` / `rw` | `0b1000000000000000`<br>`0x8000` | Reads its reset value 0x8000; no effect of any value with a signal. |

<a id="field-bk4829-7C-1-0"></a>
**Bits 15:0 · `NO_EFFECT15_0` — No effect found (RX with a signal)**

Reads its reset value 0x8000; the tested firmware does not write it. No effect of any value with a signal.

---

[Previous: REG_7B](reg-7B.md) · [Next: REG_7D](reg-7D.md)
