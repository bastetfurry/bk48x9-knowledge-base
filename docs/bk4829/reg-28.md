# REG_28 — RX expander (BK4829: noise gate)

[Index](../index.md) · [BK4829 address index](index.md) · [RX audio](groups.md#rx-audio) · [BK4819 version](../bk4819/reg-28.md) · [Differences](../differences.md)

**Reset:** `0x0A00`

**Notes**

The documented fields do not apply. 8 = noise-gate enable; [REG_28&lt;6:0&gt;](reg-28.md#field-bk4829-28-1-3) = gate threshold, about 6 dB per 8 codes (0x68 gates below about 180-290 Hz deviation, 0x7F below 500-1000 Hz); 7 = RX mute (-50 dB); [REG_28&lt;15:9&gt;](reg-28.md#field-bk4829-28-1-0) no effect with a signal. The expander itself is [REG_31&lt;3&gt;](reg-31.md#field-bk4829-31-1-5) with a fixed ratio.

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:9`<br>`0xFE00` | [`NO_EFFECT15_9`](#field-bk4829-28-1-0) | `rw` / `rw` | `0b0000101`<br>`0x05` | No effect with a signal. |
| `8`<br>`0x0100` | [`NOISE_GATE_EN`](#field-bk4829-28-1-1) | `rw` / `rw` | `0b0`<br>`0x0` | Noise-gate enable. |
| `7`<br>`0x0080` | [`NOISE_GATE_MUTE`](#field-bk4829-28-1-2) | `rw` / `rw` | `0b0`<br>`0x0` | RX mute (-50 dB). |
| `6:0`<br>`0x007F` | [`NOISE_GATE_THRESH`](#field-bk4829-28-1-3) | `rw` / `rw` | `0b0000000`<br>`0x00` | Gate threshold, about 6 dB per 8 codes. |

<a id="field-bk4829-28-1-0"></a>
**Bits 15:9 · `NO_EFFECT15_9` — No effect found (RX with a signal)**

[REG_28&lt;15:9&gt;](reg-28.md#field-bk4829-28-1-0) no effect with a signal.

<a id="field-bk4829-28-1-1"></a>
**Bits 8 · `NOISE_GATE_EN` — Noise-gate enable**

8 = noise-gate enable.

<a id="field-bk4829-28-1-2"></a>
**Bits 7 · `NOISE_GATE_MUTE` — Noise-gate RX mute**

7 = RX mute (-50 dB).

<a id="field-bk4829-28-1-3"></a>
**Bits 6:0 · `NOISE_GATE_THRESH` — Noise-gate threshold**

[REG_28&lt;6:0&gt;](reg-28.md#field-bk4829-28-1-3) = gate threshold, about 6 dB per 8 codes (0x68 gates below about 180-290 Hz deviation, 0x7F below 500-1000 Hz).

---

[Previous: REG_27](reg-27.md) · [Next: REG_29](reg-29.md)
