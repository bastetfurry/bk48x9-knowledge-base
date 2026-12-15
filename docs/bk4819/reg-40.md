# REG_40 — TX deviation

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-40.md) · [Differences](../differences.md)

**Reset:** `0x34D0`

**Notes**

Floating point: deviation = k × 2^((E + 4) mod 16) × (1 + M / 256), E = [REG_40&lt;11:8&gt;](reg-40.md#field-bk4819-40-0-2), M = [REG_40&lt;7:0&gt;](reg-40.md#field-bk4819-40-0-3). Doubles per 0x100 up to 0xB00; 0xC-0xF wrap to the smallest steps. k depends on the input level and board (UV-K5 V1: 28.7 Hz at E = 0 for a 1 kHz mic tone at -6 dBFS; the firmware value 0x34D0 (baseline) gives 832 Hz). Fits within 1 % above 200 Hz deviation.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`UNDOCUMENTED15_13`](#field-bk4819-40-0-0) | `rw` / `rw` | `0b001`<br>`0x1` | Undocumented; 001 (firmware) vs 000: no deviation change. Other values not tested. |
| `12`<br>`0x1000` | [`DEV_ENABLE`](#field-bk4819-40-0-1) | `rw` / `rw` | `0b1`<br>`0x1` | 0 = no modulation; carrier unchanged. |
| `11:8`<br>`0x0F00` | [`TX_DEV_E`](#field-bk4819-40-0-2) | `rw` / `rw` | `0b0100`<br>`0x4` | Exponent E in the TX deviation law. |
| `7:0`<br>`0x00FF` | [`TX_DEV_M`](#field-bk4819-40-0-3) | `rw` / `rw` | `0b11010000`<br>`0xD0` | Mantissa M in the TX deviation law. |

<a id="field-bk4819-40-0-0"></a>
**Bits 15:13 · `UNDOCUMENTED15_13` — Undocumented (001 vs 000: no deviation change)**

001 (the firmware's value) vs 000: no deviation change; the other six values were not tested. Firmware preserves these bits.

<a id="field-bk4819-40-0-1"></a>
**Bits 12 · `DEV_ENABLE` — Deviation enable**

0 = no modulation: the tones drop by about 40 dB to the floor, carrier unchanged.

<a id="field-bk4819-40-0-2"></a>
**Bits 11:8 · `TX_DEV_E` — Deviation exponent E**

E = bits 11:8 in deviation = k × 2^((E + 4) mod 16) × (1 + M / 256); 0xC-0xF wrap to the smallest steps.

<a id="field-bk4819-40-0-3"></a>
**Bits 7:0 · `TX_DEV_M` — Deviation mantissa M**

M = bits 7:0 in the deviation law; linear mantissa. Doubles per 0x100 up to 0xB00.

---

[Previous: REG_3F](reg-3F.md) · [Next: REG_41](reg-41.md)
