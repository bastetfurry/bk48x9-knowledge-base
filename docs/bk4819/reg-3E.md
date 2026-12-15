# REG_3E — Band selection threshold

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-3E.md) · [Differences](../differences.md)

**Reset:** `0x8E6A`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`BAND_THRESH`](#field-bk4819-3E-0-0) | `rw` / `rw` | `0b1000111001101010`<br>`0x8E6A` | VCO band threshold (Beken doc); the firmware sets it on the BK4819. |

<a id="field-bk4819-3E-0-0"></a>
**Bits 15:0 · `BAND_THRESH` — Band selection threshold**

VCO band threshold, about VCO max / 96 / 640 (Beken doc). The firmware sets it on both chips.

---

[Previous: REG_3D](reg-3D.md) · [Next: REG_3F](reg-3F.md)
