# REG_07 — CTCSS/CDCSS frequency word

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-07.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

Measured between a UV-K5 V1 (BK4819) and a UV-K1 (BK4829), each receiving the other at a strong signal, 3 rounds in different orders.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`CTC_SELECT`](#field-bk4819-07-0-0) | `zero` / `port` | `0b000`<br>`0x0` | Selects the word written: 0 = CTC1, 1 = CTC2 (tail tone), 2 = CDCSS bit rate; each is kept separately. |
| `12:0`<br>`0x1FFF` | [`CTC_WORD`](#field-bk4819-07-0-1) | `zero` / `port` | `0b0000000000000`<br>`0x0000` | CTC1 / CDCSS rate: f × 20.64888; CTC2: 25391 / f (26 MHz crystal). |

<a id="field-bk4819-07-0-0"></a>
**Bits 15:13 · `CTC_SELECT` — Sub-audio word select**

Write-only (reads 0). 0 = CTC1 word, 1 = CTC2 word, 2 = CDCSS bit-rate word; each selection keeps its own value, so CTC1 and CTC2 can be set one after the other and both stay active. For CDCSS, writing the 134.4 Hz rate word with 0 or with 2 made no observable difference in TX or RX (D023N sent and detected either way). Conditions: see the layout notes.

<a id="field-bk4819-07-0-1"></a>
**Bits 12:0 · `CTC_WORD` — Sub-audio frequency word**

Write-only. With select 0 (CTC1): f × 20.64888, the CTCSS tone for TX and for detection ([REG_0C&lt;10&gt;](reg-0C.md#field-bk4819-0C-0-4)). With select 1 (CTC2): 25391 / f, a second detector for a low tail tone ([REG_0C&lt;11&gt;](reg-0C.md#field-bk4819-0C-0-3)): CTC2 = 55 Hz flags a 55 Hz tone and not 67 Hz, CTC2 = 67 Hz flags 67 Hz and not 55 Hz; 88.5 Hz never sets it. CTC2 also works in CDCSS mode. With select 2: the CDCSS bit rate, f × 20.64888 (0x0AD7 = 134.4 Hz). Conditions: see the layout notes.

---

[Previous: REG_06](reg-06.md) · [Next: REG_08](reg-08.md)
