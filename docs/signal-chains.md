# Signal chains

[Index](index.md) · [BK4819 registers](bk4819/index.md) · [BK4829 registers](bk4829/index.md) · [Differences](differences.md)

**BK4819 receive chain** (UV-K5 V1, from the AF tap map; numbers = [REG_47](bk4819/reg-47.md) modes that tap there):

```
RF -> LNA/mixer/PGA (AGC table 10-14, thresholds 49, fix 7E)
   -> IF mixer / NCO (3D; 1D on the BK4829) -> AFC correction (73, 6D)
   -> [taps 4, 5: baseband]
   -> channel filter 43<14:12> (weak signal: 43<11:9>, switch 4B<12>, threshold 4B<11:8>)
   -> RSSI (67), glitch (63), noise (65)  -> squelch (4D, 4E, 4F, 78; result 0C<1>)
   -> FM discriminator -> +6 dB (43<2>) -> DC block
   -> [taps 3, 9, 11, 12: raw, flat]          -> [tap 6: sub-audio low-pass] -> CTCSS/CDCSS detect
   |                                          -> FSK RX low-pass 58<3:1> -> [tap 8] -> slicer
   -> 300 Hz high-pass (2B<10>) -> [tap 13] -> de-emphasis (2B<8>), 3 kHz low-pass (2B<9>)
   -> response stages 54/55, 75 -> expander 28 (enable 31<3>)
   -> gain1 48<11:10>, gain2 48<9:4> -> [level 6F] -> AF attenuator 2F<8:6> -> DAC gain 48<3:0>
   -> [taps 1, 14: final audio] -> speaker
```

On the BK4829 the RX audio attenuator is 2D<12:10> and the RX AF gain 2F<13:9>; 48<11:10> sits in the gain2 branch after the 6F level tap; 28 is a noise gate and 31<3> a fixed expander.

**Transmit chain**:

```
mic -> ADC (mic gain 7D<4:0>, index 4B<4:0>) -> DC filter 7E<5:3>
    -> HPF300 2B<2>, LPF1 2B<1>, pre-emphasis 2B<0>, response 44/45/74
    -> compressor 29 (enable 31<3>), ALC 4B<5>, mic AGC 19<15>
    \
     (+) <- Tone1 (70<15>, gain 70<14:8>, frequency 71, phase reset 31<5>)
      |  <- Tone2 / FSK (70<7>, gain 70<6:0>, rate 72; modem 58/59)
    -> [BK4819: TX gain 2C<11:10>, LF lift 2C<5:2>, attenuator 2F<11:9>]
    -> tone path: 41<6> enable, 41<11> -24 dB (BK4829)
    -> LPF2 43<8:6> -> deviation 40<11:0> (enable 40<12>, x2 in wide 43<5:4>)
    -> FM modulator (DC-coupled) -> PA (36)
```

On the BK4819 the tone generators join the mic before the 2B filters and the 2C/2F gain stages, so their level depends on those fields. On the BK4829 the tone generators bypass 2B<2:0>, 2C and 2F. The order of the 41 bits relative to LPF2 is not known. 47<0> bypasses the mic-path filters on the BK4819 and mutes all TX audio on the BK4829.
