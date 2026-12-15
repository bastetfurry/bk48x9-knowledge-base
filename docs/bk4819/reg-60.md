# REG_60 — Undocumented status (BK4829 mirrors REG_0C bits; BK4819 reads 0)

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-60.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`RESERVED15_0`](#field-bk4819-60-0-0) | `zero` / `ignored` | `0b0000000000000000`<br>`0x0000` | Reads 0x0000 whatever is written; no function known. |

<a id="field-bk4819-60-0-0"></a>
**Bits 15:0 · `RESERVED15_0` — Reserved**

Reads 0x0000 after any write (read-back matrix), and stayed 0x0000 in RX with no signal and with carriers. No function known.

---

[Previous: REG_5F](reg-5F.md) · [Next: REG_61](reg-61.md)
