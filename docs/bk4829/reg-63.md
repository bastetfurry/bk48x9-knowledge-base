# REG_63 — Glitch counter

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-63.md) · [Differences](../differences.md)

**Reset:** `0x00FF`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`CONSTANT15_8`](#field-bk4829-63-1-0) | `zero` / `ignored` | `0b00000000`<br>`0x00` | No function described; reset 0x00FF. |
| `7:0`<br>`0x00FF` | [`GLITCH_COUNT`](#field-bk4829-63-1-1) | `status` / `ignored` | `0b11111111`<br>`0xFF` | Glitch count; 0x3D-0x78 with no signal, 0 with any carrier. |

<a id="field-bk4829-63-1-0"></a>
**Bits 15:8 · `CONSTANT15_8` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-63-1-1"></a>
**Bits 7:0 · `GLITCH_COUNT` — Glitch counter**

[REG_63](reg-63.md) reads 0x3D-0x78 with no signal and 0 with any carrier.

---

[Previous: REG_62](reg-62.md) · [Next: REG_64](reg-64.md)
