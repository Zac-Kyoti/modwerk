# BlackPyramids: CPU and DSP cost

Emulator figures on the card image flashed for the hardware report (MWBP1); not chip timing. Commands and every run are
in [TESTING.md](TESTING.md#performance).

- **DSP, one voice:** 530 executed instructions a sample at most (square wave; the saw 413), about twice SPRING REV's
  worst (257.5), whose program space it takes. At most one voice a core.
- **Whole core under load:** with DJ EQ in both FX slots of all eight tracks and every track playing, a square voice
  brings a core to 4,431 datasheet cycles a sample of 4,535 (3,828 without it). The author's chip factor (about x1.16)
  puts that stack over a core on the unit: it may crackle there. Any lighter stack, or the saw, leaves room.
- **ColdFire:** two voices add about 2,000 instructions to the average frame interrupt (11,297 to 13,273) and 12,199
  to its longest (42,478 to 54,677).
- **Stress:** 32.65 s of eight tracks with three LFOs and 15 locks each, both voices at their dearest: no late DSP
  read-back, no hang.
