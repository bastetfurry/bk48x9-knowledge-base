# REG_3B — Crystal frequency, low 16 bits

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-3B.md) · [Differences](../differences.md)

**Reset:** `0x5880`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`XTAL_LOW`](#field-bk4819-3B-0-0) | `rw` / `rw` | `0b0101100010000000`<br>`0x5880` | Crystal frequency, low 16 bits; LSB = 5 Hz, latched at PLL setup. |

<a id="field-bk4819-3B-0-0"></a>
**Bits 15:0 · `XTAL_LOW` — Crystal frequency, low 16 bits**

Low 16 bits of the crystal frequency; LSB = 5 Hz (0.19 ppm at 26 MHz). Firmware trims ppm here (base 22656 + offset). Latched at PLL setup.

---

[Previous: REG_3A](reg-3A.md) · [Next: REG_3C](reg-3C.md)
