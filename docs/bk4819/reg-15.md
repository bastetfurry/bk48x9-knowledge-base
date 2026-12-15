# REG_15 — Undocumented (bit 1 shifts RSSI)

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-15.md) · [Differences](../differences.md)

**Reset:** `0x8005`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:2`<br>`0xFFFC` | [`UNDOCUMENTED15_2`](#field-bk4819-15-0-0) | `rw` / `rw` | `0b10000000000001`<br>`0x2001` | No function described; reset 0x8005. |
| `1`<br>`0x0002` | [`RSSI_BIT1`](#field-bk4819-15-0-1) | `rw` / `rw` | `0b0`<br>`0x0` | Device-dependent: an RT-890 reported +34 (about +17 dB); on the UV-K5 V1, bit 1 lowered RSSI by about 5 counts at strong signal (3/3). |
| `0`<br>`0x0001` | [`UNDOCUMENTED0`](#field-bk4819-15-0-2) | `rw` / `rw` | `0b1`<br>`0x1` | No function described; reset 0x8005. |

<a id="field-bk4819-15-0-0"></a>
**Bits 15:2 · `UNDOCUMENTED15_2` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-15-0-1"></a>
**Bits 1 · `RSSI_BIT1` — Undocumented RSSI control**

Legacy RT-890 run: bit 1 set raised RSSI by about 34 counts (about +17 dB on the documented value/2 - 160 scale). On the UV-K5 V1 at a strong signal (RSSI about 330), setting bit 1 lowered RSSI by about 5 counts in 3/3 runs (331/330/330 clear vs 326/325/325 set), while restoring the same value drifted by about 24 counts. The effect is level-dependent; a low/mid-level ladder was not measured. The +34 is not a standing UV-K5 V1 result, and a no-effect claim is not supported either.

<a id="field-bk4819-15-0-2"></a>
**Bits 0 · `UNDOCUMENTED0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_14](reg-14.md) · [Next: REG_16](reg-16.md)
