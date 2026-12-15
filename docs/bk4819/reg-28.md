# REG_28 — RX expander (BK4829: noise gate)

[Index](../index.md) · [BK4819 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4829 version](../bk4829/reg-28.md) · [Differences](../differences.md)

**Reset:** `0x6B38`

**Notes**

Expander, active only with [REG_31&lt;3&gt;](reg-31.md#field-bk4819-31-0-5) = 1. [REG_28&lt;15:14&gt;](reg-28.md#field-bk4819-28-0-0) ratio: 00 off, 01 slope 1.7-1.9 dB/dB, 10 2.2-2.9, 11 2.6-3.8 (doc 1:2, 1:3, 1:4); 11 gates the weakest input. [REG_28&lt;13:7&gt;](reg-28.md#field-bk4819-28-0-1) the 0 dB point, [REG_28&lt;6:0&gt;](reg-28.md#field-bk4819-28-0-2) the noise point (Beken doc). With [REG_28](reg-28.md) = 0x6B38 (the power-up value) and [REG_31&lt;3&gt;](reg-31.md#field-bk4819-31-0-5) = 1: -6.7 dB at a mid level, slope about 1.8.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:14`<br>`0xC000` | [`EXPANDER_RATIO`](#field-bk4819-28-0-0) | `rw` / `rw` | `0b01`<br>`0x1` | Expander ratio: 00 off; 01/10/11 slopes. |
| `13:7`<br>`0x3F80` | [`EXPANDER_ZERO_DB`](#field-bk4819-28-0-1) | `rw` / `rw` | `0b1010110`<br>`0x56` | Expander 0 dB point. |
| `6:0`<br>`0x007F` | [`EXPANDER_NOISE_POINT`](#field-bk4819-28-0-2) | `rw` / `rw` | `0b0111000`<br>`0x38` | Expander noise point. |

<a id="field-bk4819-28-0-0"></a>
**Bits 15:14 · `EXPANDER_RATIO` — Expander ratio**

[REG_28&lt;15:14&gt;](reg-28.md#field-bk4819-28-0-0) ratio: 00 off, 01 slope 1.7-1.9 dB/dB, 10 2.2-2.9, 11 2.6-3.8 (doc 1:2, 1:3, 1:4); 11 gates the weakest input.

<a id="field-bk4819-28-0-1"></a>
**Bits 13:7 · `EXPANDER_ZERO_DB` — Expander 0 dB point**

Expander 0 dB point (bits 13:7), documented.

<a id="field-bk4819-28-0-2"></a>
**Bits 6:0 · `EXPANDER_NOISE_POINT` — Expander noise point**

Expander noise point (bits 6:0), documented.

---

[Previous: REG_27](reg-27.md) · [Next: REG_29](reg-29.md)
