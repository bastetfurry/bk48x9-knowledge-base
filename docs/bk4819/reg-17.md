# REG_17 — Undocumented (BK4829 TX path bit 0; BK4819 reads 0)

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-17.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:1`<br>`0xFFFE` | [`RESERVED15_1`](#field-bk4819-17-0-0) | `zero` / `ignored` | `0b000000000000000`<br>`0x0000` | No function described; reset 0x0000. |
| `0`<br>`0x0001` | [`RESERVED0`](#field-bk4819-17-0-1) | `zero` / `ignored` | `0b0`<br>`0x0` | Not implemented; reads 0 and has no TX effect. |

<a id="field-bk4819-17-0-0"></a>
**Bits 15:1 · `RESERVED15_1` — Reserved**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-17-0-1"></a>
**Bits 0 · `RESERVED0` — Reserved**

[REG_17](reg-17.md) reads 0 (not implemented); [REG_17&lt;0&gt;](reg-17.md#field-bk4819-17-0-1): no TX effect. [REG_1B&lt;11&gt;](reg-1B.md#field-bk4819-1B-0-4) = 1 leaves no carrier within 100 kHz in TX (UV-K5 V1, from 0x4391).

---

[Previous: REG_16](reg-16.md) · [Next: REG_18](reg-18.md)
