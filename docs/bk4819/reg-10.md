# REG_10 — RX AGC gain table, index 0

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-10.md) · [Differences](../differences.md)

**Reset:** `0x0038`

**Notes**

Gain word for AGC index 0: [REG_10&lt;9:0&gt;](reg-10.md) sets the LNA short, LNA, mixer and PGA gains used while the AGC is at this index. The AGC steps through the table by index, 3 (highest gain) to -1 (lowest): [REG_10](reg-10.md) to [REG_13](reg-13.md) hold indices 0 to 3, [REG_14](reg-14.md) index -1. Gain laws per the Beken register list. Same layout as [REG_13](reg-13.md), where the subfields were measured at a fixed index; this register was not measured on its own. [REG_0F](reg-0F.md) reads the word of the current index (checked for indices 0-3).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:10`<br>`0xFC00` | [`UNDOCUMENTED15_10`](#field-bk4819-10-0-0) | `rw` / `rw` | `0b000000`<br>`0x00` | No function described; reset 0x0038. |
| `9:8`<br>`0x0300` | `LNA_SHORT_GAIN` | `rw` / `rw` | `0b00`<br>`0x0` | 11 = 0 dB down to 00 = -19 dB (Beken doc). |
| `7:5`<br>`0x00E0` | `LNA_GAIN` | `rw` / `rw` | `0b001`<br>`0x1` | 111 = 0 dB down to 000 = -24 dB (Beken doc). |
| `4:3`<br>`0x0018` | `MIXER_GAIN` | `rw` / `rw` | `0b11`<br>`0x3` | 11 = 0 dB down to 00 = -8 dB (Beken doc). |
| `2:0`<br>`0x0007` | `PGA_GAIN` | `rw` / `rw` | `0b000`<br>`0x0` | 111 = 0 dB down to 000 = -33 dB (Beken doc). |

<a id="field-bk4819-10-0-0"></a>
**Bits 15:10 · `UNDOCUMENTED15_10` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_0F](reg-0F.md) · [Next: REG_11](reg-11.md)
