# REG_24 — DTMF / SelCall detector control

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-24.md) · [Differences](../differences.md)

**Reset:** `0x8C5E`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`DTMF_BIT15`](#field-bk4819-24-0-0) | `rw` / `rw` | `0b1`<br>`0x1` | Firmware sets it; no BK4819 clearing effect measured. |
| `14:7`<br>`0x7F80` | [`DTMF_THRESHOLD`](#field-bk4819-24-0-1) | `rw` / `rw` | `0b00011000`<br>`0x18` | DTMF detection threshold 0-255; the firmware uses 130 (baseline). |
| `6`<br>`0x0040` | [`DTMF_BIT6`](#field-bk4819-24-0-2) | `rw` / `rw` | `0b1`<br>`0x1` | Undocumented; firmware sets it; effect of clearing not measured. |
| `5`<br>`0x0020` | [`DTMF_ENABLE`](#field-bk4819-24-0-3) | `rw` / `rw` | `0b0`<br>`0x0` | 1 enables the DTMF detector. |
| `4`<br>`0x0010` | `DTMF_MODE` | `rw` / `rw` | `0b1`<br>`0x1` | 1 = DTMF, 0 = SelCall. |
| `3:0`<br>`0x000F` | [`MAX_SYMBOL`](#field-bk4819-24-0-5) | `rw` / `rw` | `0b1110`<br>`0xE` | Highest SelCall symbol; use 15 for DTMF. |

<a id="field-bk4819-24-0-0"></a>
**Bits 15 · `DTMF_BIT15` — Undocumented DTMF control**

Firmware sets it. The clearing effect is measured on the BK4829 only.

<a id="field-bk4819-24-0-1"></a>
**Bits 14:7 · `DTMF_THRESHOLD` — DTMF detection threshold**

0-255; the firmware threshold 130 (baseline) decodes the tone-generator DTMF of another chip with acceptance windows about 60-100 Hz wide.

<a id="field-bk4819-24-0-2"></a>
**Bits 6 · `DTMF_BIT6` — Undocumented DTMF control**

Firmware sets it; effect of clearing not measured.

<a id="field-bk4819-24-0-3"></a>
**Bits 5 · `DTMF_ENABLE` — DTMF / SelCall enable**

1 = detector on.

<a id="field-bk4819-24-0-5"></a>
**Bits 3:0 · `MAX_SYMBOL` — SelCall max symbol**

Highest symbol number for SelCall detection; the firmware sets it to the top code.

---

[Previous: REG_23](reg-23.md) · [Next: REG_25](reg-25.md)
