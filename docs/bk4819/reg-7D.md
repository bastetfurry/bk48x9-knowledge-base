# REG_7D — Mic sensitivity and RSSI readout offset

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-7D.md) · [Differences](../differences.md)

**Reset:** `0xE550`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:12`<br>`0xF000` | [`RSSI_OFFSET`](#field-bk4819-7D-0-0) | `rw` / `rw` | `0b1110`<br>`0xE` | RSSI readout offset; -32 counts (-16 dB) per step, modulo 16. |
| `11:5`<br>`0x0FE0` | [`UNDOCUMENTED11_5`](#field-bk4819-7D-0-1) | `rw` / `rw` | `0b0101010`<br>`0x2A` | No function described; reset 0xE550. |
| `4:0`<br>`0x001F` | [`MIC_SENS`](#field-bk4819-7D-0-2) | `rw` / `rw` | `0b10000`<br>`0x10` | Mic sensitivity, 0.50 dB per code. |

<a id="field-bk4819-7D-0-0"></a>
**Bits 15:12 · `RSSI_OFFSET` — RSSI readout offset**

Offset on the RSSI reading: -32 counts (-16 dB) per step, modulo 16 (from 11 = highest down to 10 = lowest). Firmware value 14. The chip squelch uses the offset reading, so a low readout closes it.

<a id="field-bk4819-7D-0-1"></a>
**Bits 11:5 · `UNDOCUMENTED11_5` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-7D-0-2"></a>
**Bits 4:0 · `MIC_SENS` — Mic sensitivity**

Mic gain, 0.50 dB per code, monotonic (code 0 to 31 = 15.5 dB). The firmware sets it.

---

[Previous: REG_7C](reg-7C.md) · [Next: REG_7E](reg-7E.md)
