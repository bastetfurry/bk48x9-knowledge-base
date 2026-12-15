# REG_76 — Undocumented (holds writes)

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-76.md) · [Differences](../differences.md)

**Reset:** `0xA126`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`UNDOCUMENTED15_0`](#field-bk4819-76-0-0) | `rw` / `rw` | `0b1010000100100110`<br>`0xA126` | Holds writes; function unknown. Reset 0xA126; unchanged in RX. |

<a id="field-bk4819-76-0-0"></a>
**Bits 15:0 · `UNDOCUMENTED15_0` — Undocumented**

All 16 bits hold writes (read-back matrix); reset 0xA126. The value did not change in RX with no signal and with carriers. No function known; no effect test.

---

[Previous: REG_75](reg-75.md) · [Next: REG_77](reg-77.md)
