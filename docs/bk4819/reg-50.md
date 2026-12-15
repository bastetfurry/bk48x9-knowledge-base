# REG_50 — AF TX mute

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-50.md) · [Differences](../differences.md)

**Reset:** `0x3B20`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`AF_TX_MUTE`](#field-bk4819-50-0-0) | `rw` / `rw` | `0b0`<br>`0x0` | 1 mutes the mic path; tones still go out. |
| `14:0`<br>`0x7FFF` | `UNDOCUMENTED14_0` | `rw` / `rw` | `0b011101100100000`<br>`0x3B20` | Holds writes; no function known. |

<a id="field-bk4819-50-0-0"></a>
**Bits 15 · `AF_TX_MUTE` — AF TX mute**

1 mutes the mic path; tone generators still go out (Beken doc).

---

[Previous: REG_4F](reg-4F.md) · [Next: REG_51](reg-51.md)
