# REG_21 — Undocumented (RX setup)

[Index](../index.md) · [BK4829 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4819 version](../bk4819/reg-21.md) · [Differences](../differences.md)

**Reset:** `0x06D8`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`UNDOCUMENTED15_0`](#field-bk4829-21-1-0) | `rw` / `rw` | `0b0000011011011000`<br>`0x06D8` | Undocumented; the firmware writes it in its DTMF setup. All bits hold writes; no effect of any single bit or nibble with a signal, RX or TX. DTMF not tested. |

<a id="field-bk4829-21-1-0"></a>
**Bits 15:0 · `UNDOCUMENTED15_0` — Undocumented (no effect in RX or TX; DTMF untested)**

All bits hold writes; the firmware writes it in its DTMF setup. No effect of any single bit or nibble with a signal, RX or TX. DTMF send and detect were not tested with other values.

---

[Previous: REG_20](reg-20.md) · [Next: REG_22](reg-22.md)
