# REG_14 — RX AGC gain table, index -1 (lowest gain)

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-14.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

Gain word for AGC index -1: [REG_14&lt;9:0&gt;](reg-14.md) sets the LNA short, LNA, mixer and PGA gains used while the AGC is at this index. The AGC steps through the table by index, 3 (highest gain) to -1 (lowest): [REG_10](reg-10.md) to [REG_13](reg-13.md) hold indices 0 to 3, [REG_14](reg-14.md) index -1. Gain laws per the Beken register list. [REG_0F](reg-0F.md) shows [REG_10](reg-10.md) to [REG_13](reg-13.md) as the words of indices 0-3 and [REG_14](reg-14.md) as the word of index 7 (index -1 as a 3-bit value); indices 4-6 read 0x0000. Subfield directions were measured in [REG_10](reg-10.md) (index 0) only; this register was not measured on its own.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:10`<br>`0xFC00` | [`UNDOCUMENTED15_10`](#field-bk4829-14-1-0) | `rw` / `rw` | `0b000000`<br>`0x00` | No function described; reset 0x0000. |
| `9:8`<br>`0x0300` | `LNA_SHORT_GAIN` | `rw` / `rw` | `0b00`<br>`0x0` | 11 = 0 dB down to 00 = -19 dB (Beken doc). |
| `7:5`<br>`0x00E0` | `LNA_GAIN` | `rw` / `rw` | `0b000`<br>`0x0` | 111 = 0 dB down to 000 = -24 dB (Beken doc). |
| `4:3`<br>`0x0018` | `MIXER_GAIN` | `rw` / `rw` | `0b00`<br>`0x0` | 11 = 0 dB down to 00 = -8 dB (Beken doc). |
| `2:0`<br>`0x0007` | `PGA_GAIN` | `rw` / `rw` | `0b000`<br>`0x0` | 111 = 0 dB down to 000 = -33 dB (Beken doc). |

<a id="field-bk4829-14-1-0"></a>
**Bits 15:10 · `UNDOCUMENTED15_10` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_13](reg-13.md) · [Next: REG_15](reg-15.md)
