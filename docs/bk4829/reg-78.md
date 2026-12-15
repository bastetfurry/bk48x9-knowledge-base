# REG_78 — Squelch: RSSI thresholds

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-78.md) · [Differences](../differences.md)

**Reset:** `0x4846`

**Notes**

[REG_78&lt;15:8&gt;](reg-78.md#field-bk4829-78-1-0) = RSSI threshold to open (opens when [REG_67](reg-67.md) > it), [REG_78&lt;7:0&gt;](reg-78.md#field-bk4829-78-1-1) = to close (closes when [REG_67](reg-67.md) < it), in [REG_67](reg-67.md) counts, as on the BK4819 (measured in the dark).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`RSSI_OPEN`](#field-bk4829-78-1-0) | `rw` / `rw` | `0b01001000`<br>`0x48` | [REG_78&lt;15:8&gt;](reg-78.md#field-bk4829-78-1-0) = RSSI threshold to open ([REG_67](reg-67.md) > it), in [REG_67](reg-67.md) counts. |
| `7:0`<br>`0x00FF` | [`RSSI_CLOSE`](#field-bk4829-78-1-1) | `rw` / `rw` | `0b01000110`<br>`0x46` | [REG_78&lt;7:0&gt;](reg-78.md#field-bk4829-78-1-1) = to close ([REG_67](reg-67.md) < it), in [REG_67](reg-67.md) counts. |

<a id="field-bk4829-78-1-0"></a>
**Bits 15:8 · `RSSI_OPEN` — RSSI threshold to open**

[REG_78&lt;15:8&gt;](reg-78.md#field-bk4829-78-1-0) = RSSI threshold to open ([REG_67](reg-67.md) > it), in [REG_67](reg-67.md) counts. Conditions: see the layout notes.

<a id="field-bk4829-78-1-1"></a>
**Bits 7:0 · `RSSI_CLOSE` — RSSI threshold to close**

[REG_78&lt;7:0&gt;](reg-78.md#field-bk4829-78-1-1) = to close ([REG_67](reg-67.md) < it), in [REG_67](reg-67.md) counts. Conditions: see the layout notes.

---

[Previous: REG_77](reg-77.md) · [Next: REG_79](reg-79.md)
