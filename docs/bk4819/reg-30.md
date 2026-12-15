# REG_30 — Power and link enables

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-30.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`VCO_CAL_EN`](#field-bk4819-30-0-0) | `rw` / `rw` | `0b0`<br>`0x0` | VCO calibration enable; set on every link restart. A restart without it loses the signal (3/3 on an RT-890). |
| `14`<br>`0x4000` | [`NO_EFFECT14`](#field-bk4819-30-0-1) | `rw` / `rw` | `0b0`<br>`0x0` | No effect found in RX, live or across a restart, or on TX deviation and noise. |
| `13:10`<br>`0x3C00` | [`RX_LINK_EN`](#field-bk4819-30-0-2) | `rw` / `rw` | `0b0000`<br>`0x0` | RX link enable; 1111 = on, clearing one stage degrades or deafens the receiver. |
| `9`<br>`0x0200` | `AF_DAC_EN` | `rw` / `rw` | `0b0`<br>`0x0` | Enables the speaker DAC path. |
| `8`<br>`0x0100` | [`DISC_MODE_DIS`](#field-bk4819-30-0-4) | `rw` / `rw` | `0b0`<br>`0x0` | Discriminator mode disable; clearing it in RX had no effect. |
| `7:4`<br>`0x00F0` | `PLL_EN` | `rw` / `rw` | `0b0000`<br>`0x0` | PLL and VCO enables; the firmware sets it in RX and TX. |
| `3`<br>`0x0008` | [`PA_GAIN_EN`](#field-bk4819-30-0-6) | `rw` / `rw` | `0b0`<br>`0x0` | PA gain enable (TX); setting it in RX has no effect. |
| `2`<br>`0x0004` | [`MIC_ADC_EN`](#field-bk4819-30-0-7) | `rw` / `rw` | `0b0`<br>`0x0` | Mic ADC enable (TX); setting it in RX has no effect. |
| `1:0`<br>`0x0003` | `DSP_EN` | `rw` / `rw` | `0b00`<br>`0x0` | 1 = TX DSP, 0 = RX DSP. |

<a id="field-bk4819-30-0-0"></a>
**Bits 15 · `VCO_CAL_EN` — VCO calibration enable**

Set it whenever the link is restarted: a restart without it loses the signal (3/3 on an RT-890: 0x0200+BFF1 kept RSSI 332-334 and squelch open; 0x0200+3FF1 gave RSSI 141-144, noise 79-81, squelch closed). A new [REG_38](reg-38.md) word written before a [REG_30](reg-30.md) restart was in effect after it on the same RT-890 ([REG_38](reg-38.md)=0x2851 read-back 3/3 after each restart, 6/6 total; [REG_39](reg-39.md)=0x00DD; RSSI 240/242/240 with bit 15 set vs 145/145/141 with it clear, against a 331/331/335 base at [REG_38](reg-38.md)=0x236F; restore 330/331/334). Both set and clear at [REG_38](reg-38.md)=0x2851 were squelch-closed (SQ 0); only base/restore at 0x236F were SQ 1. The test used the RSSI proxy and did not separate a live [REG_38](reg-38.md) write from a restart latch; one device and one strong level. RX = 0xBFF1, TX = 0xC1FE, idle = 0x0000. To restart the link, write 0x0200 first, then the target value. Reads 0xC1FE in TX on the UV-K5 V1 (measured).

<a id="field-bk4819-30-0-1"></a>
**Bits 14 · `NO_EFFECT14` — No effect found (RX and TX)**

No effect found: RX strong and weak signals, live and across a restart; TX deviation, offset, noise and carrier level unchanged.

<a id="field-bk4819-30-0-2"></a>
**Bits 13:10 · `RX_LINK_EN` — RX link enable**

1111 = on. Clearing one stage with a strong signal: [REG_30&lt;13&gt;](reg-30.md) about -130 RSSI counts with the audio unchanged (usable as a fixed attenuator for tests); [REG_30&lt;11&gt;](reg-30.md) RSSI about 90-100 and +17 dB noise; [REG_30&lt;12&gt;](reg-30.md) and [REG_30&lt;10&gt;](reg-30.md) deaf (the RT-890 still received weakly with [REG_30&lt;12&gt;](reg-30.md) cleared).

<a id="field-bk4819-30-0-4"></a>
**Bits 8 · `DISC_MODE_DIS` — Discriminator mode disable**

Documented as 'DISC mode disable'. Clearing it in RX with a strong signal had no effect.

<a id="field-bk4819-30-0-6"></a>
**Bits 3 · `PA_GAIN_EN` — PA gain enable**

PA gain enable (TX). Setting it in RX has no effect.

<a id="field-bk4819-30-0-7"></a>
**Bits 2 · `MIC_ADC_EN` — Mic ADC enable**

Mic ADC enable (TX). Setting it in RX has no effect.

---

[Previous: REG_2F](reg-2F.md) · [Next: REG_31](reg-31.md)
