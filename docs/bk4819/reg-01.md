# REG_01 — Chip identification (undocumented; BK4819 0x0006, BK4829 0x238B)

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-01.md) · [Differences](../differences.md)

**Reset:** `0x0006`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`CHIP_ID_01`](#field-bk4819-01-0-0) | `ro` / `ignored` | `0b0000000000000110`<br>`0x0006` | Read-only: [REG_01](reg-01.md) = 0x0006, whatever is written. |

<a id="field-bk4819-01-0-0"></a>
**Bits 15:0 · `CHIP_ID_01` — Chip identification constant**

Read-only: [REG_01](reg-01.md) = 0x0006, [REG_05](reg-05.md) = 0x7812, whatever is written.

---

[Previous: REG_00](reg-00.md) · [Next: REG_02](reg-02.md)
