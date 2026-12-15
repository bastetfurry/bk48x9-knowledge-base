# REG_3D — IF select (BK4819)

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-3D.md) · [Differences](../differences.md)

**Reset:** `0x2AAB`

**Notes**

Sets the IF and so the RX passband position; acts live. Law (26 MHz crystal, f_s = 26 MHz / 1024 = 25.39 kHz): b = [REG_3D&lt;15:13&gt;](reg-3D.md#field-bk4819-3D-0-0), n = [REG_3D&lt;12:0&gt;](reg-3D.md#field-bk4819-3D-0-1); IF_b = 26 MHz / (512 (b + 5)) for b >= 1, b = 0 is zero IF; passband shift = f_s × n / 8192 - IF_b. The default 0x2AAB (IF about 8.46 kHz) gives shift 0; the doc's other values are the nearest n to each IF_b. With [REG_43&lt;5:4&gt;](reg-43.md#field-bk4819-43-0-4) = 10 (wide) the shift doubles. Some values near a block boundary add a second image lobe. On the BK4829 this function is in [REG_1D](reg-1D.md).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`IF_NCO_B`](#field-bk4819-3D-0-0) | `rw` / `rw` | `0b001`<br>`0x1` | IF block selector b ([REG_3D&lt;15:13&gt;](reg-3D.md#field-bk4819-3D-0-0)). |
| `12:0`<br>`0x1FFF` | [`IF_NCO_N`](#field-bk4819-3D-0-1) | `rw` / `rw` | `0b0101010101011`<br>`0x0AAB` | NCO offset n ([REG_3D&lt;12:0&gt;](reg-3D.md#field-bk4819-3D-0-1)). |

<a id="field-bk4819-3D-0-0"></a>
**Bits 15:13 · `IF_NCO_B` — IF / NCO b**

Selects the IF block b in the IF/NCO law; b = 0 is zero IF.

<a id="field-bk4819-3D-0-1"></a>
**Bits 12:0 · `IF_NCO_N` — IF / NCO n**

Sets the NCO / passband offset n in the IF/NCO law.

---

[Previous: REG_3C](reg-3C.md) · [Next: REG_3E](reg-3E.md)
