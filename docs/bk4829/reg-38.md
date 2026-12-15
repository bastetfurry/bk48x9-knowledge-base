# REG_38 — RF frequency, low 16 bits

[Index](../index.md) · [BK4829 address index](index.md) · [Power and front end](groups.md#power-and-front-end) · [BK4819 version](../bk4819/reg-38.md) · [Differences](../differences.md)

**Reset:** `0x3A98`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`RF_FREQ_LOW`](#field-bk4829-38-1-0) | `rw` / `rw` | `0b0011101010011000`<br>`0x3A98` | RF frequency, low word; RSSI retune proxy, not absolute frequency/SDR: +1250 counts lowered the fixed-tone read-back (301-302 to 209, restore 301, 3/3). |

<a id="field-bk4829-38-1-0"></a>
**Bits 15:0 · `RF_FREQ_LOW` — RF frequency, low word**

Measured on a UV-K1 in RX at 144.925 MHz with a 1 kHz tone (RSSI 301-302). Writing [REG_38](reg-38.md) = 0x2836 (+0x4E2), then [REG_30](reg-30.md) = 0x0200 and [REG_30](reg-30.md) = 0xBFF1, dropped the RSSI read-back to 209 (0xD1); restoring [REG_38](reg-38.md) = 0x2354 with the same restart returned it to 301, 3/3 (an RSSI retune proxy, not an SDR measurement). The set and restore blocks differ only in [REG_38](reg-38.md), so the change is attributable to the low word. The change took effect after the [REG_30](reg-30.md) restart sequence; a write without the restart was not exercised. If the documented 10 Hz unit holds the step is +12.5 kHz, but neither the absolute frequency nor the unit was measured with an SDR; [REG_39](reg-39.md) and TX were untested.

---

[Previous: REG_37](reg-37.md) · [Next: REG_39](reg-39.md)
