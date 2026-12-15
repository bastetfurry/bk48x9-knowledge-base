# REG_7D — Mic sensitivity and RSSI readout offset

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-7D.md) · [Differences](../differences.md)

**Reset:** `0xE51C`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:12`<br>`0xF000` | [`RSSI_OFFSET`](#field-bk4829-7D-1-0) | `rw` / `rw` | `0b1110`<br>`0xE` | RSSI readout offset as on the BK4819; -32 counts (-16 dB) per code. |
| `11:5`<br>`0x0FE0` | [`UNDOCUMENTED11_5`](#field-bk4829-7D-1-1) | `rw` / `rw` | `0b0101000`<br>`0x28` | No function described; reset 0xE51C. |
| `4:0`<br>`0x001F` | [`MIC_SENS`](#field-bk4829-7D-1-2) | `rw` / `rw` | `0b11100`<br>`0x1C` | Mic sensitivity, 0.50 dB per code. |

<a id="field-bk4829-7D-1-0"></a>
**Bits 15:12 · `RSSI_OFFSET` — RSSI readout offset**

Offset on the RSSI reading as on the BK4819: -32 counts (-16 dB) per code, from B (highest) round to A (lowest); a reading pushed below 0 reads 0. Firmware code E.

<a id="field-bk4829-7D-1-1"></a>
**Bits 11:5 · `UNDOCUMENTED11_5` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-7D-1-2"></a>
**Bits 4:0 · `MIC_SENS` — Mic sensitivity**

0.5 dB per step, flat 400-2500 Hz; 0x1F = +15.5 dB. The firmware leaves it at its lowest setting.

---

[Previous: REG_7C](reg-7C.md) · [Next: REG_7E](reg-7E.md)
