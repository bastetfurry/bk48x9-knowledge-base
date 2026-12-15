# REG_65 — Ex-noise

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-65.md) · [Differences](../differences.md)

**Reset:** `0xFF7F`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`CONSTANT15_8`](#field-bk4829-65-1-0) | `zero` / `ignored` | `0b11111111`<br>`0xFF` | No function described; reset 0xFF7F. |
| `7:0`<br>`0x00FF` | [`EX_NOISE`](#field-bk4829-65-1-1) | `status` / `ignored` | `0b01111111`<br>`0x7F` | Ex-noise; 66 with no signal, 27 at RSSI 193, 9 above. |

<a id="field-bk4829-65-1-0"></a>
**Bits 15:8 · `CONSTANT15_8` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-65-1-1"></a>
**Bits 7:0 · `EX_NOISE` — Ex-noise**

[REG_65](reg-65.md) is a noise reading: 66 with no signal, 27 at RSSI 193, 9 above.

---

[Previous: REG_64](reg-64.md) · [Next: REG_66](reg-66.md)
