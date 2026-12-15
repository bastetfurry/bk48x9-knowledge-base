# REG_2D — Undocumented (BK4829: RX attenuator)

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-2D.md) · [Differences](../differences.md)

**Reset:** `0x1038`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`UNDOCUMENTED15_13`](#field-bk4819-2D-0-0) | `rw` / `rw` | `0b000`<br>`0x0` | No function described; reset 0x1038. |
| `12:10`<br>`0x1C00` | [`RX_ATTEN`](#field-bk4819-2D-0-1) | `rw` / `rw` | `0b100`<br>`0x4` | No observed effect on the BK4819 RX audio (all eight values). |
| `9:0`<br>`0x03FF` | [`UNDOCUMENTED9_0`](#field-bk4819-2D-0-2) | `rw` / `rw` | `0b0000111000`<br>`0x038` | No function described; reset 0x1038. |

<a id="field-bk4819-2D-0-0"></a>
**Bits 15:13 · `UNDOCUMENTED15_13` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-2D-0-1"></a>
**Bits 12:10 · `RX_ATTEN` — RX attenuator**

No observed effect: all eight values (from the radio's 010) leave the received tone within 0.5 dB at 300, 1000 and 3000 Hz and the noise within 0.6 dB. The BK4829's 5.5 dB-per-step RX attenuator does not appear on this chip. Measured on the UV-K5 V1 in RX under register hold: a UV-K1 sends Tone1 at 300, 1000 and 3000 Hz (strong signal, RSSI about 290-297), the radio's AF output recorded; each value between two references, at least 3 rounds in different orders. The same path resolves [REG_54](reg-54.md)/55 response changes of a few tenths of a dB.

<a id="field-bk4819-2D-0-2"></a>
**Bits 9:0 · `UNDOCUMENTED9_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_2C](reg-2C.md) · [Next: REG_2E](reg-2E.md)
