# REG_41 — Undocumented (TX tone path)

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-41.md) · [Differences](../differences.md)

**Reset:** `0x81C3`

**Notes**

TONE_PATH_11, TONE_PATH_10_9, TONE_PATH_8_7, TONE_PATH_EN: Measured on the UV-K5 V1 in TX (LOW, [REG_41](reg-41.md) from 0x81C3), Tone1 1 kHz at about 540 Hz deviation, SDR; each value between two references, 3 rounds in different orders.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:12`<br>`0xF000` | [`UNDOCUMENTED15_12`](#field-bk4819-41-0-0) | `rw` / `rw` | `0b1000`<br>`0x8` | No function described; reset 0x81C3. |
| `11`<br>`0x0800` | [`TONE_PATH_11`](#field-bk4819-41-0-1) | `rw` / `rw` | `0b0`<br>`0x0` | 1 = tone 24 dB lower. |
| `10:9`<br>`0x0600` | [`TONE_PATH_10_9`](#field-bk4819-41-0-2) | `rw` / `rw` | `0b00`<br>`0x0` | No observed effect. |
| `8:7`<br>`0x0180` | [`TONE_PATH_8_7`](#field-bk4819-41-0-3) | `rw` / `rw` | `0b11`<br>`0x3` | No observed effect with bit 6 = 1. |
| `6`<br>`0x0040` | [`TONE_PATH_EN`](#field-bk4819-41-0-4) | `rw` / `rw` | `0b1`<br>`0x1` | Must be 1 in TX: 0 removes the transmitted carrier (about -45 dB in a 25 kHz window). |
| `5:0`<br>`0x003F` | [`UNDOCUMENTED5_0`](#field-bk4819-41-0-5) | `rw` / `rw` | `0b000011`<br>`0x03` | No function described; reset 0x81C3. |

<a id="field-bk4819-41-0-0"></a>
**Bits 15:12 · `UNDOCUMENTED15_12` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4819-41-0-1"></a>
**Bits 11 · `TONE_PATH_11` — Tone path**

1 lowers the Tone1 deviation by 24.4 dB (23.9-24.7 dB), with noise, carrier frequency and RF level unchanged. The same -24 dB as on the BK4829. Conditions: see the layout notes.

<a id="field-bk4819-41-0-2"></a>
**Bits 10:9 · `TONE_PATH_10_9` — Tone path**

All four values give the same tone level within 0.1 dB, the same noise within 0.5 dB, carrier within 0.5 Hz and RF level within 0.4 dB. Conditions: see the layout notes.

<a id="field-bk4819-41-0-3"></a>
**Bits 8:7 · `TONE_PATH_8_7` — Tone path**

With bit 6 = 1, all four values give the same tone level (within 0.1 dB), noise, carrier frequency and RF level (within 1 dB once, otherwise 0.4 dB). With bit 6 = 0 the carrier is gone for every value (see bit 6). Conditions: see the layout notes.

<a id="field-bk4819-41-0-4"></a>
**Bits 6 · `TONE_PATH_EN` — Tone path enable**

1 = normal TX. With 0 the RF level within ±12.5 kHz of the channel drops by about 45 dB for every value of bits 8:7, so the tone and noise in the demodulated signal are meaningless; where the power goes (off-channel or off) was not checked. Do not clear it in TX. Restoring 1 restores the carrier. Conditions: see the layout notes.

<a id="field-bk4819-41-0-5"></a>
**Bits 5:0 · `UNDOCUMENTED5_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_40](reg-40.md) · [Next: REG_42](reg-42.md)
