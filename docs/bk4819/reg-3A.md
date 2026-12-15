# REG_3A — Undocumented (no effect found; reset 0x049A)

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-3A.md) · [Differences](../differences.md)

**Reset:** `0x049A`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`NO_EFFECT15_0`](#field-bk4819-3A-0-0) | `rw` / `rw` | `0b0000010010011010`<br>`0x049A` | Undocumented; no effect of any single bit or of 0x0000/0xFFFF/0xAAAA/0x5555 on RX audio, raw taps or FSK. |

<a id="field-bk4819-3A-0-0"></a>
**Bits 15:0 · `NO_EFFECT15_0` — No effect found (RX)**

Reset value 0x049A; no firmware writes it. No effect of any single bit or of 0x0000/0xFFFF/0xAAAA/0x5555 on RX audio, the raw demodulator taps or FSK reception.

---

[Previous: REG_39](reg-39.md) · [Next: REG_3B](reg-3B.md)
