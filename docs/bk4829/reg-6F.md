# REG_6F — AF level readout

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-6F.md) · [Differences](../differences.md)

**Reset:** `0x3000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`CONSTANT15`](#field-bk4829-6F-1-0) | `zero` / `ignored` | `0b0`<br>`0x0` | No function described; reset 0x3000. |
| `14:8`<br>`0x7F00` | [`TX_AF_LEVEL`](#field-bk4829-6F-1-1) | `status` / `ignored` | `0b0110000`<br>`0x30` | TX tone-path level; smaller = louder. |
| `7:0`<br>`0x00FF` | [`AF_LEVEL`](#field-bk4829-6F-1-2) | `status` / `ignored` | `0b00000000`<br>`0x00` | RX demodulated audio level and TX tone level; 2.0 counts per dB. |

<a id="field-bk4829-6F-1-0"></a>
**Bits 15 · `CONSTANT15` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-6F-1-1"></a>
**Bits 14:8 · `TX_AF_LEVEL` — TX AF level**

TX: tone-path level, smaller = louder: 68 for Tone1 gains up to 0x30 (1 kHz), then 63-64 / 57 / 51-52 / 45 / 39 at 0x40 / 0x50 / 0x60 / 0x70 / 0x7F. Blind to DC.

<a id="field-bk4829-6F-1-2"></a>
**Bits 7:0 · `AF_LEVEL` — AF level**

See the measured [REG_6F&lt;7:0&gt;](reg-6F.md#field-bk4829-6F-1-2) field. RX: demodulated audio level, 2.0 counts per dB (36 bare carrier, 147 at 2.3 kHz deviation, noise about 145); [REG_6F&lt;15:8&gt;](reg-6F.md) reads 48. TX: the tone level on the same scale as in RX, 1.97 counts per dB (108 at Tone1 gain 0x00, 156 at 0x7F).

---

[Previous: REG_6E](reg-6E.md) · [Next: REG_70](reg-70.md)
