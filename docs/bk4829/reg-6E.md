# REG_6E — Undocumented status (BK4829 tone-dependent)

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-6E.md) · [Differences](../differences.md)

**Reset:** `0x0000`

**Notes**

Measured with small tones (about 0.2 kHz deviation); an early run saw [REG_6E&lt;11:8&gt;](reg-6E.md#field-bk4829-6E-1-2) and [REG_6E&lt;7:0&gt;](reg-6E.md#field-bk4829-6E-1-3) change with the tone frequency down to 300 Hz.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:13`<br>`0xE000` | [`STATUS_15_13`](#field-bk4829-6E-1-0) | `status` / `ignored` | `0b000`<br>`0x0` | Undocumented status; 3 with a 3 kHz tone, 1 otherwise. |
| `12`<br>`0x1000` | [`STATUS_12`](#field-bk4829-6E-1-1) | `status` / `ignored` | `0b0`<br>`0x0` | Undocumented status; 1 with no signal and a 3 kHz tone. |
| `11:8`<br>`0x0F00` | [`STATUS_11_8`](#field-bk4829-6E-1-2) | `status` / `ignored` | `0b0000`<br>`0x0` | Tone-dependent status; early run changed with tone frequency. |
| `7:0`<br>`0x00FF` | [`STATUS_7_0`](#field-bk4829-6E-1-3) | `status` / `ignored` | `0b00000000`<br>`0x00` | Undocumented status; about 235 on noise. |

<a id="field-bk4829-6E-1-0"></a>
**Bits 15:13 · `STATUS_15_13` — Undocumented status**

[REG_6E&lt;15:13&gt;](reg-6E.md#field-bk4829-6E-1-0) = 3 with a 3 kHz tone, 1 otherwise.

<a id="field-bk4829-6E-1-1"></a>
**Bits 12 · `STATUS_12` — Undocumented status**

Tone-dependent status, unlike the BK4819: 12 = 1 with no signal (most reads) and with a 3 kHz tone, 0 with a 1 kHz tone at a strong signal, mixed at a weak one.

<a id="field-bk4829-6E-1-2"></a>
**Bits 11:8 · `STATUS_11_8` — Undocumented status**

An early run saw [REG_6E&lt;11:8&gt;](reg-6E.md#field-bk4829-6E-1-2) and [REG_6E&lt;7:0&gt;](reg-6E.md#field-bk4829-6E-1-3) change with the tone frequency down to 300 Hz. Not understood.

<a id="field-bk4829-6E-1-3"></a>
**Bits 7:0 · `STATUS_7_0` — Undocumented status**

[REG_6E&lt;7:0&gt;](reg-6E.md#field-bk4829-6E-1-3) about 235 on noise, 227 at 1 kHz, 244 at 3 kHz.

---

[Previous: REG_6D](reg-6D.md) · [Next: REG_6F](reg-6F.md)
