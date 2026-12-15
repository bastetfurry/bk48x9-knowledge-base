# REG_42 — Undocumented (demodulator, AM)

[Index](../index.md) · [BK4819 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4829 version](../bk4829/reg-42.md) · [Differences](../differences.md)

**Reset:** `0x6B5C`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15`<br>`0x8000` | [`FM_DEMOD_BIT15`](#field-bk4819-42-0-0) | `rw` / `rw` | `0b0`<br>`0x0` | [REG_42&lt;15&gt;](reg-42.md#field-bk4819-42-0-0) = 1 changes the FM demodulator output; keep it 0 in FM. |
| `14:0`<br>`0x7FFF` | [`UNDOCUMENTED14_0`](#field-bk4819-42-0-1) | `rw` / `rw` | `0b110101101011100`<br>`0x6B5C` | No effect in FM RX with a signal; AM not tested. |

<a id="field-bk4819-42-0-0"></a>
**Bits 15 · `FM_DEMOD_BIT15` — FM demodulator control**

[REG_42&lt;15&gt;](reg-42.md#field-bk4819-42-0-0) = 1 changes the FM demodulator output in a way that depends on the receiver's signal history since its last restart (tones from +6 dB to more than 60 dB down, sidebands); keep it 0 in FM. On the BK4829 this bit has no effect in FM.

<a id="field-bk4819-42-0-1"></a>
**Bits 14:0 · `UNDOCUMENTED14_0` — Undocumented (no effect in FM RX)**

No effect in FM RX with a signal; AM not tested. [REG_42&lt;15&gt;](reg-42.md#field-bk4819-42-0-0) is a separate field.

---

[Previous: REG_41](reg-41.md) · [Next: REG_43](reg-43.md)
