# REG_19 — Mic AGC

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-19.md) · [Differences](../differences.md)

**Reset:** `0x9041`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`MIC_AGC_DIS`](#field-bk4829-19-1-0) | `rw` / `rw` | `0b1`<br>`0x1` | 1 disables mic AGC; no AGC action seen on BK4819. |
| `14:0`<br>`0x7FFF` | [`UNDOCUMENTED14_0`](#field-bk4829-19-1-1) | `rw` / `rw` | `0b001000001000001`<br>`0x1041` | No function described; reset 0x9041. |

<a id="field-bk4829-19-1-0"></a>
**Bits 15 · `MIC_AGC_DIS` — Mic AGC disable**

No effect seen at the levels tested.

<a id="field-bk4829-19-1-1"></a>
**Bits 14:0 · `UNDOCUMENTED14_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_18](reg-18.md) · [Next: REG_1A](reg-1A.md)
