# REG_1D — IF / NCO select (BK4829)

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-1D.md) · [Differences](../differences.md)

**Reset:** `0x2AAB`

**Notes**

The BK4829's IF/NCO register, same law as the BK4819's [REG_3D](reg-3D.md): b = [REG_3D&lt;15:13&gt;](reg-3D.md), n = [REG_3D&lt;12:0&gt;](reg-3D.md), passband shift = f_s × n / 8192 - 26 MHz / (512 (b + 5)); b = 0 is zero IF. Resets to 0x2AAB, the BK4819 [REG_3D](reg-3D.md) default (IF about 8.46 kHz); the firmware sets the IF to 4232 Hz (derived from its register value; also shift 0). Acts live. In FM the firmware's AFC cancels a shift within 300 ms: set [REG_73&lt;4&gt;](reg-73.md#field-bk4829-73-1-4) = 1 (AFC off) to hold one.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`IF_NCO_B`](#field-bk4829-1D-1-0) | `rw` / `rw` | `0b001`<br>`0x1` | IF block selector b ([REG_1D&lt;15:13&gt;](reg-1D.md#field-bk4829-1D-1-0)). |
| `12:0`<br>`0x1FFF` | [`IF_NCO_N`](#field-bk4829-1D-1-1) | `rw` / `rw` | `0b0101010101011`<br>`0x0AAB` | NCO offset n ([REG_1D&lt;12:0&gt;](reg-1D.md#field-bk4829-1D-1-1)). |

<a id="field-bk4829-1D-1-0"></a>
**Bits 15:13 · `IF_NCO_B` — IF / NCO b**

Selects the IF block b in the IF/NCO law; b = 0 is zero IF.

<a id="field-bk4829-1D-1-1"></a>
**Bits 12:0 · `IF_NCO_N` — IF / NCO n**

Sets the NCO / passband offset n in the IF/NCO law.

---

[Previous: REG_1C](reg-1C.md) · [Next: REG_1E](reg-1E.md)
