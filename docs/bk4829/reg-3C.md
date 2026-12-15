# REG_3C — Crystal frequency, high bits and mode

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-3C.md) · [Differences](../differences.md)

**Reset:** `0x4F88`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`XTAL_HIGH`](#field-bk4829-3C-1-0) | `rw` / `rw` | `0b01001111`<br>`0x4F` | Not measured; assumed as on the BK4819. |
| `7:6`<br>`0x00C0` | `XTAL_MODE` | `rw` / `rw` | `0b10`<br>`0x2` | Not measured; assumed as on the BK4819. |
| `5:0`<br>`0x003F` | [`RESERVED5_0`](#field-bk4829-3C-1-2) | `none` / `none` | `0b001000`<br>`0x08` | No function described; reset 0x4F88; no matrix access. |

<a id="field-bk4829-3C-1-0"></a>
**Bits 15:8 · `XTAL_HIGH` — Crystal frequency, high 8 bits**

Not measured; assumed as on the BK4819. A write/read-back test on a UV-K1 wrote [REG_3C](reg-3C.md) = 0x5088 ([REG_3C&lt;15:8&gt;](reg-3C.md#field-bk4829-3C-1-0) 0x4F -> 0x50) and restored 0x4F88 exactly, 3/3 in one key-up; RSSI read 302 unchanged. Under the documented 24-bit crystal word the nominal step is 327.68 kHz (about 12,600 ppm), so the null is notable; no PLL setup/restart or power cycle was applied, so the clock function is not established.

<a id="field-bk4829-3C-1-2"></a>
**Bits 5:0 · `RESERVED5_0` — Reserved**

The read-back matrix does not list this register.

---

[Previous: REG_3B](reg-3B.md) · [Next: REG_3D](reg-3D.md)
