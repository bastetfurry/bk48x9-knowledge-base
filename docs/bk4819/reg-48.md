# REG_48 — RX AF gains

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-48.md) · [Differences](../differences.md)

**Reset:** `0x33CF`

**Notes**

Stored; read-back equals the written value. BK4829 gain1 law differs.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`UNDOCUMENTED15_13`](#field-bk4819-48-0-0) | `rw` / `rw` | `0b001`<br>`0x1` | No function described; reset 0b001 (bit 13 set). |
| `12`<br>`0x1000` | [`NO_EFFECT12`](#field-bk4819-48-0-1) | `rw` / `rw` | `0b1`<br>`0x1` | No effect on RX audio (tones from 200 Hz to 3.5 kHz). |
| `11:10`<br>`0x0C00` | [`RX_GAIN1`](#field-bk4819-48-0-2) | `rw` / `rw` | `0b00`<br>`0x0` | [REG_48&lt;11:10&gt;](reg-48.md#field-bk4819-48-0-2) gain1: 0 / -6 / -12 / -18 dB. |
| `9:4`<br>`0x03F0` | [`RX_GAIN2`](#field-bk4819-48-0-3) | `rw` / `rw` | `0b111100`<br>`0x3C` | [REG_48&lt;9:4&gt;](reg-48.md#field-bk4819-48-0-3) gain2: 0.50 dB per code (doc range -26 to +5.5 dB). |
| `3:0`<br>`0x000F` | [`DAC_GAIN`](#field-bk4819-48-0-4) | `rw` / `rw` | `0b1111`<br>`0xF` | [REG_48&lt;3:0&gt;](reg-48.md#field-bk4819-48-0-4) AF DAC gain: 15 = 0, 12 -3.4, 8 -6.7, 4 -11.8, 0 -31.7 dB (mute); flat 1-2.5 kHz. |

<a id="field-bk4819-48-0-0"></a>
**Bits 15:13 · `UNDOCUMENTED15_13` — Undocumented**

No function described; reset 0b001 (bit 13 set). The read-back matrix lists the bits as read/write; writes are stored.

<a id="field-bk4819-48-0-1"></a>
**Bits 12 · `NO_EFFECT12` — No effect found (RX audio)**

No effect on RX audio: tone pairs from 200 Hz to 3.5 kHz at a strong signal, UV-K5 V1 with the register held, 2 runs.

<a id="field-bk4819-48-0-2"></a>
**Bits 11:10 · `RX_GAIN1` — RX gain 1**

[REG_48&lt;11:10&gt;](reg-48.md#field-bk4819-48-0-2) gain1: 0 / -6 / -12 / -18 dB

<a id="field-bk4819-48-0-3"></a>
**Bits 9:4 · `RX_GAIN2` — RX gain 2**

[REG_48&lt;9:4&gt;](reg-48.md#field-bk4819-48-0-3) gain2: 0.50 dB per code (doc range -26 to +5.5 dB)

<a id="field-bk4819-48-0-4"></a>
**Bits 3:0 · `DAC_GAIN` — AF DAC gain**

[REG_48&lt;3:0&gt;](reg-48.md#field-bk4819-48-0-4) AF DAC gain: 15 = 0, 12 -3.4, 8 -6.7, 4 -11.8, 0 -31.7 dB (mute). Flat 1-2.5 kHz.

---

[Previous: REG_47](reg-47.md) · [Next: REG_49](reg-49.md)
