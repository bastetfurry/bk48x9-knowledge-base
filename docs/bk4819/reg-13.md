# REG_13 — RX AGC gain table, index 3 (highest gain)

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-13.md) · [Differences](../differences.md)

**Reset:** `0x03DE`

**Notes**

Gain word for AGC index 3: [REG_13&lt;9:0&gt;](reg-13.md) sets the LNA short, LNA, mixer and PGA gains used while the AGC is at this index. The AGC steps through the table by index, 3 (highest gain) to -1 (lowest): [REG_10](reg-10.md) to [REG_13](reg-13.md) hold indices 0 to 3, [REG_14](reg-14.md) index -1. Gain laws per the Beken register list. Measured on the UV-K5 V1 with the AGC fixed at index 3 and a weak signal. [REG_0F](reg-0F.md) reads the word of the current index.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:10`<br>`0xFC00` | [`UNDOCUMENTED15_10`](#field-bk4819-13-0-0) | `rw` / `rw` | `0b000000`<br>`0x00` | No function described; reset 0x03DE. |
| `9:8`<br>`0x0300` | [`LNA_SHORT_GAIN`](#field-bk4819-13-0-1) | `rw` / `rw` | `0b11`<br>`0x3` | 11 = 0 dB down to 00 = -19 dB (Beken doc). |
| `7:5`<br>`0x00E0` | [`LNA_GAIN`](#field-bk4819-13-0-2) | `rw` / `rw` | `0b110`<br>`0x6` | 111 = 0 dB down to 000 = -24 dB (Beken doc). |
| `4:3`<br>`0x0018` | [`MIXER_GAIN`](#field-bk4819-13-0-3) | `rw` / `rw` | `0b11`<br>`0x3` | 11 = 0 dB down to 00 = -8 dB (Beken doc). |
| `2:0`<br>`0x0007` | [`PGA_GAIN`](#field-bk4819-13-0-4) | `rw` / `rw` | `0b110`<br>`0x6` | 111 = 0 dB down to 000 = -33 dB (Beken doc). |

<a id="field-bk4819-13-0-0"></a>
**Bits 15:10 · `UNDOCUMENTED15_10` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-13-0-1"></a>
**Bits 9:8 · `LNA_SHORT_GAIN` — LNA short gain**

11 = 0 dB down to 00 = -19 dB (Beken doc). At a weak signal, 00 to 10 cost 8-10 dB of SNR.

<a id="field-bk4819-13-0-2"></a>
**Bits 7:5 · `LNA_GAIN` — LNA gain**

111 = 0 dB down to 000 = -24 dB (Beken doc). At a weak signal, 000 costs 8-10 dB of SNR.

<a id="field-bk4819-13-0-3"></a>
**Bits 4:3 · `MIXER_GAIN` — Mixer gain**

11 = 0 dB down to 00 = -8 dB (Beken doc). At a weak signal it moves only the RSSI reading.

<a id="field-bk4819-13-0-4"></a>
**Bits 2:0 · `PGA_GAIN` — PGA gain**

111 = 0 dB down to 000 = -33 dB (Beken doc). At a weak signal it moves only the RSSI reading, about 5 dB per step.

---

[Previous: REG_12](reg-12.md) · [Next: REG_14](reg-14.md)
