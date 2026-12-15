# REG_40 — TX deviation

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-40.md) · [Differences](../differences.md)

**Reset:** `0x34D0`

**Notes**

The same law: x2 per 0x100 with a linear mantissa (0x680 = 1.5 × 0x600), no fold up to 0x900. The firmware initialises [REG_40](reg-40.md).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`NO_EFFECT15_13`](#field-bk4829-40-1-0) | `rw` / `rw` | `0b001`<br>`0x1` | No observed effect on TX deviation, RF level or carrier (values 0-7). |
| `12`<br>`0x1000` | [`DEV_ENABLE`](#field-bk4829-40-1-1) | `rw` / `rw` | `0b1`<br>`0x1` | 0 = no modulation; carrier unchanged. |
| `11:8`<br>`0x0F00` | [`TX_DEV_E`](#field-bk4829-40-1-2) | `rw` / `rw` | `0b0100`<br>`0x4` | Exponent E in the TX deviation law. |
| `7:0`<br>`0x00FF` | [`TX_DEV_M`](#field-bk4829-40-1-3) | `rw` / `rw` | `0b11010000`<br>`0xD0` | Mantissa M in the TX deviation law. |

<a id="field-bk4829-40-1-0"></a>
**Bits 15:13 · `NO_EFFECT15_13` — No effect found (TX, all values)**

No observed effect: all eight values (the firmware's 001 and the other seven) give the same deviation as 001 within 0.05 dB for Tone1 at 400, 1000 and 2500 Hz (about 1.3 kHz deviation), the same RF level within 0.5 dB and the same carrier within 2.3 Hz. Measured on the UV-K1 at PA bias 0x0F with an SDR, each value between two references, 3 rounds in different orders. The bits hold writes; keep the firmware's value.

<a id="field-bk4829-40-1-1"></a>
**Bits 12 · `DEV_ENABLE` — Deviation enable**

As on the BK4819: 0 = no modulation (both tones about -60 dB), carrier unchanged.

<a id="field-bk4829-40-1-2"></a>
**Bits 11:8 · `TX_DEV_E` — Deviation exponent E**

E = bits 11:8; same law as on the BK4819, x2 per 0x100 with a linear mantissa, no fold up to 0x900.

<a id="field-bk4829-40-1-3"></a>
**Bits 7:0 · `TX_DEV_M` — Deviation mantissa M**

M = bits 7:0; linear mantissa (0x680 = 1.5 × 0x600).

---

[Previous: REG_3F](reg-3F.md) · [Next: REG_41](reg-41.md)
