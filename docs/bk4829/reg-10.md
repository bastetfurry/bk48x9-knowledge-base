# REG_10 — RX AGC gain table, index 0

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-10.md) · [Differences](../differences.md)

**Reset:** `0x0038`

**Notes**

Gain word for AGC index 0: [REG_10&lt;9:0&gt;](reg-10.md) sets the LNA short, LNA, mixer and PGA gains used while the AGC is at this index. The AGC steps through the table by index, 3 (highest gain) to -1 (lowest): [REG_10](reg-10.md) to [REG_13](reg-13.md) hold indices 0 to 3, [REG_14](reg-14.md) index -1. Gain laws per the Beken register list. [REG_0F](reg-0F.md) shows [REG_10](reg-10.md) to [REG_13](reg-13.md) as the words of indices 0-3 and [REG_14](reg-14.md) as the word of index 7 (index -1 as a 3-bit value); indices 4-6 read 0x0000. Measured on the UV-K1 at index 0 with a strong carrier: the subfields act in the same directions as on the BK4819.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:10`<br>`0xFC00` | [`UNDOCUMENTED15_10`](#field-bk4829-10-1-0) | `rw` / `rw` | `0b000000`<br>`0x00` | No function described; reset 0x0038. |
| `9:8`<br>`0x0300` | [`LNA_SHORT_GAIN`](#field-bk4829-10-1-1) | `rw` / `rw` | `0b00`<br>`0x0` | 11 = 0 dB down to 00 = -19 dB (Beken doc). |
| `7:5`<br>`0x00E0` | [`LNA_GAIN`](#field-bk4829-10-1-2) | `rw` / `rw` | `0b001`<br>`0x1` | 111 = 0 dB down to 000 = -24 dB (Beken doc). |
| `4:3`<br>`0x0018` | [`MIXER_GAIN`](#field-bk4829-10-1-3) | `rw` / `rw` | `0b11`<br>`0x3` | 11 = 0 dB down to 00 = -8 dB (Beken doc). |
| `2:0`<br>`0x0007` | [`PGA_GAIN`](#field-bk4829-10-1-4) | `rw` / `rw` | `0b000`<br>`0x0` | 111 = 0 dB down to 000 = -33 dB (Beken doc). |

<a id="field-bk4829-10-1-0"></a>
**Bits 15:10 · `UNDOCUMENTED15_10` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-10-1-1"></a>
**Bits 9:8 · `LNA_SHORT_GAIN` — LNA short gain**

11 = 0 dB down to 00 = -19 dB (Beken doc). With a strong carrier, lower codes lowered the RSSI. Step sizes were compressed and not repeatable at that level.

<a id="field-bk4829-10-1-2"></a>
**Bits 7:5 · `LNA_GAIN` — LNA gain**

111 = 0 dB down to 000 = -24 dB (Beken doc). With a strong carrier, higher codes raised the RSSI. Step sizes were compressed and not repeatable at that level.

<a id="field-bk4829-10-1-3"></a>
**Bits 4:3 · `MIXER_GAIN` — Mixer gain**

11 = 0 dB down to 00 = -8 dB (Beken doc). With a strong carrier, lower codes lowered the RSSI. Step sizes were compressed and not repeatable at that level.

<a id="field-bk4829-10-1-4"></a>
**Bits 2:0 · `PGA_GAIN` — PGA gain**

111 = 0 dB down to 000 = -33 dB (Beken doc). With a strong carrier, higher codes raised the RSSI. Step sizes were compressed and not repeatable at that level.

---

[Previous: REG_0F](reg-0F.md) · [Next: REG_11](reg-11.md)
