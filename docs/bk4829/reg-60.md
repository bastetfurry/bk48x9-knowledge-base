# REG_60 — Undocumented status (BK4829 mirrors REG_0C bits; BK4819 reads 0)

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-60.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

MIRROR_0C13_12, MIRROR_0C10: [REG_60](reg-60.md) is live: bit 0 mirrors [REG_0C&lt;10&gt;](reg-0C.md#field-bk4829-0C-1-4) (0 with no signal, mostly 1 with a carrier) and [REG_60&lt;9:8&gt;](reg-60.md#field-bk4829-60-1-1) mirror [REG_0C&lt;13:12&gt;](reg-0C.md#field-bk4829-0C-1-2).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:10`<br>`0xFC00` | [`CONSTANT15_10`](#field-bk4829-60-1-0) | `zero` / `ignored` | `0b000000`<br>`0x00` | No function described; reset 0x0000. |
| `9:8`<br>`0x0300` | [`MIRROR_0C13_12`](#field-bk4829-60-1-1) | `status` / `ignored` | `0b00`<br>`0x0` | Mirrors [REG_0C&lt;13:12&gt;](reg-0C.md#field-bk4829-0C-1-2). |
| `7:1`<br>`0x00FE` | [`CONSTANT7_1`](#field-bk4829-60-1-2) | `zero` / `ignored` | `0b0000000`<br>`0x00` | No function described; reset 0x0000. |
| `0`<br>`0x0001` | [`MIRROR_0C10`](#field-bk4829-60-1-3) | `status` / `ignored` | `0b0`<br>`0x0` | Mirrors [REG_0C&lt;10&gt;](reg-0C.md#field-bk4829-0C-1-4); 0 with no signal, mostly 1 with a carrier. |

<a id="field-bk4829-60-1-0"></a>
**Bits 15:10 · `CONSTANT15_10` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-60-1-1"></a>
**Bits 9:8 · `MIRROR_0C13_12` — Mirror of [REG_0C&lt;13:12&gt;](reg-0C.md#field-bk4829-0C-1-2)**

Mirrors [REG_0C&lt;13:12&gt;](reg-0C.md#field-bk4829-0C-1-2). Conditions: see the layout notes.

<a id="field-bk4829-60-1-2"></a>
**Bits 7:1 · `CONSTANT7_1` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-60-1-3"></a>
**Bits 0 · `MIRROR_0C10` — Mirror of [REG_0C&lt;10&gt;](reg-0C.md#field-bk4829-0C-1-4)**

Mirrors [REG_0C&lt;10&gt;](reg-0C.md#field-bk4829-0C-1-4); 0 with no signal, mostly 1 with a carrier. Conditions: see the layout notes.

---

[Previous: REG_5F](reg-5F.md) · [Next: REG_61](reg-61.md)
