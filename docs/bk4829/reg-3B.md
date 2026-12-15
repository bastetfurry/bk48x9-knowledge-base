# REG_3B — Crystal frequency, low 16 bits

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-3B.md) · [Differences](../differences.md)

**Reset:** `0x5880`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`XTAL_LOW`](#field-bk4829-3B-1-0) | `rw` / `rw` | `0b0101100010000000`<br>`0x5880` | Not measured; assumed as on the BK4819. |

<a id="field-bk4829-3B-1-0"></a>
**Bits 15:0 · `XTAL_LOW` — Crystal frequency, low 16 bits**

Not measured; assumed as on the BK4819. A write/read-back test on a UV-K1 wrote [REG_3B](reg-3B.md) = 0x5880 (+1 count) and restored 0x587F exactly, 3/3 in one key-up; RSSI read 302 unchanged. The +1 count is 5 Hz only if the documented LSB holds and is below the RSSI resolution; no PLL setup/restart was applied and the crystal trim is not established.

---

[Previous: REG_3A](reg-3A.md) · [Next: REG_3C](reg-3C.md)
