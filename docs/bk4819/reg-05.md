# REG_05 — Chip identification (undocumented; BK4819 0x7812, BK4829 0x7819)

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-05.md) · [Differences](../differences.md)

**Reset:** `0x7812`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`CHIP_ID_05`](#field-bk4819-05-0-0) | `ro` / `ignored` | `0b0111100000010010`<br>`0x7812` | Read-only: [REG_05](reg-05.md) = 0x7812, whatever is written. |

<a id="field-bk4819-05-0-0"></a>
**Bits 15:0 · `CHIP_ID_05` — Chip identification constant**

Read-only: [REG_01](reg-01.md) = 0x0006, [REG_05](reg-05.md) = 0x7812, whatever is written.

---

[Previous: REG_04](reg-04.md) · [Next: REG_06](reg-06.md)
