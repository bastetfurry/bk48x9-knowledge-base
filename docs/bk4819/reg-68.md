# REG_68 — CTCSS scan result

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-68.md) · [Differences](../differences.md)

**Reset:** `0x8678`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`SCAN_IND`](#field-bk4819-68-0-0) | `status` / `ignored` | `0b1`<br>`0x1` | 0 = a sub-audio tone frequency is measured in [REG_68&lt;12:0&gt;](reg-68.md#field-bk4819-68-0-2); 1 = no tone measured. |
| `14:13`<br>`0x6000` | [`CONSTANT14_13`](#field-bk4819-68-0-1) | `zero` / `ignored` | `0b00`<br>`0x0` | No function described; reset 0x8678. |
| `12:0`<br>`0x1FFF` | [`CTCSS_WORD_RX`](#field-bk4819-68-0-2) | `status` / `ignored` | `0b0011001111000`<br>`0x0678` | Received CTCSS frequency word (f × 20.64888). |

<a id="field-bk4819-68-0-0"></a>
**Bits 15 · `SCAN_IND` — Scan indicator**

0 whenever any low tone is received, whatever [REG_07](reg-07.md) and [REG_51](reg-51.md) are set to: 55, 67, 88.5 and 134.4 Hz all read 0 with bits 12:0 giving the tone (within 0.3 Hz). 1 when no tone is present, e.g. a CDCSS signal (always 1). With a bare carrier it alternates: about half the reads are 1, the rest 0 with 50 or 100 Hz in [REG_68&lt;12:0&gt;](reg-68.md#field-bk4819-68-0-2) (probably hum on the sender's carrier), so the earlier chip difference with a bare carrier depends on the sender, not the chip. Same on both chips. Measured between a UV-K5 V1 (BK4819) and a UV-K1 (BK4829), each receiving the other at a strong signal, 3 rounds in different orders.

<a id="field-bk4819-68-0-1"></a>
**Bits 14:13 · `CONSTANT14_13` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4819-68-0-2"></a>
**Bits 12:0 · `CTCSS_WORD_RX` — Received CTCSS word**

[REG_68&lt;12:0&gt;](reg-68.md#field-bk4819-68-0-2) reads the frequency word of the CTCSS tone being received (f × 20.64888: an 88.5 Hz tone read 88.0-88.8 Hz); with no tone it keeps an older value. Valid when bit 15 = 0; it measures any tone, not only the one set in [REG_07](reg-07.md).

---

[Previous: REG_67](reg-67.md) · [Next: REG_69](reg-69.md)
