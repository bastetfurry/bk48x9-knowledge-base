# AF output select

[Index](index.md) · [BK4819 registers](bk4819/index.md) · [BK4829 registers](bk4829/index.md) · [Differences](differences.md)

AF output select is controlled by [REG_47&lt;11:8&gt;](bk4819/reg-47.md#field-bk4819-47-0-4). The table shows what the AF output (the speaker DAC) carries per mode. RX levels are dB relative to mode 1 at 400 Hz / 2.5 kHz, with tones received from another radio. "Silent" means at the noise floor in the states tried.

| Mode | Beken doc | BK4819 RX (UV-K5 V1) | BK4819 RX (RT-890) | BK4829 RX | BK4829 TX (speaker) | BK4819 TX (speaker) |
|---|---|---|---|---|---|---|
| 0 | mute | silent | — | silent | silent | silent |
| 1 | FM | normal FM audio (firmware default) | FM | FM (default) | sidetone (Tone1; Tone2 only with Tone1 on) | sidetone: mic and Tone1 |
| 2 | tone | silent (no tone set) | — | silent | Tone1 | Tone1 -2.5 dB, mic -32 dB |
| 3 | beep | raw discriminator: flat, no de-emphasis (-9.6 / +4.2) | discriminator bypass, 5.3 dB below FM | bypasses gain2 and de-emphasis: +16 / +21 | summed tone path | mic +0.7, Tone1 -2.5 dB |
| 4 | baseband 1 | baseband after the IF mixer (a carrier shows as a line at its offset) | broadband, not demodulated | unstable | silent | mic +1.5, no Tone1 |
| 5 | baseband 2 | as 4 | as 4 | unstable | summed tone path | mic +0.7, Tone1 0 dB |
| 6 | CTCSS out | sub-audio low-pass branch | sub-audio low-pass branch | -16 to -28 dB | CTCSS | silent (no CTCSS set) |
| 7 | AM | silent in FM | — | -13 to -17 dB | CTCSS | silent |
| 8 | FSK out | NRZ FSK slicer input (only with the FSK receiver on) | FSK demodulator input | silent | FSK | silent (modem off) |
| 9 | bypass | as 3, +4 dB | as 3 | +9 / +14 (as 11, 12) | summed tone path | +1.2 / +1.2 |
| 10 | — | silent | silent | silent | **Tone2** | silent (Tone2 off) |
| 11, 12 | — | as 3 | as 3 | as 9 | 11 silent, 12 summed tone path | about as 1 |
| 13 | — | after the 300 Hz high-pass, before the de-emphasis (-4.2 / +10.0) | 3.6 dB below FM | unstable | summed tone path | +3 dB |
| 14 | — | as 1 | as 1 | silent | summed tone path | as 1 |
| 15 | — | silent | silent | unstable | summed tone path | silent |
