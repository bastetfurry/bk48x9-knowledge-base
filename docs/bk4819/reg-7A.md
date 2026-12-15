# REG_7A — VOX timing

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-7A.md) · [Differences](../differences.md)

**Reset:** `0x889A`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:12`<br>`0xF000` | [`VOX_RELEASE`](#field-bk4819-7A-0-0) | `rw` / `rw` | `0b1000`<br>`0x8` | VOX release delay, about 0.10-0.13 s per step. |
| `11:0`<br>`0x0FFF` | [`UNDOCUMENTED11_0`](#field-bk4819-7A-0-1) | `rw` / `rw` | `0b100010011010`<br>`0x89A` | No function described; reset 0x889A. |

<a id="field-bk4819-7A-0-0"></a>
**Bits 15:12 · `VOX_RELEASE` — VOX release delay**

[REG_7A&lt;15:12&gt;](reg-7A.md#field-bk4819-7A-0-0) = VOX release delay, about 0.10-0.13 s per step (Beken doc: x128 ms).

<a id="field-bk4819-7A-0-1"></a>
**Bits 11:0 · `UNDOCUMENTED11_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_79](reg-79.md) · [Next: REG_7B](reg-7B.md)
