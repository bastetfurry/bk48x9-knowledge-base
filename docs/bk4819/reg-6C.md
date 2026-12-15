# REG_6C — Undocumented status (read-only)

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-6C.md) · [Differences](../differences.md)

**Reset:** `0x00AC`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`UNDOCUMENTED15_0`](#field-bk4819-6C-0-0) | `mixed` / `ignored` | `0b0000000010101100`<br>`0x00AC` | Read-only status, function unknown: 0x0024 through the RX runs, 0x00AC or 0x0024 after power-up. |

<a id="field-bk4819-6C-0-0"></a>
**Bits 15:0 · `UNDOCUMENTED15_0` — Undocumented status**

Ignores writes. It read 0x0024 through the RX runs (no signal and carriers), but 0x00AC and 0x0024 in two power-up dumps, so it is live, not a constant. No function known.

---

[Previous: REG_6B](reg-6B.md) · [Next: REG_6D](reg-6D.md)
