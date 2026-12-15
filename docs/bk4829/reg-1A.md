# REG_1A — Crystal oscillator bias

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-1A.md) · [Differences](../differences.md)

**Reset:** `0x5850`

**Notes**

Not measured; assumed as on the BK4819. A write/read-back test on a UV-K1 wrote [REG_1A](reg-1A.md) = 0xA544 and restored 5844 exactly, 3/3 in one key-up; RSSI read 302 unchanged at one strong 144.925 MHz level. This is writability, not a crystal bias/regulator measurement; an unchanged RSSI is not a no-effect result.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:12`<br>`0xF000` | [`XTAL_REG_VOLTAGE`](#field-bk4829-1A-1-0) | `rw` / `rw` | `0b0101`<br>`0x5` | Not measured; assumed as on the BK4819. |
| `11:8`<br>`0x0F00` | [`XTAL_BIAS_CURRENT`](#field-bk4829-1A-1-1) | `rw` / `rw` | `0b1000`<br>`0x8` | Not measured; assumed as on the BK4819. |
| `7:0`<br>`0x00FF` | [`RESERVED7_0`](#field-bk4829-1A-1-2) | `none` / `none` | `0b01010000`<br>`0x50` | No function described; reset 0x5850; no matrix access. |

<a id="field-bk4829-1A-1-0"></a>
**Bits 15:12 · `XTAL_REG_VOLTAGE` — Crystal regulator voltage**

Crystal regulator voltage setting (bits 15:12); not measured on the BK4829.

<a id="field-bk4829-1A-1-1"></a>
**Bits 11:8 · `XTAL_BIAS_CURRENT` — Crystal bias current**

Crystal bias current setting (bits 11:8); not measured on the BK4829.

<a id="field-bk4829-1A-1-2"></a>
**Bits 7:0 · `RESERVED7_0` — Reserved**

The read-back matrix does not list this register.

---

[Previous: REG_19](reg-19.md) · [Next: REG_1B](reg-1B.md)
