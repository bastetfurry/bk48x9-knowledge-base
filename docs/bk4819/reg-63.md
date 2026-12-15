# REG_63 — Glitch counter

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-63.md) · [Differences](../differences.md)

**Reset:** `0x00FF`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`CONSTANT15_8`](#field-bk4819-63-0-0) | `zero` / `ignored` | `0b00000000`<br>`0x00` | No function described; reset 0x00FF. |
| `7:0`<br>`0x00FF` | [`GLITCH_COUNT`](#field-bk4819-63-0-1) | `status` / `ignored` | `0b11111111`<br>`0xFF` | Glitch count; about 80 with no signal, 0 with a centred carrier. |

<a id="field-bk4819-63-0-0"></a>
**Bits 15:8 · `CONSTANT15_8` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-63-0-1"></a>
**Bits 7:0 · `GLITCH_COUNT` — Glitch counter**

[REG_63](reg-63.md) glitch count; [REG_63](reg-63.md) reads about 80 with no signal and 0 with a centred carrier; it rises to 88-255 when a carrier sits 3 kHz or more off centre with the narrower filter codes, which closes the squelch.

---

[Previous: REG_62](reg-62.md) · [Next: REG_64](reg-64.md)
