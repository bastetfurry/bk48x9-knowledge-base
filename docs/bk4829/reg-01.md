# REG_01 — Chip identification (undocumented; BK4819 0x0006, BK4829 0x238B)

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-01.md) · [Differences](../differences.md)

**Reset:** `0x238B`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`CHIP_ID_01`](#field-bk4829-01-1-0) | `ro` / `ignored` | `0b0010001110001011`<br>`0x238B` | Read-only: [REG_01](reg-01.md) = 0x238B, whatever is written. |

<a id="field-bk4829-01-1-0"></a>
**Bits 15:0 · `CHIP_ID_01` — Chip identification constant**

Read-only: [REG_01](reg-01.md) = 0x238B, [REG_05](reg-05.md) = 0x7819, whatever is written.

---

[Previous: REG_00](reg-00.md) · [Next: REG_02](reg-02.md)
