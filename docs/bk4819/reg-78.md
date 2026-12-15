# REG_78 — Squelch: RSSI thresholds

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-78.md) · [Differences](../differences.md)

**Reset:** `0x4846`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`RSSI_OPEN`](#field-bk4819-78-0-0) | `rw` / `rw` | `0b01001000`<br>`0x48` | [REG_78&lt;15:8&gt;](reg-78.md#field-bk4819-78-0-0) = RSSI threshold to open (RSSI > it), in [REG_67](reg-67.md) counts (0.5 dB). |
| `7:0`<br>`0x00FF` | [`RSSI_CLOSE`](#field-bk4819-78-0-1) | `rw` / `rw` | `0b01000110`<br>`0x46` | [REG_78&lt;7:0&gt;](reg-78.md#field-bk4819-78-0-1) = RSSI threshold to close (RSSI < it), in [REG_67](reg-67.md) counts (0.5 dB); cannot close above RSSI 255. |

<a id="field-bk4819-78-0-0"></a>
**Bits 15:8 · `RSSI_OPEN` — RSSI threshold to open**

[REG_78&lt;15:8&gt;](reg-78.md#field-bk4819-78-0-0) = RSSI threshold to open (opens when RSSI > it), [REG_78&lt;7:0&gt;](reg-78.md#field-bk4819-78-0-1) = to close (closes when RSSI < it), in [REG_67](reg-67.md) counts (0.5 dB), compared with the corrected reading ([REG_7D](reg-7D.md), [REG_7B](reg-7B.md) move the edge)

<a id="field-bk4819-78-0-1"></a>
**Bits 7:0 · `RSSI_CLOSE` — RSSI threshold to close**

[REG_78&lt;15:8&gt;](reg-78.md#field-bk4819-78-0-0) = RSSI threshold to open (opens when RSSI > it), [REG_78&lt;7:0&gt;](reg-78.md#field-bk4819-78-0-1) = to close (closes when RSSI < it), in [REG_67](reg-67.md) counts (0.5 dB), compared with the corrected reading ([REG_7D](reg-7D.md), [REG_7B](reg-7B.md) move the edge). 8 bits: it cannot close above RSSI 255.

---

[Previous: REG_77](reg-77.md) · [Next: REG_79](reg-79.md)
