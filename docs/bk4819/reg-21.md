# REG_21 — Undocumented (RX setup)

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-21.md) · [Differences](../differences.md)

**Reset:** `0x06D8`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`UNDOCUMENTED15_0`](#field-bk4819-21-0-0) | `rw` / `rw` | `0b0000011011011000`<br>`0x06D8` | Undocumented; the firmware writes it in its DTMF setup. All bits hold writes; no effect on audio, RSSI, noise, raw taps or FSK reception. DTMF not tested. |

<a id="field-bk4819-21-0-0"></a>
**Bits 15:0 · `UNDOCUMENTED15_0` — Undocumented (no effect in RX; DTMF untested)**

All bits hold writes; the firmware writes it in its DTMF setup. No effect of any value on audio, RSSI, noise, raw taps or FSK reception. DTMF send and detect were not tested with other values.

---

[Previous: REG_20](reg-20.md) · [Next: REG_22](reg-22.md)
