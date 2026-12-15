# REG_2B — AF filter disables, RX and TX

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-2B.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`UNDOCUMENTED15_14`](#field-bk4829-2B-1-0) | `rw` / `rw` | `0b00`<br>`0x0` | No function described; reset 0x0000. |
| `13:12`<br>`0x3000` | [`RX_AF_FILTER`](#field-bk4829-2B-1-1) | `rw` / `rw` | `0b00`<br>`0x0` | Relative to 00 at 400 Hz / 1 kHz / 2.5 kHz: 01 +1.7 / -1.1 / +5.8 dB, 10 -3.2 / -7.6 / -0.7 dB, 11 about the same as 10. |
| `11`<br>`0x0800` | [`UNDOCUMENTED11`](#field-bk4829-2B-1-2) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0x0000. |
| `10`<br>`0x0400` | `HPF300_DIS` | `rw` / `rw` | `0b0`<br>`0x0` | 1 = high-pass off: +8 dB at 400 Hz, about -1 dB at 1 and 2.5 kHz. |
| `9`<br>`0x0200` | [`LPF3K_DIS`](#field-bk4829-2B-1-4) | `rw` / `rw` | `0b0`<br>`0x0` | Not measured; assumed as on the BK4819. |
| `8`<br>`0x0100` | `DEEMPH_DIS` | `rw` / `rw` | `0b0`<br>`0x0` | 1 = de-emphasis off: -6 dB at 400 Hz, +7.3 dB at 2.5 kHz. |
| `7:3`<br>`0x00F8` | [`UNDOCUMENTED7_3`](#field-bk4829-2B-1-6) | `rw` / `rw` | `0b00000`<br>`0x00` | No function described; reset 0x0000. |
| `2`<br>`0x0004` | [`TX_HPF300_DIS`](#field-bk4829-2B-1-7) | `rw` / `rw` | `0b0`<br>`0x0` | The tone generators bypass it; the mic path was not measured. |
| `1`<br>`0x0002` | [`TX_LPF1_DIS`](#field-bk4829-2B-1-8) | `rw` / `rw` | `0b0`<br>`0x0` | The tone generators bypass it; the mic path was not measured. |
| `0`<br>`0x0001` | [`TX_PREEMPH_DIS`](#field-bk4829-2B-1-9) | `rw` / `rw` | `0b0`<br>`0x0` | The tone generators bypass it; the mic path was not measured. |

<a id="field-bk4829-2B-1-0"></a>
**Bits 15:14 · `UNDOCUMENTED15_14` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-2B-1-1"></a>
**Bits 13:12 · `RX_AF_FILTER` — RX AF filter**

Relative to 00 at 400 Hz / 1 kHz / 2.5 kHz: 01 +1.7 / -1.1 / +5.8 dB (high cut off), 10 -3.2 / -7.6 / -0.7 dB, 11 about the same as 10.

<a id="field-bk4829-2B-1-2"></a>
**Bits 11 · `UNDOCUMENTED11` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-2B-1-4"></a>
**Bits 9 · `LPF3K_DIS` — Disable RX 3 kHz low-pass**

Not measured; assumed as on the BK4819. A 2.5 kHz AF-tone test on a UV-K1 gave a small relative lift of about +0.1 dB RMS with [REG_2B&lt;9&gt;](reg-2B.md#field-bk4829-2B-1-4) set (3/3, coarse uncalibrated internal AF meter; single unpaired run); no absolute level claim, so the BK4819 analogy is retained.

<a id="field-bk4829-2B-1-6"></a>
**Bits 7:3 · `UNDOCUMENTED7_3` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-2B-1-7"></a>
**Bits 2 · `TX_HPF300_DIS` — Disable TX 300 Hz high-pass**

The tone generators bypass all three (Tone1 within 0.1 dB). Mic path not measured.

<a id="field-bk4829-2B-1-8"></a>
**Bits 1 · `TX_LPF1_DIS` — Disable TX LPF1**

The tone generators bypass all three (Tone1 within 0.1 dB). Mic path not measured.

<a id="field-bk4829-2B-1-9"></a>
**Bits 0 · `TX_PREEMPH_DIS` — Disable TX pre-emphasis**

The tone generators bypass all three (Tone1 within 0.1 dB). Mic path not measured.

---

[Previous: REG_2A](reg-2A.md) · [Next: REG_2C](reg-2C.md)
