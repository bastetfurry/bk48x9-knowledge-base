# REG_61 — RSSI in dB (undocumented readout)

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-61.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`RSSI_HIGH_BYTE`](#field-bk4819-61-0-0) | `status` / `ignored` | `0b00000000`<br>`0x00` | RSSI high byte; reads 3-4 with no signal, 0 with a carrier. |
| `7:0`<br>`0x00FF` | [`RSSI_DB`](#field-bk4819-61-0-1) | `status` / `ignored` | `0b00000000`<br>`0x00` | RSSI in 1 dB units. |

<a id="field-bk4819-61-0-0"></a>
**Bits 15:8 · `RSSI_HIGH_BYTE` — RSSI high byte**

[REG_61&lt;15:8&gt;](reg-61.md#field-bk4819-61-0-0) read 3-4 with no signal and 0 with a carrier.

<a id="field-bk4819-61-0-1"></a>
**Bits 7:0 · `RSSI_DB` — RSSI in dB**

[REG_61&lt;7:0&gt;](reg-61.md#field-bk4819-61-0-1) = [REG_67](reg-67.md) / 2: the RSSI in 1 dB units.

---

[Previous: REG_60](reg-60.md) · [Next: REG_62](reg-62.md)
