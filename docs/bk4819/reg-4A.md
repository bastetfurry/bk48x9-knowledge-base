# REG_4A — Undocumented (RSSI / noise readout)

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-4A.md) · [Differences](../differences.md)

**Reset:** `0x5450`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | `UNDOCUMENTED15_8` | `rw` / `rw` | `0b01010100`<br>`0x54` | [REG_4A&lt;15:8&gt;](reg-4A.md) no effect at 0/F. |
| `7:4`<br>`0x00F0` | [`RSSI_NOISE_7_4`](#field-bk4819-4A-0-1) | `rw` / `rw` | `0b0101`<br>`0x5` | [REG_4A&lt;7:4&gt;](reg-4A.md#field-bk4819-4A-0-1) lower the RSSI reading; [REG_4A&lt;6:5&gt;](reg-4A.md) = 11 and bit 4 deepen it; bit 7 alone has no measurable RSSI/ex-noise effect at strong signal. |
| `3:0`<br>`0x000F` | [`NOISE_3_0`](#field-bk4819-4A-0-2) | `rw` / `rw` | `0b0000`<br>`0x0` | Bit 3 raises the noise reading; the [REG_4A&lt;2:0&gt;](reg-4A.md) group (111) raised ex-noise by about 2 counts; individual bits 2:0 not isolated. |

<a id="field-bk4819-4A-0-1"></a>
**Bits 7:4 · `RSSI_NOISE_7_4` — RSSI / noise readout**

All bits hold writes. [REG_4A&lt;6:5&gt;](reg-4A.md) = 11 and bit 4 lower the RSSI reading ([REG_4A&lt;7:4&gt;](reg-4A.md#field-bk4819-4A-0-1) = F: about -45) with the audio unchanged: mostly a readout offset. Bit 3 raises the noise reading. [REG_4A&lt;15:8&gt;](reg-4A.md) no effect. Bit 7 alone (0x54D0 vs 0x5450) left RSSI and ex-noise unchanged 3/3 (<=1 count) at strong signal.

<a id="field-bk4819-4A-0-2"></a>
**Bits 3:0 · `NOISE_3_0` — Noise readout**

Bit 3 raises the noise reading. Bits 2:0 as a group (111, bit 3 clear) raised the [REG_65](reg-65.md) ex-noise low byte by about 2 counts (0x17/18 -> 0x19/1A) at strong signal, RSSI unchanged; individual bits 2:0 were not isolated. The earlier [REG_4A&lt;3:0&gt;](reg-4A.md#field-bk4819-4A-0-2) = F group test did not separate [REG_4A&lt;2:0&gt;](reg-4A.md) from bit 3.

---

[Previous: REG_49](reg-49.md) · [Next: REG_4B](reg-4B.md)
