# REG_38 — RF frequency, low 16 bits

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-38.md) · [Differences](../differences.md)

**Reset:** `0x3A98`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`RF_FREQ_LOW`](#field-bk4819-38-0-0) | `rw` / `rw` | `0b0011101010011000`<br>`0x3A98` | RF frequency, low 16 bits in 10 Hz units, written by the firmware. |

<a id="field-bk4819-38-0-0"></a>
**Bits 15:0 · `RF_FREQ_LOW` — RF frequency, low word**

Firmware writes the RF frequency in 10 Hz units: [REG_38](reg-38.md) = low 16 bits, [REG_39](reg-39.md) = high 16 bits. The register is latched at the next link restart / VCO calibration via [REG_30](reg-30.md).

---

[Previous: REG_37](reg-37.md) · [Next: REG_39](reg-39.md)
