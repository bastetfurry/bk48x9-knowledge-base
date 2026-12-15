# REG_36 — PA bias and gain

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-36.md) · [Differences](../differences.md)

**Reset:** `0x003F`

**Notes**

PA_BIAS, PACTL_EN, PA_GAIN1, PA_GAIN2: [REG_36&lt;15:8&gt;](reg-36.md#field-bk4819-36-0-0) PA bias DAC (0-3.2 V), [REG_36&lt;7&gt;](reg-36.md#field-bk4819-36-0-1) PACTL output enable, [REG_36&lt;5:3&gt;](reg-36.md#field-bk4819-36-0-3) gain1, [REG_36&lt;2:0&gt;](reg-36.md#field-bk4819-36-0-4) gain2 (7 = max).

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`PA_BIAS`](#field-bk4819-36-0-0) | `rw` / `rw` | `0b00000000`<br>`0x00` | PA bias DAC (0-3.2 V); PACTL or gain1 = 0 gives no carrier. |
| `7`<br>`0x0080` | [`PACTL_EN`](#field-bk4819-36-0-1) | `rw` / `rw` | `0b0`<br>`0x0` | PACTL output enable. |
| `6`<br>`0x0040` | [`RESERVED6`](#field-bk4819-36-0-2) | `none` / `none` | `0b0`<br>`0x0` | No function described; reset 0x003F; no matrix access. |
| `5:3`<br>`0x0038` | [`PA_GAIN1`](#field-bk4819-36-0-3) | `rw` / `rw` | `0b111`<br>`0x7` | PA gain 1; fine steps below LOW power. |
| `2:0`<br>`0x0007` | [`PA_GAIN2`](#field-bk4819-36-0-4) | `rw` / `rw` | `0b111`<br>`0x7` | PA gain 2; large steps below LOW power. |

<a id="field-bk4819-36-0-0"></a>
**Bits 15:8 · `PA_BIAS` — PA bias DAC**

PACTL = 0 or gain1 = 0: no carrier. Below LOW power (bias 1): gain2 sets the output in large steps, gain1 in smaller ones. On the UV-K5 V1 the output falls steeply below bias 0x0E (0x0C about -30 dB). Conditions: see the layout notes.

<a id="field-bk4819-36-0-1"></a>
**Bits 7 · `PACTL_EN` — PACTL output enable**

PACTL = 0 or gain1 = 0: no carrier. Conditions: see the layout notes.

<a id="field-bk4819-36-0-2"></a>
**Bits 6 · `RESERVED6` — Reserved**

The read-back matrix does not list this register.

<a id="field-bk4819-36-0-3"></a>
**Bits 5:3 · `PA_GAIN1` — PA gain 1**

Below LOW power (bias 1): gain2 sets the output in large steps, gain1 in smaller ones. Conditions: see the layout notes.

<a id="field-bk4819-36-0-4"></a>
**Bits 2:0 · `PA_GAIN2` — PA gain 2**

Below LOW power (bias 1): gain2 sets the output in large steps, gain1 in smaller ones. Conditions: see the layout notes.

---

[Previous: REG_35](reg-35.md) · [Next: REG_37](reg-37.md)
