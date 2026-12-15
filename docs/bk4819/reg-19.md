# REG_19 — Mic AGC

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-19.md) · [Differences](../differences.md)

**Reset:** `0x9041`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`MIC_AGC_DIS`](#field-bk4819-19-0-0) | `rw` / `rw` | `0b1`<br>`0x1` | 1 disables mic AGC; no AGC action seen on BK4819. |
| `14:0`<br>`0x7FFF` | [`UNDOCUMENTED14_0`](#field-bk4819-19-0-1) | `rw` / `rw` | `0b001000001000001`<br>`0x1041` | No function described; reset 0x9041. |

<a id="field-bk4819-19-0-0"></a>
**Bits 15 · `MIC_AGC_DIS` — Mic AGC disable**

1 = mic AGC off (power-up 0x9041); the firmware runs it with AGC on. With a 1 kHz tone from -12 dBFS into clipping, the deviation is the same either way: no AGC action seen.

<a id="field-bk4819-19-0-1"></a>
**Bits 14:0 · `UNDOCUMENTED14_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_18](reg-18.md) · [Next: REG_1A](reg-1A.md)
