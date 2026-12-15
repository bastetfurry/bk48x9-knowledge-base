# REG_4F — Squelch: noise thresholds

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-4F.md) · [Differences](../differences.md)

**Reset:** `0x2F2E`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`UNDOCUMENTED15`](#field-bk4819-4F-0-0) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0. |
| `14:8`<br>`0x7F00` | [`NOISE_CLOSE`](#field-bk4819-4F-0-1) | `rw` / `rw` | `0b0101111`<br>`0x2F` | [REG_4F&lt;14:8&gt;](reg-4F.md#field-bk4819-4F-0-1) = noise threshold to close (closes when [REG_65](reg-65.md) > it). |
| `7`<br>`0x0080` | [`UNDOCUMENTED7`](#field-bk4819-4F-0-2) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0. |
| `6:0`<br>`0x007F` | [`NOISE_OPEN`](#field-bk4819-4F-0-3) | `rw` / `rw` | `0b0101110`<br>`0x2E` | [REG_4F&lt;6:0&gt;](reg-4F.md#field-bk4819-4F-0-3) = noise threshold to open (opens when [REG_65](reg-65.md) < it); [REG_4F](reg-4F.md) = 0x0000 holds the squelch closed. |

<a id="field-bk4819-4F-0-0"></a>
**Bits 15 · `UNDOCUMENTED15` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4819-4F-0-1"></a>
**Bits 14:8 · `NOISE_CLOSE` — Noise threshold to close**

[REG_4F&lt;6:0&gt;](reg-4F.md#field-bk4819-4F-0-3) = noise threshold to open (opens when [REG_65](reg-65.md) < it), [REG_4F&lt;14:8&gt;](reg-4F.md#field-bk4819-4F-0-1) = to close (closes when [REG_65](reg-65.md) > it), in [REG_65](reg-65.md) counts, as documented

<a id="field-bk4819-4F-0-2"></a>
**Bits 7 · `UNDOCUMENTED7` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4819-4F-0-3"></a>
**Bits 6:0 · `NOISE_OPEN` — Noise threshold to open**

[REG_4F&lt;6:0&gt;](reg-4F.md#field-bk4819-4F-0-3) = noise threshold to open (opens when [REG_65](reg-65.md) < it), [REG_4F&lt;14:8&gt;](reg-4F.md#field-bk4819-4F-0-1) = to close (closes when [REG_65](reg-65.md) > it), in [REG_65](reg-65.md) counts, as documented. [REG_4F](reg-4F.md) = 0x0000 holds the squelch closed.

---

[Previous: REG_4E](reg-4E.md) · [Next: REG_50](reg-50.md)
