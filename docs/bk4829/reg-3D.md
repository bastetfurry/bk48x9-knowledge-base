# REG_3D — IF select (BK4819)

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-3D.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`RESERVED15_0`](#field-bk4829-3D-1-0) | `none` / `none` | `0b0000000000000000`<br>`0x0000` | No function described; reads 0; the tested writes did not move the RX passband or its image. |

<a id="field-bk4829-3D-1-0"></a>
**Bits 15:0 · `RESERVED15_0` — Reserved**

Reads 0. Writing 0x2AAB, 0x0000 or 0x5556 did not move the RX passband or its image; other write effects are untested. The IF register on the BK4829 is [REG_1D](reg-1D.md).

---

[Previous: REG_3C](reg-3C.md) · [Next: REG_3E](reg-3E.md)
