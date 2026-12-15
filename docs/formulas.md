# Formulas and units

[Index](index.md) · [BK4819 registers](bk4819/index.md) · [BK4829 registers](bk4829/index.md) · [Differences](differences.md)

| Quantity | Formula |
|---|---|
| RF frequency (38/39) | value = f / 10 Hz |
| Tone1 / Tone2 / FSK rate (71, 72) | value = f × 10.32444 (0.0969 Hz/LSB) |
| CTCSS (07) | value = f × 20.64888 |
| IF / NCO (BK4819 3D, BK4829 1D) | b = <15:13>, n = <12:0>; f_s = 26 MHz / 1024; IF_b = 26 MHz / (512 (b + 5)) for b ≥ 1, b = 0 zero IF; passband shift = f_s n / 8192 − IF_b (×2 in wide mode) |
| TX deviation (40<11:0>) | dev = k × 2^((E + 4) mod 16) × (1 + M / 256), E = <11:8>, M = <7:0>; k depends on the input level and board |
| RSSI (67) | 0.5 dB per count; dBm ≈ value / 2 − 160 (doc, not checked) |
| AFC value (6D) | BK4819 1.405 Hz/count; BK4829 0.4207 Hz/count; halved in wide mode |
| RX demod level (6F<7:0>) | BK4819 1.00 count/dB; BK4829 2.0 counts/dB |
| RSSI corrections (7B) | three 5-bit fields <15:11>, <10:6>, <5:1>, about 1 dB per LSB |
| RSSI readout offset (7D<15:12>) | −16 dB per step, modulo 16 |
| Mic sensitivity (7D<4:0>) | 0.5 dB per step |
| RX gain2 (48<9:4>) | 0.5 dB per code (BK4829 about 0.43) |
| RX AF attenuator | BK4819 2F<8:6> 6 dB/step; BK4829 2D<12:10> about 5.5 dB/step |
| TX gain / attenuator (BK4819) | 2C<11:10> 12 dB/step; 2F<11:9> 6 dB/step |
| RX 3 kHz response (75) | H(z) = 1 / (1 + a1 z⁻¹ + a2 z⁻²), a1 = <15:8>, a2 = <7:0>, signed / 64, f_s = 25.39 kHz |
| DTMF coefficient (09) | round(128 cos(2π f / f_s)), signed byte, f_s ≈ 8.45 kHz |
| FSK CRC (5C<6>) | CRC-16/CCITT-FALSE (poly 1021, init FFFF, no reflection), over the payload, high byte first |
