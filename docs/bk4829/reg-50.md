# REG_50 — AF TX mute

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-50.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`AF_TX_MUTE`](#field-bk4829-50-1-0) | `zero` / `ignored` | `0b0`<br>`0x0` | Reads 0 whatever is written; effect not measured. |
| `14:0`<br>`0x7FFF` | [`RESERVED14_0`](#field-bk4829-50-1-1) | `zero` / `ignored` | `0b000000000000000`<br>`0x0000` | Reads 0; no function known; no effect on the tone path. |

<a id="field-bk4829-50-1-0"></a>
**Bits 15 · `AF_TX_MUTE` — AF TX mute**

Reads 0 whatever is written (write-only or not implemented); effect not measured.

<a id="field-bk4829-50-1-1"></a>
**Bits 14:0 · `RESERVED14_0` — Reserved**

Reads 0 whatever is written; writing it has no effect on the tone path.

---

[Previous: REG_4F](reg-4F.md) · [Next: REG_51](reg-51.md)
