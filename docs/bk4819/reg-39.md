# REG_39 — RF frequency, high 16 bits

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-39.md) · [Differences](../differences.md)

**Reset:** `0x0271`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`RF_FREQ_HIGH`](#field-bk4819-39-0-0) | `rw` / `rw` | `0b0000001001110001`<br>`0x0271` | RF frequency, high 16 bits in 10 Hz units, written by the firmware. |

<a id="field-bk4819-39-0-0"></a>
**Bits 15:0 · `RF_FREQ_HIGH` — RF frequency, high word**

Firmware writes the RF frequency in 10 Hz units: [REG_38](reg-38.md) = low 16 bits, [REG_39](reg-39.md) = high 16 bits. The register is latched at the next link restart / VCO calibration via [REG_30](reg-30.md).

---

[Previous: REG_38](reg-38.md) · [Next: REG_3A](reg-3A.md)
