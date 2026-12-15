# REG_79 — VOX off threshold and interval

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-79.md) · [Differences](../differences.md)

**Reset:** `0x4040`

**Notes**

Not measured on the BK4829 (its mic path could not be measured). Assumed to work as on the BK4819: same address, same read/write access on all 16 bits, same reset value.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:11`<br>`0xF800` | [`VOX_INTERVAL`](#field-bk4829-79-1-0) | `rw` / `rw` | `0b01000`<br>`0x08` | Detection interval; 0 stops VOX; larger values slow trip and release; reset 8. |
| `10:0`<br>`0x07FF` | [`VOX_OFF_THRESHOLD`](#field-bk4829-79-1-1) | `rw` / `rw` | `0b00001000000`<br>`0x040` | VOX off threshold, effective value min(this, [REG_46&lt;10:0&gt;](reg-46.md#field-bk4829-46-1-1)); 0 keeps VOX on; reset 0x040. |

<a id="field-bk4829-79-1-0"></a>
**Bits 15:11 · `VOX_INTERVAL` — VOX detection interval**

Not measured on the BK4829 (its mic path could not be measured). Detection interval. 0 stops VOX detection: VOX never trips and [REG_64](reg-64.md) does not follow the mic. Larger values update [REG_64](reg-64.md) less often and slow the detector: [REG_64](reg-64.md) changes every 50 ms or faster at codes 1-8 and every 100 ms at code 31; after a tone step VOX trips 0.05 s after the tone at codes 1-4, 0.1 s at 8-16 and 0.15-0.2 s at 31, and the release (delay 0) comes 0.06 s, 0.12 s and 0.16-0.22 s after the tone ends. Roughly 3-4 ms per code; the exact unit is not resolved (50 ms polling). Conditions: see the layout notes.

<a id="field-bk4829-79-1-1"></a>
**Bits 10:0 · `VOX_OFF_THRESHOLD` — VOX off threshold**

Not measured on the BK4829 (its mic path could not be measured). Voice amplitude threshold for VOX off. The effective off threshold is min([REG_79&lt;10:0&gt;](reg-79.md#field-bk4829-79-1-1), [REG_46&lt;10:0&gt;](reg-46.md#field-bk4829-46-1-1)) on the same scale as [REG_46](reg-46.md) (about 17.6 [REG_64](reg-64.md) counts per step): with [REG_46](reg-46.md) = 0x20 the release level follows [REG_79](reg-79.md) at 0x10 and 0x18 and is the same for 0x20, 0x40 and 0x7FF. 0 keeps VOX on for good once tripped. Below about 8 the release on the UV-K5 V1 came near the idle level of [REG_64](reg-64.md) (about 150), so small values are not resolved there. Conditions: see the layout notes.

---

[Previous: REG_78](reg-78.md) · [Next: REG_7A](reg-7A.md)
