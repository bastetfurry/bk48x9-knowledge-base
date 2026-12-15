# Registers to leave alone

[Index](index.md) · [BK4819 registers](bk4819/index.md) · [BK4829 registers](bk4829/index.md) · [Differences](differences.md)

- **[REG_37](bk4819/reg-37.md)** (LDOs, references): not tested on purpose; wrong values can stop the chip.
- **[REG_47&lt;0&gt;](bk4819/reg-47.md#field-bk4819-47-0-9) on the BK4829**: mutes all TX audio.
- **[REG_30](bk4819/reg-30.md), 36, 38/39** change the link, PA and frequency: write them only as part of a known sequence.
- **[REG_31&lt;5&gt;](bk4819/reg-31.md#field-bk4819-31-0-3)** resets the DSP in RX; in TX it resets the Tone1 phase (useful, but not in RX).
