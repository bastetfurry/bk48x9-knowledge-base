# REG_30 — Power and link enables

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-30.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`VCO_CAL_EN`](#field-bk4829-30-1-0) | `rw` / `rw` | `0b0`<br>`0x0` | VCO calibration enable; a restart without it loses the signal (3/3 on a UV-K1). |
| `14`<br>`0x4000` | [`UNDOCUMENTED14`](#field-bk4829-30-1-1) | `rw` / `rw` | `0b0`<br>`0x0` | No effect found on TX tones or RX; reads 0 in RX and 1 in TX. |
| `13:10`<br>`0x3C00` | [`RX_LINK_EN`](#field-bk4829-30-1-2) | `rw` / `rw` | `0b0000`<br>`0x0` | RX link enable; 1111 = on, clearing stages lowers RSSI. |
| `9`<br>`0x0200` | [`AF_DAC_EN`](#field-bk4829-30-1-3) | `rw` / `rw` | `0b0`<br>`0x0` | Not measured; assumed as on the BK4819; firmware sets it in TX. |
| `8`<br>`0x0100` | [`DISC_MODE_DIS`](#field-bk4829-30-1-4) | `rw` / `rw` | `0b0`<br>`0x0` | Not measured functionally; assumed as on the BK4819. Clearing bit 8 left the RSSI/noise counts unchanged (3/3 on a UV-K1); audio untested. |
| `7:4`<br>`0x00F0` | [`PLL_EN`](#field-bk4829-30-1-5) | `rw` / `rw` | `0b0000`<br>`0x0` | PLL / VCO enable group; clearing [REG_30&lt;7:4&gt;](reg-30.md#field-bk4829-30-1-5) in RX loses the signal (3/3 on a UV-K1). |
| `3`<br>`0x0008` | [`PA_GAIN_EN`](#field-bk4829-30-1-6) | `rw` / `rw` | `0b0`<br>`0x0` | Must be 1 in TX: 0 removes the carrier (about -50 dB). |
| `2`<br>`0x0004` | [`MIC_ADC_EN`](#field-bk4829-30-1-7) | `rw` / `rw` | `0b0`<br>`0x0` | Switches the mic path; with it off TX sends only the tone generators. |
| `1:0`<br>`0x0003` | `DSP_EN` | `rw` / `rw` | `0b00`<br>`0x0` | As on the BK4819. |

<a id="field-bk4829-30-1-0"></a>
**Bits 15 · `VCO_CAL_EN` — VCO calibration enable**

In RX at 144.925 MHz with a 1 kHz tone at RSSI 301-302, writing 0x0200 then 0x3FF1 (bit 15 clear) gave RSSI 84-88 and noise 0x34-0x36; writing 0x0200 then 0xBFF1 restored RSSI 301, 3/3 on a UV-K1. The function name is from the BK4819; whether the restart also latches a new frequency ([REG_38](reg-38.md)/[REG_39](reg-39.md)) was not exercised. The earlier TX read-back with the register held was 0xC3FA (AF DAC on, mic ADC off); TX was not re-tested in this batch.

<a id="field-bk4829-30-1-1"></a>
**Bits 14 · `UNDOCUMENTED14` — Undocumented**

No effect found on TX tones (live and across a restart) or RX. Reads 0 in RX (0xBFF1) and 1 in TX (0xC3FA).

<a id="field-bk4829-30-1-2"></a>
**Bits 13:10 · `RX_LINK_EN` — RX link enable**

1111 = on; clearing stages lowers RSSI from 301 to 183 (0x9FF1), 46 (0xB7F1), 31 (0x8FF1), 29 (0xAFF1), 0 (0xBBF1).

<a id="field-bk4829-30-1-3"></a>
**Bits 9 · `AF_DAC_EN` — AF DAC enable**

Not measured; assumed as on the BK4819. The firmware sets it in TX (TX read-back 0xC3FA, baseline).

<a id="field-bk4829-30-1-4"></a>
**Bits 8 · `DISC_MODE_DIS` — Discriminator mode disable**

In RX at 144.925 MHz with a 1 kHz tone at RSSI 301-302, writing 0x0200 then 0xBEF1 (bit 8 clear) left RSSI at 301 and noise at 0x12-0x13, the same as the base within one count, 3/3 on a UV-K1. The discriminator/audio path was not measured, so the functional no-effect claim remains assumed as on the BK4819.

<a id="field-bk4829-30-1-5"></a>
**Bits 7:4 · `PLL_EN` — PLL / VCO enable**

In RX at 144.925 MHz with a 1 kHz tone at RSSI 301-302, writing 0x0200 then 0xBF01 (bits 7:4 clear) gave RSSI 88 and noise 0x37-0x38; writing 0x0200 then 0xBFF1 restored RSSI 301, 3/3 on a UV-K1. The four bits were cleared together, so per-bit attribution is not established. The 'PLL / VCO enable group' name is from the BK4819. TX was not re-tested in this batch.

<a id="field-bk4829-30-1-6"></a>
**Bits 3 · `PA_GAIN_EN` — PA gain enable**

Writing 30 = 0xC3F2 (bit 3 clear) live in TX, without the 0x0200 link restart, drops the carrier by 49.5-50.8 dB (to the measurement floor), 3/3 rounds. Setting it back to 0xC3FA while still in TX made the radio's MCU link fail in 2 of 3 rounds (no reply, USB disconnect once); the radio recovered after unkeying. Set it only together with a link restart. Measured on the UV-K1 at PA bias 0x30, SDR, 3 rounds.

<a id="field-bk4829-30-1-7"></a>
**Bits 2 · `MIC_ADC_EN` — Mic ADC enable**

Switches the mic path on and off. TX with it off sends only the tone generators (a clean digital source).

---

[Previous: REG_2F](reg-2F.md) · [Next: REG_31](reg-31.md)
