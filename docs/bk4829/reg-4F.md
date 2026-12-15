# REG_4F — Squelch: noise thresholds

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-4F.md) · [Differences](../differences.md)

**Reset:** `0x2F2E`

**Notes**

NOISE_CLOSE, NOISE_OPEN: [REG_4F&lt;6:0&gt;](reg-4F.md#field-bk4829-4F-1-3) = noise threshold to open (opens when 65 < it), [REG_4F&lt;14:8&gt;](reg-4F.md#field-bk4829-4F-1-1) = to close (closes when 65 > it), as on the BK4819; measured in the dark and with a strong carrier.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`UNDOCUMENTED15`](#field-bk4829-4F-1-0) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0. |
| `14:8`<br>`0x7F00` | [`NOISE_CLOSE`](#field-bk4829-4F-1-1) | `rw` / `rw` | `0b0101111`<br>`0x2F` | [REG_4F&lt;14:8&gt;](reg-4F.md#field-bk4829-4F-1-1) = to close (closes when 65 > it). |
| `7`<br>`0x0080` | [`UNDOCUMENTED7`](#field-bk4829-4F-1-2) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0. |
| `6:0`<br>`0x007F` | [`NOISE_OPEN`](#field-bk4829-4F-1-3) | `rw` / `rw` | `0b0101110`<br>`0x2E` | [REG_4F&lt;6:0&gt;](reg-4F.md#field-bk4829-4F-1-3) = noise threshold to open (opens when 65 < it). |

<a id="field-bk4829-4F-1-0"></a>
**Bits 15 · `UNDOCUMENTED15` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4829-4F-1-1"></a>
**Bits 14:8 · `NOISE_CLOSE` — Noise threshold to close**

[REG_4F&lt;14:8&gt;](reg-4F.md#field-bk4829-4F-1-1) = to close (closes when 65 > it). Conditions: see the layout notes.

<a id="field-bk4829-4F-1-2"></a>
**Bits 7 · `UNDOCUMENTED7` — Undocumented**

No function described; reset 0. The read-back matrix lists the bits as read/write.

<a id="field-bk4829-4F-1-3"></a>
**Bits 6:0 · `NOISE_OPEN` — Noise threshold to open**

[REG_4F&lt;6:0&gt;](reg-4F.md#field-bk4829-4F-1-3) = noise threshold to open (opens when 65 < it). Conditions: see the layout notes.

---

[Previous: REG_4E](reg-4E.md) · [Next: REG_50](reg-50.md)
