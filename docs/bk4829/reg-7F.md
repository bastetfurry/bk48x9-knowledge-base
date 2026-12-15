# REG_7F — Reserved (reads 0)

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-7F.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`RESERVED15_0`](#field-bk4829-7F-1-0) | `zero` / `ignored` | `0b0000000000000000`<br>`0x0000` | Reads 0x0000 whatever is written; no function known. |

<a id="field-bk4829-7F-1-0"></a>
**Bits 15:0 · `RESERVED15_0` — Reserved**

Reads 0x0000 after any write (read-back matrix), and stayed 0x0000 in RX with no signal and with carriers. No function known.

---

[Previous: REG_7E](reg-7E.md)
