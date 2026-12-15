# REG_06 — Undocumented (reads 0)

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-06.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`UNDOCUMENTED15_0`](#field-bk4819-06-0-0) | `zero` / `ignored` | `0b0000000000000000`<br>`0x0000` | Reads 0 whatever is written; stock firmware writes it. Any effect of a write is untested. |

<a id="field-bk4819-06-0-0"></a>
**Bits 15:0 · `UNDOCUMENTED15_0` — Undocumented**

Reads 0x0000 after writes of 0x0000, 0xFFFF, 0xAAAA and 0x5555 (UV-K5 V1): writes are not stored. Stock firmware writes it (spectrum / AGC tweak), so it may be write-only; any effect of a write is untested.

---

[Previous: REG_05](reg-05.md) · [Next: REG_07](reg-07.md)
