# REG_49 — RF AGC thresholds

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-49.md) · [Differences](../differences.md)

**Reset:** `0x2830`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`LO_SELECT`](#field-bk4819-49-0-0) | `rw` / `rw` | `0b00`<br>`0x0` | LO select; no effect at the tested RX level. |
| `13:7`<br>`0x3F80` | [`AGC_UPPER`](#field-bk4819-49-0-1) | `rw` / `rw` | `0b1010000`<br>`0x50` | RF AGC upper threshold; removes gain above it, about 1 dB per count. |
| `6:0`<br>`0x007F` | [`AGC_LOWER`](#field-bk4819-49-0-2) | `rw` / `rw` | `0b0110000`<br>`0x30` | RF AGC lower threshold; adds gain below it, about 1 dB per count. |

<a id="field-bk4819-49-0-0"></a>
**Bits 15:14 · `LO_SELECT` — LO select**

[REG_49&lt;15:14&gt;](reg-49.md#field-bk4819-49-0-0) (LO select) no effect at the tested RX level.

<a id="field-bk4819-49-0-1"></a>
**Bits 13:7 · `AGC_UPPER` — RF AGC upper threshold**

[REG_49&lt;13:7&gt;](reg-49.md#field-bk4819-49-0-1) = upper threshold (the AGC removes gain above it), [REG_49&lt;6:0&gt;](reg-49.md#field-bk4819-49-0-2) = lower threshold (adds gain below it), about 1 dB per count. Behaviour is path-dependent: the index reached depends on the level history.

<a id="field-bk4819-49-0-2"></a>
**Bits 6:0 · `AGC_LOWER` — RF AGC lower threshold**

[REG_49&lt;13:7&gt;](reg-49.md#field-bk4819-49-0-1) = upper threshold (the AGC removes gain above it), [REG_49&lt;6:0&gt;](reg-49.md#field-bk4819-49-0-2) = lower threshold (adds gain below it), about 1 dB per count

---

[Previous: REG_48](reg-48.md) · [Next: REG_4A](reg-4A.md)
