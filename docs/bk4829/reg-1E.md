# REG_1E — Undocumented (front end and tone path)

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-1E.md) · [Differences](../differences.md)

**Reset:** `0x4C51`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`TONE_PATH_15_14`](#field-bk4829-1E-1-0) | `rw` / `rw` | `0b01`<br>`0x1` | No effect for 00 and 01. |
| `13:12`<br>`0x3000` | [`FRONT_END_13_12`](#field-bk4829-1E-1-1) | `rw` / `rw` | `0b00`<br>`0x0` | Undocumented front-end bits 13:12; firmware initialises it; see the [REG_1E&lt;11:8&gt;](reg-1E.md) group for the deafening law. |
| `11:10`<br>`0x0C00` | [`TONE_PATH_11_10`](#field-bk4829-1E-1-2) | `rw` / `rw` | `0b11`<br>`0x3` | Must be 11 in TX; other values remove or move the carrier. |
| `9`<br>`0x0200` | [`TONE_PATH_9`](#field-bk4829-1E-1-3) | `rw` / `rw` | `0b0`<br>`0x0` | No effect alone in TX (<0.5 dB). |
| `8`<br>`0x0100` | [`FRONT_END_8`](#field-bk4829-1E-1-4) | `rw` / `rw` | `0b0`<br>`0x0` | Front-end bit 8; part of the [REG_1E&lt;11:8&gt;](reg-1E.md) group; not separately isolated. |
| `7:0`<br>`0x00FF` | [`FRONT_END_7_0`](#field-bk4829-1E-1-5) | `rw` / `rw` | `0b01010001`<br>`0x51` | Function not established; bounded strong-level AF test only. |

<a id="field-bk4829-1E-1-0"></a>
**Bits 15:14 · `TONE_PATH_15_14` — Tone path**

[REG_1E&lt;15:14&gt;](reg-1E.md#field-bk4829-1E-1-0) = 00/01: no effect.

<a id="field-bk4829-1E-1-1"></a>
**Bits 13:12 · `FRONT_END_13_12` — Undocumented front end**

Firmware initialises it. The same deafening law as the BK4819 with a signal. TX effects: see the [REG_1E](reg-1E.md) tone-path field.

<a id="field-bk4829-1E-1-2"></a>
**Bits 11:10 · `TONE_PATH_11_10` — Tone path**

TX: [REG_1E&lt;11:10&gt;](reg-1E.md#field-bk4829-1E-1-2) must be 11; any other value leaves no carrier within 100 kHz. 10/11 move the carrier about 54 kHz up at about -20 dB, off the channel: never set them in TX.

<a id="field-bk4829-1E-1-3"></a>
**Bits 9 · `TONE_PATH_9` — Tone path**

9 alone in TX: no effect (<0.5 dB on both tones; carrier unchanged).

<a id="field-bk4829-1E-1-4"></a>
**Bits 8 · `FRONT_END_8` — Undocumented front end**

Part of the [REG_1E&lt;11:8&gt;](reg-1E.md) front-end group: the receiver is deaf when [REG_1E&lt;11:8&gt;](reg-1E.md) = 1000 with a signal. Bit 8 alone was not isolated; see the [REG_1E&lt;13:12&gt;](reg-1E.md#field-bk4829-1E-1-1) field for the group law.

<a id="field-bk4829-1E-1-5"></a>
**Bits 7:0 · `FRONT_END_7_0` — Undocumented front end**

Function of [REG_1E&lt;7:0&gt;](reg-1E.md#field-bk4829-1E-1-5) is not established. One UV-K1 strong-level check set [REG_1E&lt;7:0&gt;](reg-1E.md#field-bk4829-1E-1-5) to 00/FF/AA/55 at 1 kHz with RSSI 302, AGC index 0, noise 18-20 and glitch 0, and saw no AF level change over three blocks in one key-up (code a1 within +0.02 dB of the base mean; [REG_6F](reg-6F.md) level 146-147). There was no per-state [REG_1E](reg-1E.md) read-back (harness writes only); weak/medium levels, FSK and a paired BK4819 run were not tested, so this is not a general no-effect claim and the field stays '-'.

---

[Previous: REG_1D](reg-1D.md) · [Next: REG_1F](reg-1F.md)
