# REG_48 — RX AF gains

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-48.md) · [Differences](../differences.md)

**Reset:** `0x338F`

**Notes**

Stored; read-back equals the written value. BK4829 gain1 law differs.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`UNDOCUMENTED15_13`](#field-bk4829-48-1-0) | `rw` / `rw` | `0b001`<br>`0x1` | No function described; reset 0b001 (bit 13 set). |
| `12`<br>`0x1000` | [`NO_EFFECT12`](#field-bk4829-48-1-1) | `rw` / `rw` | `0b1`<br>`0x1` | No effect on RX audio at two source levels. |
| `11:10`<br>`0x0C00` | [`RX_GAIN1`](#field-bk4829-48-1-2) | `rw` / `rw` | `0b00`<br>`0x0` | 11:10: 01 = about -28 dB, 10 and 11 below -40 dB. |
| `9:4`<br>`0x03F0` | [`RX_GAIN2`](#field-bk4829-48-1-3) | `rw` / `rw` | `0b111000`<br>`0x38` | [REG_48&lt;9:4&gt;](reg-48.md#field-bk4829-48-1-3) gain2 0.41-0.45 dB per code; no effect in AF mode 3. |
| `3:0`<br>`0x000F` | `DAC_GAIN` | `rw` / `rw` | `0b1111`<br>`0xF` | [REG_48&lt;3:0&gt;](reg-48.md) DAC gain: bit 3 cleared about -6.5 dB, bit 0 about +1 dB, F -> 0 -30 dB. |

<a id="field-bk4829-48-1-0"></a>
**Bits 15:13 · `UNDOCUMENTED15_13` — Undocumented**

No function described; reset 0b001 (bit 13 set). The read-back matrix lists the bits as read/write; writes are stored.

<a id="field-bk4829-48-1-1"></a>
**Bits 12 · `NO_EFFECT12` — No effect found (RX audio)**

No effect on RX audio: 0.0 ± 0.3 dB at two source levels (UV-K1, 3 rounds).

<a id="field-bk4829-48-1-2"></a>
**Bits 11:10 · `RX_GAIN1` — RX gain 1**

[REG_48&lt;11:10&gt;](reg-48.md#field-bk4829-48-1-2) differs from the BK4819: 01 = about -28 dB, 10 and 11 below -40 dB. It sits in the gain2 branch, after the [REG_6F](reg-6F.md) level tap

<a id="field-bk4829-48-1-3"></a>
**Bits 9:4 · `RX_GAIN2` — RX gain 2**

[REG_48&lt;9:4&gt;](reg-48.md#field-bk4829-48-1-3) gain2 0.41-0.45 dB per code; it has no effect in AF mode 3, which bypasses it

---

[Previous: REG_47](reg-47.md) · [Next: REG_49](reg-49.md)
