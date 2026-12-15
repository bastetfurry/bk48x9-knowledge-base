# REG_3C — Crystal frequency, high bits and mode

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-3C.md) · [Differences](../differences.md)

**Reset:** `0x4F88`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`XTAL_HIGH`](#field-bk4819-3C-0-0) | `rw` / `rw` | `0b01001111`<br>`0x4F` | Crystal frequency, high 8 bits. |
| `7:6`<br>`0x00C0` | [`XTAL_MODE`](#field-bk4819-3C-0-1) | `rw` / `rw` | `0b10`<br>`0x2` | Crystal mode: 00 13 MHz, 01 19.2 MHz, 10 26 MHz, 11 38.4 MHz. |
| `5:0`<br>`0x003F` | [`RESERVED5_0`](#field-bk4819-3C-0-2) | `none` / `none` | `0b001000`<br>`0x08` | No function described; reset 0x4F88; no matrix access. |

<a id="field-bk4819-3C-0-0"></a>
**Bits 15:8 · `XTAL_HIGH` — Crystal frequency, high 8 bits**

[REG_3C&lt;15:8&gt;](reg-3C.md#field-bk4819-3C-0-0) = crystal frequency high 8 bits; [REG_3C&lt;7:6&gt;](reg-3C.md#field-bk4819-3C-0-1) = crystal mode: 00 13 MHz, 01 19.2 MHz, 10 26 MHz, 11 38.4 MHz.

<a id="field-bk4819-3C-0-1"></a>
**Bits 7:6 · `XTAL_MODE` — Crystal mode**

[REG_3C&lt;7:6&gt;](reg-3C.md#field-bk4819-3C-0-1) = crystal mode: 00 13 MHz, 01 19.2 MHz, 10 26 MHz, 11 38.4 MHz.

<a id="field-bk4819-3C-0-2"></a>
**Bits 5:0 · `RESERVED5_0` — Reserved**

The read-back matrix does not list this register.

---

[Previous: REG_3B](reg-3B.md) · [Next: REG_3D](reg-3D.md)
