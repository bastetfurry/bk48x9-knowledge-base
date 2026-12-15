# REG_6C — Undocumented status (read-only)

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-6C.md) · [Differences](../differences.md)

**Reset:** `0x481F`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`UNDOCUMENTED15_0`](#field-bk4829-6C-1-0) | `mixed` / `ignored` | `0b0100100000011111`<br>`0x481F` | Read-only, function unknown: reads 0x481F whatever is written; constant in RX. |

<a id="field-bk4829-6C-1-0"></a>
**Bits 15:0 · `UNDOCUMENTED15_0` — Undocumented status**

Ignores writes: reads 0x481F after any write (read-back matrix). Constant in RX with no signal and with carriers. No function known.

---

[Previous: REG_6B](reg-6B.md) · [Next: REG_6D](reg-6D.md)
