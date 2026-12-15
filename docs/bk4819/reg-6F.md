# REG_6F — AF level readout

[Index](../index.md) · [BK4819 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4829 version](../bk4829/reg-6F.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`CONSTANT15`](#field-bk4819-6F-0-0) | `zero` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0x0000. |
| `14:8`<br>`0x7F00` | [`TX_AF_LEVEL`](#field-bk4819-6F-0-1) | `status` / `ignored` | `0b0000000`<br>`0x00` | TX AF level; reads 3 at every Tone1 gain. |
| `7:0`<br>`0x00FF` | [`AF_LEVEL`](#field-bk4819-6F-0-2) | `status` / `ignored` | `0b00000000`<br>`0x00` | RX demodulated audio level and TX tone level; 1.00 count per dB. |

<a id="field-bk4819-6F-0-0"></a>
**Bits 15 · `CONSTANT15` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-6F-0-1"></a>
**Bits 14:8 · `TX_AF_LEVEL` — TX AF level**

TX (UV-K5 V1): reads 3 at every Tone1 gain (1-2 with no tone output); no level information in these bits.

<a id="field-bk4819-6F-0-2"></a>
**Bits 7:0 · `AF_LEVEL` — AF level**

Documented as the TX/RX AF input amplitude in dB. See the measured [REG_6F&lt;7:0&gt;](reg-6F.md#field-bk4819-6F-0-2) field. RX: demodulated audio level, 1.00 count per dB (75 at 0.42 kHz deviation, 90 at 2.68 kHz, 1 kHz tone); saturates at 91 (0x5B). Read after the [REG_43&lt;2&gt;](reg-43.md#field-bk4819-43-0-6) +6 dB stage and the wide/narrow scaling. TX (UV-K5 V1): the tone level on the same scale as in RX, 0.99 counts per dB (72 at Tone1 gain 0x00), saturating at 91.

---

[Previous: REG_6E](reg-6E.md) · [Next: REG_70](reg-70.md)
