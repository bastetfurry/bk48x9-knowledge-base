# REG_4A — Undocumented (RSSI / noise readout)

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-4A.md) · [Differences](../differences.md)

**Reset:** `0x5448`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`UNDOCUMENTED15_8`](#field-bk4829-4A-1-0) | `rw` / `rw` | `0b01010100`<br>`0x54` | [REG_4A&lt;15:8&gt;](reg-4A.md#field-bk4829-4A-1-0) no effect at 0/F. |
| `7:4`<br>`0x00F0` | [`RSSI_NOISE_7_4`](#field-bk4829-4A-1-1) | `rw` / `rw` | `0b0100`<br>`0x4` | [REG_4A&lt;7:4&gt;](reg-4A.md#field-bk4829-4A-1-1) lowers the RSSI reading as on the BK4819; tones and noise unchanged. |
| `3:0`<br>`0x000F` | `NOISE_3_0` | `rw` / `rw` | `0b1000`<br>`0x8` | [REG_4A&lt;3:0&gt;](reg-4A.md) no effect at 0/F. |

<a id="field-bk4829-4A-1-0"></a>
**Bits 15:8 · `UNDOCUMENTED15_8` — Undocumented (no RX effect at nibble values 0/F)**

[REG_4A&lt;15:8&gt;](reg-4A.md#field-bk4829-4A-1-0) no effect at 0/F. An early run saw no single-bit RX effect.

<a id="field-bk4829-4A-1-1"></a>
**Bits 7:4 · `RSSI_NOISE_7_4` — RSSI / noise readout**

Firmware initialises it. [REG_4A&lt;7:4&gt;](reg-4A.md#field-bk4829-4A-1-1) lowers the RSSI reading as on the BK4819 (7 or F: about -52), tones and noise unchanged. [REG_4A&lt;3:0&gt;](reg-4A.md) and [REG_4A&lt;15:8&gt;](reg-4A.md#field-bk4829-4A-1-0) no effect.

---

[Previous: REG_49](reg-49.md) · [Next: REG_4B](reg-4B.md)
