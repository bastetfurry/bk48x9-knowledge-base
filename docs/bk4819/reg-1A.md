# REG_1A — Crystal oscillator bias

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-1A.md) · [Differences](../differences.md)

**Reset:** `0x5850`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:12`<br>`0xF000` | [`XTAL_REG_VOLTAGE`](#field-bk4819-1A-0-0) | `rw` / `rw` | `0b0101`<br>`0x5` | Crystal regulator voltage setting (Beken doc). |
| `11:8`<br>`0x0F00` | [`XTAL_BIAS_CURRENT`](#field-bk4819-1A-0-1) | `rw` / `rw` | `0b1000`<br>`0x8` | Crystal bias current setting (Beken doc). |
| `7:0`<br>`0x00FF` | [`RESERVED7_0`](#field-bk4819-1A-0-2) | `none` / `none` | `0b01010000`<br>`0x50` | No function described; reset 0x5850; no matrix access. |

<a id="field-bk4819-1A-0-0"></a>
**Bits 15:12 · `XTAL_REG_VOLTAGE` — Crystal regulator voltage**

Crystal regulator voltage setting (bits 15:12), documented only.

<a id="field-bk4819-1A-0-1"></a>
**Bits 11:8 · `XTAL_BIAS_CURRENT` — Crystal bias current**

Crystal bias current setting (bits 11:8), documented only.

<a id="field-bk4819-1A-0-2"></a>
**Bits 7:0 · `RESERVED7_0` — Reserved**

The read-back matrix does not list this register.

---

[Previous: REG_19](reg-19.md) · [Next: REG_1B](reg-1B.md)
