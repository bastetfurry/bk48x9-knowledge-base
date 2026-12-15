# REG_20 — Undocumented (BK4829: AGC status)

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-20.md) · [Differences](../differences.md)

**Reset:** `0x6000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`AGC_INDEX_STATUS`](#field-bk4829-20-1-0) | `status` / `ignored` | `0b011`<br>`0x3` | AGC index status; equal to [REG_0F&lt;15:13&gt;](reg-0F.md#field-bk4829-0F-1-0). |
| `12:10`<br>`0x1C00` | [`CONSTANT12_10`](#field-bk4829-20-1-1) | `zero` / `ignored` | `0b000`<br>`0x0` | No function described; reset 0x6000. |
| `9:8`<br>`0x0300` | [`AGC_LEVEL_STATUS`](#field-bk4829-20-1-2) | `status` / `ignored` | `0b00`<br>`0x0` | Undocumented AGC level status; meaning unknown. |
| `7:0`<br>`0x00FF` | [`CONSTANT7_0`](#field-bk4829-20-1-3) | `zero` / `ignored` | `0b00000000`<br>`0x00` | No function described; reset 0x6000. |

<a id="field-bk4829-20-1-0"></a>
**Bits 15:13 · `AGC_INDEX_STATUS` — AGC index status**

Status, writes are not kept: [REG_20&lt;15:13&gt;](reg-20.md#field-bk4829-20-1-0) = the AGC index, equal to [REG_0F&lt;15:13&gt;](reg-0F.md#field-bk4829-0F-1-0) (also for a fixed index 0-7).

<a id="field-bk4829-20-1-1"></a>
**Bits 12:10 · `CONSTANT12_10` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-20-1-2"></a>
**Bits 9:8 · `AGC_LEVEL_STATUS` — AGC level status**

Status, writes are not kept: [REG_20&lt;9:8&gt;](reg-20.md#field-bk4829-20-1-2) read 0 with a carrier at every index; with no signal they depend on the index: 0 at index 3, 3 at indices 0 and 4-7, any of 0-3 at 1 and 2. Meaning unknown.

<a id="field-bk4829-20-1-3"></a>
**Bits 7:0 · `CONSTANT7_0` — Constant**

The bits always read 0 in the read-back matrix.

---

[Previous: REG_1F](reg-1F.md) · [Next: REG_21](reg-21.md)
