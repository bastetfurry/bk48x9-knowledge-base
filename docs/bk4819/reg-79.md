# REG_79 — VOX off threshold and interval

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-79.md) · [Differences](../differences.md)

**Reset:** `0x4040`

**Notes**

The VOX detector runs only with [REG_31&lt;2&gt;](reg-31.md#field-bk4819-31-0-6) = 1 and [REG_79&lt;15:11&gt;](reg-79.md#field-bk4819-79-0-0) != 0. It compares the voice amplitude ([REG_64](reg-64.md)) with two thresholds: on = [REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-1), off = min([REG_79&lt;10:0&gt;](reg-79.md#field-bk4819-79-0-1), [REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-1)), both on the same scale, about 17.6 [REG_64](reg-64.md) counts per threshold step (17.2-18.8). With [REG_79&lt;10:0&gt;](reg-79.md#field-bk4819-79-0-1) >= [REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-1) there is no hysteresis and VOX chatters on a level near the threshold; set [REG_79](reg-79.md) below [REG_46](reg-46.md) for hysteresis. [REG_64](reg-64.md) lags the detector, so a [REG_64](reg-64.md) read taken as VOX switches shows about 16x on a rising level and about 20x on a falling one. [REG_0C&lt;2&gt;](reg-0C.md#field-bk4819-0C-0-11) shows the VOX state; going on raises [REG_02&lt;4&gt;](reg-02.md#field-bk4819-02-0-11) and the release raises [REG_02&lt;5&gt;](reg-02.md#field-bk4819-02-0-10) (the reverse of the names in Beken's list). [REG_7A&lt;15:12&gt;](reg-7A.md#field-bk4819-7A-0-0) sets the release delay. Measured on the UV-K5 V1 in RX (no carrier) with a 1 kHz mic tone, [REG_7A&lt;15:12&gt;](reg-7A.md#field-bk4819-7A-0-0) = 0 and the firmware held; on that radio [REG_64](reg-64.md) idles at about 115-140 with no mic signal, so thresholds below about 8 cannot be told apart.

**Usage**

Enable with [REG_31&lt;2&gt;](reg-31.md#field-bk4819-31-0-6) = 1, keep [REG_79&lt;15:11&gt;](reg-79.md#field-bk4819-79-0-0) non-zero (reset 8), set [REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-1) to the on level / 17.6 and [REG_79&lt;10:0&gt;](reg-79.md#field-bk4819-79-0-1) below it for hysteresis (for example 0x50 / 0x40).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:11`<br>`0xF800` | [`VOX_INTERVAL`](#field-bk4819-79-0-0) | `rw` / `rw` | `0b01000`<br>`0x08` | Detection interval; 0 stops VOX; larger values slow trip and release; reset 8. |
| `10:0`<br>`0x07FF` | [`VOX_OFF_THRESHOLD`](#field-bk4819-79-0-1) | `rw` / `rw` | `0b00001000000`<br>`0x040` | VOX off threshold, effective value min(this, [REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-1)); 0 keeps VOX on; reset 0x040. |

<a id="field-bk4819-79-0-0"></a>
**Bits 15:11 · `VOX_INTERVAL` — VOX detection interval**

Detection interval. 0 stops VOX detection: VOX never trips and [REG_64](reg-64.md) does not follow the mic. Larger values update [REG_64](reg-64.md) less often and slow the detector: [REG_64](reg-64.md) changes every 50 ms or faster at codes 1-8 and every 100 ms at code 31; after a tone step VOX trips 0.05 s after the tone at codes 1-4, 0.1 s at 8-16 and 0.15-0.2 s at 31, and the release (delay 0) comes 0.06 s, 0.12 s and 0.16-0.22 s after the tone ends. Roughly 3-4 ms per code; the exact unit is not resolved (50 ms polling).

<a id="field-bk4819-79-0-1"></a>
**Bits 10:0 · `VOX_OFF_THRESHOLD` — VOX off threshold**

Voice amplitude threshold for VOX off. The effective off threshold is min([REG_79&lt;10:0&gt;](reg-79.md#field-bk4819-79-0-1), [REG_46&lt;10:0&gt;](reg-46.md#field-bk4819-46-0-1)) on the same scale as [REG_46](reg-46.md) (about 17.6 [REG_64](reg-64.md) counts per step): with [REG_46](reg-46.md) = 0x20 the release level follows [REG_79](reg-79.md) at 0x10 and 0x18 and is the same for 0x20, 0x40 and 0x7FF. 0 keeps VOX on for good once tripped. Below about 8 the release on the UV-K5 V1 came near the idle level of [REG_64](reg-64.md) (about 150), so small values are not resolved there.

---

[Previous: REG_78](reg-78.md) · [Next: REG_7A](reg-7A.md)
