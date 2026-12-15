# REG_46 — VOX on threshold

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-46.md) · [Differences](../differences.md)

**Reset:** `0xA050`

**Notes**

The VOX detector runs only with [REG_31&lt;2&gt;](reg-31.md#field-bk4819-31-0-6) = 1 and [REG_79&lt;15:11&gt;](reg-79.md#field-bk4819-79-0-0) != 0. It compares the voice amplitude ([REG_64](reg-64.md)) with two thresholds: on = [REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-1), off = min([REG_79&lt;10:0&gt;](reg-79.md#field-bk4819-79-0-1), [REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-1)), both on the same scale, about 17.6 [REG_64](reg-64.md) counts per threshold step (17.2-18.8). With [REG_79&lt;10:0&gt;](reg-79.md#field-bk4819-79-0-1) >= [REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-1) there is no hysteresis and VOX chatters on a level near the threshold; set [REG_79](reg-79.md) below [REG_46](reg-46.md) for hysteresis. [REG_64](reg-64.md) lags the detector, so a [REG_64](reg-64.md) read taken as VOX switches shows about 16x on a rising level and about 20x on a falling one. [REG_0C&lt;2&gt;](reg-0C.md#field-bk4819-0C-0-11) shows the VOX state; going on raises [REG_02&lt;4&gt;](reg-02.md#field-bk4819-02-0-11) and the release raises [REG_02&lt;5&gt;](reg-02.md#field-bk4819-02-0-10) (the reverse of the names in Beken's list). [REG_7A&lt;15:12&gt;](reg-7A.md#field-bk4819-7A-0-0) sets the release delay. Measured on the UV-K5 V1 in RX (no carrier) with a 1 kHz mic tone, [REG_7A&lt;15:12&gt;](reg-7A.md#field-bk4819-7A-0-0) = 0 and the firmware held; on that radio [REG_64](reg-64.md) idles at about 115-140 with no mic signal, so thresholds below about 8 cannot be told apart.

**Usage**

Enable with [REG_31&lt;2&gt;](reg-31.md#field-bk4819-31-0-6) = 1, keep [REG_79&lt;15:11&gt;](reg-79.md#field-bk4819-79-0-0) non-zero (reset 8), set [REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-1) to the on level / 17.6 and [REG_79&lt;10:0&gt;](reg-79.md#field-bk4819-79-0-1) below it for hysteresis (for example 0x50 / 0x40).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:11`<br>`0xF800` | [`NO_EFFECT15_11`](#field-bk4819-46-0-0) | `rw` / `rw` | `0b10100`<br>`0x14` | No measured function; reset 10100. |
| `10:0`<br>`0x07FF` | [`VOX_ON_THRESHOLD`](#field-bk4819-46-0-1) | `rw` / `rw` | `0b00001010000`<br>`0x050` | VOX turns on when [REG_64](reg-64.md) exceeds about 17.6 × this value; reset 0x050. |

<a id="field-bk4819-46-0-0"></a>
**Bits 15:11 · `NO_EFFECT15_11` — No effect found (VOX levels)**

Not described by Beken. Hold writes. No measured effect: VOX trips and releases at the same levels (within 12 %) with [REG_46&lt;15:11&gt;](reg-46.md#field-bk4819-46-0-0) = 00000, 00100, 01000, 10000, 10100 (reset), 10101, 10110 and 11100.

<a id="field-bk4819-46-0-1"></a>
**Bits 10:0 · `VOX_ON_THRESHOLD` — VOX on threshold**

Voice amplitude threshold for VOX on, proportional: VOX trips at [REG_64](reg-64.md) of about 17.6 × this value (17.2-18.8 for 0x20 and 0x40, from up and down level ramps; 0x10 18.4-20.3). Reset 0x50 = [REG_64](reg-64.md) of about 1400; on the UV-K5 V1 a 1 kHz mic tone at -10 dBFS gives [REG_64](reg-64.md) about 0x2D0-0x300 (720-770). This value is also the upper limit of the off threshold (see [REG_79](reg-79.md)).

---

[Previous: REG_45](reg-45.md) · [Next: REG_47](reg-47.md)
