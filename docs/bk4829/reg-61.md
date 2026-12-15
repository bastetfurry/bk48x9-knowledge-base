# REG_61 — RSSI in dB (undocumented readout)

[Index](../index.md) · [BK4829 address index](index.md) · [Control and status](groups.md#control-and-status) · [BK4819 version](../bk4819/reg-61.md) · [Differences](../differences.md)

**Reset:** `0x0000`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:8`<br>`0xFF00` | [`CONSTANT15_8`](#field-bk4829-61-1-0) | `zero` / `ignored` | `0b00000000`<br>`0x00` | No function described; reset 0x0000. |
| `7:0`<br>`0x00FF` | [`RSSI_DB`](#field-bk4829-61-1-1) | `status` / `ignored` | `0b00000000`<br>`0x00` | RSSI in 1 dB units. |

<a id="field-bk4829-61-1-0"></a>
**Bits 15:8 · `CONSTANT15_8` — Constant**

The bits always read 0 in the read-back matrix.

<a id="field-bk4829-61-1-1"></a>
**Bits 7:0 · `RSSI_DB` — RSSI in dB**

Equals [REG_67](reg-67.md) / 2 (within the scatter of reads taken at slightly different times, exact at a steady signal): the RSSI in 1 dB units. Some firmware calls it 'SNR'; it is not.

---

[Previous: REG_60](reg-60.md) · [Next: REG_62](reg-62.md)
