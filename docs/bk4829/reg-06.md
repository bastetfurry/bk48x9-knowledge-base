# REG_06 — Undocumented (reads 0)

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-06.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`UNDOCUMENTED15_0`](#field-bk4829-06-1-0) | `zero` / `ignored` | `0b0000000000000000`<br>`0x0000` | Reads 0 whatever is written (does not hold writes). Any effect of a write is untested. |

<a id="field-bk4829-06-1-0"></a>
**Bits 15:0 · `UNDOCUMENTED15_0` — Undocumented**

Reads 0x0000 after writes of 0x0000, 0xFFFF, 0xAAAA and 0x5555 (UV-K1): writes are not stored. It may be write-only or absent; any effect of a write is untested.

---

[Previous: REG_05](reg-05.md) · [Next: REG_07](reg-07.md)
