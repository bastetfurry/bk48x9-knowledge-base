# REG_72 — Tone2 / FSK rate word

[Index](../index.md) · [BK4819 address index](index.md) · [TX, tones and FSK](groups.md#tx-tones-and-fsk) · [BK4829 version](../bk4829/reg-72.md) · [Differences](../differences.md)

**Reset:** `0x2854`

| Bits / Mask | Field | Read / Write | Reset (bin / hex) | Summary |
|---|---|---|---|---|
| `15:0`<br>`0xFFFF` | [`TONE2_FREQ`](#field-bk4819-72-0-0) | `rw` / `rw` | `0b0010100001010100`<br>`0x2854` | Tone2 frequency / FSK rate word = rate × 10.32444. |

<a id="field-bk4819-72-0-0"></a>
**Bits 15:0 · `TONE2_FREQ` — Tone2 / FSK rate word**

Same scale as [REG_71](reg-71.md). Tone2 frequency, and the FSK symbol rate (word = rate × 10.32444, e.g. 1200 and 2400 bit/s). FSK rates measured in links between the chips (32-byte NRZ frames, strong signal): 1200 and 2400 bit/s without restriction in both directions; 800, 850, 900 and 1050 bit/s byte-exact with normal RX-finished events (measured with a BK4829 receiving from a BK4819). Below 0x2000 (793.5 bit/s; 300, 450, 600 and 750 bit/s measured) the payload arrives byte-exact, with two limits that are not low-pass settings: a BK4829 receiver gives no RX-finished event ([REG_02&lt;13&gt;](reg-02.md#field-bk4819-02-0-2)) and does not stop at the length, so end the frame by word count (the receiver's own word decides: 0x2000 = 793.5 bit/s and above give the event, 0x1FFF and below do not, whatever the sender's word); and at 300 bit/s a BK4829 sender must keep [REG_59&lt;11&gt;](reg-59.md#field-bk4819-59-0-4) set about 2 ms past [REG_02&lt;15&gt;](reg-02.md#field-bk4819-02-0-0). 450 and 750 bit/s were measured with a BK4829 receiver only; 300 and 600 bit/s in both directions. 4800 bit/s with a low-pass limit (a BK4819 receiver decodes it only with [REG_58&lt;3:1&gt;](reg-58.md#field-bk4819-58-0-5) = 100). 6000 bit/s is a receiver limit: both chips send valid 6000 bit/s frames (an SDR decoded them), but a BK4819 receiver decoded none and a BK4829 receiver only rarely (from a BK4819). The word is 16 bits, so the highest rate is 65535 / 10.32444 = 6347 bit/s; 9600 bit/s does not fit.

---

[Previous: REG_71](reg-71.md) · [Next: REG_73](reg-73.md)
