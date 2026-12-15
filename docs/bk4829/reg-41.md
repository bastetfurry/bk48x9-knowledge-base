# REG_41 — Undocumented (TX tone path)

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-41.md) · [Differences](../differences.md)

**Reset:** `0x81C3`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:12`<br>`0xF000` | [`UNDOCUMENTED15_12`](#field-bk4829-41-1-0) | `rw` / `rw` | `0b1000`<br>`0x8` | No function described; reset 0x81C3. |
| `11`<br>`0x0800` | [`TONE_PATH_11`](#field-bk4829-41-1-1) | `rw` / `rw` | `0b0`<br>`0x0` | -24 dB with bit 11 set; waveform unchanged. |
| `10:9`<br>`0x0600` | `TONE_PATH_10_9` | `rw` / `rw` | `0b00`<br>`0x0` | [REG_41&lt;10:9&gt;](reg-41.md) no effect on the TX path. |
| `8:7`<br>`0x0180` | [`TONE_PATH_8_7`](#field-bk4829-41-1-3) | `rw` / `rw` | `0b11`<br>`0x3` | Affects how far bit 6 drops the tone. |
| `6`<br>`0x0040` | [`TONE_PATH_EN`](#field-bk4829-41-1-4) | `rw` / `rw` | `0b1`<br>`0x1` | Tone-path enable; 0 drops the tone 19-37 dB and adds noise. |
| `5:0`<br>`0x003F` | [`UNDOCUMENTED5_0`](#field-bk4829-41-1-5) | `rw` / `rw` | `0b000011`<br>`0x03` | No function described; reset 0x81C3. |

<a id="field-bk4829-41-1-0"></a>
**Bits 15:12 · `UNDOCUMENTED15_12` — Undocumented**

The read-back matrix lists the bits as read/write.

<a id="field-bk4829-41-1-1"></a>
**Bits 11 · `TONE_PATH_11` — Tone path**

11 = 1: -24 dB, waveform unchanged.

<a id="field-bk4829-41-1-3"></a>
**Bits 8:7 · `TONE_PATH_8_7` — Tone path**

6 = 0 drops the tone by 19-37 dB, variably, depending on [REG_41&lt;8:7&gt;](reg-41.md#field-bk4829-41-1-3), and adds broadband modulator noise.

<a id="field-bk4829-41-1-4"></a>
**Bits 6 · `TONE_PATH_EN` — Tone path enable**

6 = tone-path enable (normal when 1); 6 = 0 drops the tone by 19-37 dB, variably, depending on [REG_41&lt;8:7&gt;](reg-41.md#field-bk4829-41-1-3), and adds broadband modulator noise. 11 = 1: -24 dB, waveform unchanged. [REG_41&lt;10:9&gt;](reg-41.md) no effect. Reset value 0x81C3.

<a id="field-bk4829-41-1-5"></a>
**Bits 5:0 · `UNDOCUMENTED5_0` — Undocumented**

The read-back matrix lists the bits as read/write.

---

[Previous: REG_40](reg-40.md) · [Next: REG_42](reg-42.md)
