# REG_67 — RSSI

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-67.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`RSSI`](#field-bk4829-67-1-0) | `status` / `ignored` | `0b0000000000000000`<br>`0x0000` | RSSI; gain-compensated. |

<a id="field-bk4829-67-1-0"></a>
**Bits 15:0 · `RSSI`**

[REG_67](reg-67.md) (RSSI) is gain-compensated: fixing a lower AGC index does not lower it.

---

[Previous: REG_66](reg-66.md) · [Next: REG_68](reg-68.md)
