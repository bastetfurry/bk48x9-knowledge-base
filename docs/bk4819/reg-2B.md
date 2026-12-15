# REG_2B — AF filter disables, RX and TX

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-2B.md) · [Differences](../differences.md)

**Reset:** `0xC000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`UNDOCUMENTED15_14`](#field-bk4819-2B-0-0) | `rw` / `rw` | `0b11`<br>`0x3` | No function described; reset 0xC000. |
| `13:12`<br>`0x3000` | `RX_AF_FILTER` | `rw` / `rw` | `0b00`<br>`0x0` | No effect at 400 Hz or 2.5 kHz. |
| `11`<br>`0x0800` | [`UNDOCUMENTED11`](#field-bk4819-2B-0-2) | `rw` / `rw` | `0b0`<br>`0x0` | No function described; reset 0xC000. |
| `10`<br>`0x0400` | [`HPF300_DIS`](#field-bk4819-2B-0-3) | `rw` / `rw` | `0b0`<br>`0x0` | 1 = high-pass off; steep: about 60 dB at 200 Hz, 67 dB at 150 Hz; 400 Hz -1.5 to -2 dB. |
| `9`<br>`0x0200` | [`LPF3K_DIS`](#field-bk4819-2B-0-4) | `rw` / `rw` | `0b0`<br>`0x0` | 1 = low-pass off; measured effect small (-0.7 dB at 2.5 kHz on one board). |
| `8`<br>`0x0100` | `DEEMPH_DIS` | `rw` / `rw` | `0b0`<br>`0x0` | 1 = de-emphasis off: about -7.7 dB at 400 Hz and +7.8 dB at 2.5 kHz relative to on. |
| `7:3`<br>`0x00F8` | [`UNDOCUMENTED7_3`](#field-bk4819-2B-0-6) | `rw` / `rw` | `0b00000`<br>`0x00` | No function described; reset 0xC000. |
| `2`<br>`0x0004` | [`TX_HPF300_DIS`](#field-bk4819-2B-0-7) | `rw` / `rw` | `0b0`<br>`0x0` | 2 disables the 300 Hz high-pass; about -1.5 to -2.5 dB. |
| `1`<br>`0x0002` | [`TX_LPF1_DIS`](#field-bk4819-2B-0-8) | `rw` / `rw` | `0b0`<br>`0x0` | Board-dependent: no change on the UV-K5 V1; about +9 to +13 dB on the RT-890, whatever the rest of [REG_2B](reg-2B.md). |
| `0`<br>`0x0001` | [`TX_PREEMPH_DIS`](#field-bk4819-2B-0-9) | `rw` / `rw` | `0b0`<br>`0x0` | 0 disables pre-emphasis; about 6 dB/octave. |

<a id="field-bk4819-2B-0-0"></a>
**Bits 15:14 · `UNDOCUMENTED15_14` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-2B-0-2"></a>
**Bits 11 · `UNDOCUMENTED11` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-2B-0-3"></a>
**Bits 10 · `HPF300_DIS` — Disable RX 300 Hz high-pass**

1 = high-pass off. The filter is steep: off, 200 Hz comes up about 60 dB and 150 Hz about 67 dB; 400 Hz changes by about -1.5 to -2 dB.

<a id="field-bk4819-2B-0-4"></a>
**Bits 9 · `LPF3K_DIS` — Disable RX 3 kHz low-pass**

1 = low-pass off. Measured effect small: -0.7 dB at 2.5 kHz on one board, none at 2.5 and 3.5 kHz on another.

<a id="field-bk4819-2B-0-6"></a>
**Bits 7:3 · `UNDOCUMENTED7_3` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-2B-0-7"></a>
**Bits 2 · `TX_HPF300_DIS` — Disable TX 300 Hz high-pass**

Act on the mic and on Tone1 alike (UV-K5 V1, base [REG_2B](reg-2B.md) = 0xC000): 0 (pre-emphasis off) about 6 dB/octave, +10.5 dB at 300 Hz, 0 at 1 kHz, -9.3 dB at 3 kHz; 2 (high-pass off) about -1.5 to -2.5 dB broadband.

<a id="field-bk4819-2B-0-8"></a>
**Bits 1 · `TX_LPF1_DIS` — Disable TX LPF1**

1 = TX LPF1 off. The two BK4819 radios differ, and the difference is not caused by the rest of [REG_2B](reg-2B.md): on the RT-890 setting it raises Tone1 by +12.6 to +12.9 dB at 400 Hz, +9.2 to +9.7 dB at 1 kHz and +8.6 to +8.9 dB at 2.5 kHz both from 2B = 0x0100 (its own TX value) and from 2B = 0xC000; on the UV-K5 V1 it changes Tone1 by less than 0.5 dB at the same frequencies, again from both 0xC000 (its own value) and 0x0100. Both measured at comparable low deviation (UV-K5 V1 50/136/297 Hz, RT-890 107/192/207 Hz at 400/1000/2500 Hz), well under the TX limiter, SDR, each setting between two references, 3 rounds in different orders on each radio. Earlier runs found the same per radio (the UV-K5 V1 also with the mic path). The cause (chip revision or other board settings) is not known; do not rely on this bit for a level change.

<a id="field-bk4819-2B-0-9"></a>
**Bits 0 · `TX_PREEMPH_DIS` — Disable TX pre-emphasis**

Act on the mic and on Tone1 alike (UV-K5 V1, base [REG_2B](reg-2B.md) = 0xC000): 0 (pre-emphasis off) about 6 dB/octave, +10.5 dB at 300 Hz, 0 at 1 kHz, -9.3 dB at 3 kHz.

---

[Previous: REG_2A](reg-2A.md) · [Next: REG_2C](reg-2C.md)
