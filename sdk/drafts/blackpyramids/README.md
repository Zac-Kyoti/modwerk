# BlackPyramids

## Overview

BlackPyramids is a monophonic 303-style bass voice for the Octatrack, shown on the unit as **BLKPYRAMD**. A saw-to-square oscillator runs into a resonant 24 dB filter with its envelope, accent and slide. The voice runs on the DSP in 24-bit fixed point, with the filter oversampled four times, and is adapted from Robin Schmidt's Open303, recalibrated by its author against the original circuit. It is a track machine: one on T1-T4 and one on T5-T8, before the track's AMP, FX1 and FX2.

A trig plays a note with the knobs of its step: lock PTCH for a melody and ACC for an accent. A slide trig glides from the previous note without a retrigger, and trigless trigs or locks right after a note tie it. The chromatic keys (four octaves of absolute notes, PAGE the 17th), MIDI notes and the track key play it live.

## Controls

| Page | Knob | Range and default |
| --- | --- | --- |
| SRC | PTCH | C0-C8, one semitone a value, shown as note names; default C3 (36). FUNC + turn steps a whole octave every three detents and keeps the note. |
| SRC | CUT | 0-100 covers the original circuit's cutoff range evenly in octaves, 101-127 one octave further; default 44. |
| SRC | RES | Every step adds the same amount; above CUT 100 its top is eased; default 64. |
| SRC | ENV | Filter envelope amount; default 32. |
| SRC | DEC | Filter envelope decay, 50 ms-2 s; default 72 (about 400 ms). |
| SRC | ACC | Accent scale: an accented step plays its ACC lock times ACC / 127; default 100. MIDI notes above velocity 100 are accented. |
| SETUP | WAVE | Saw (0) to square (127), a continuous blend at equal loudness; default 0. |
| SETUP | TUNE | A4 = 400-480 Hz; default 64 (440 Hz). |
| SETUP | SLID | Slide time, 0-198 ms; default 73. |
| SETUP | GATE | Note length, (GATE + 1) / 128 of a step; default 74. |
| SETUP | VOL | 0 off, 1-64 clean, 65-127 driven into a soft clip; default 99. |

AMP, FX1, FX2, the three LFOs (PTCH to ACC are LFO destinations), scenes, trig conditions and micro-timing work as on any track. Every SRC knob can be locked per step.

## Usage

Hold FUNC and press SRC, move DOWN to BLKPYRAMD and press YES. On a BLKPYRAMD track a double tap of the track key opens the machine list; choosing another machine puts the track's FLEX settings back, and coming back restores the voice's own knobs. In CHROMATIC mode FUNC + LEFT / RIGHT steps the octave 0-3 on a BLKPYRAMD track; SLOTS and SLICES have nothing to play there and their LEDs stay dark.

### Play a slide line

1. In a disposable project, select track 1, hold FUNC and press SRC, move DOWN to BLKPYRAMD and press YES. Press SRC for PTCH, CUT, RES, ENV, DEC and ACC.
2. Place trigs on 1, 5, 9 and 13. Hold trig 5 and turn PTCH to lock a higher note; make trig 9 a slide trig and lock another note on it. Press PLAY and turn CUT and RES while it plays.
3. Hold trig 13 and turn ACC to lock an accent. Press STOP to end the notes; double-tap the track key and choose FLEX to leave BLKPYRAMD and get the track's FLEX settings back.

## Compatibility and limitations

OS 1.40C. This Modwerk form is a draft: a package for the Modwerk base, installed over USB or from the card's module file. It has not run on a unit yet. Its earlier card build, BlackPyramids alone, passed every check on the author's MKI on 4 November 2026 (pages, notes, slides, accents, live play, other tracks, save, reload and power cycle).

- One voice per DSP core: one BlackPyramids track among T1-T4 and one among T5-T8; a second pick on the same half is refused.
- With Scale Quantizer installed, set FOLLOW to OFF for every BLKPYRAMD track (PROJ > CONTROL > SEQUENCER: TRACK, then FOLLOW). Quantizer snaps the pitch a trig plays as a sample's pitch, and a BLKPYRAMD track's PTCH is a note number, so with FOLLOW on and a scale chosen its notes would come out wrong. Knob turns, PTCH locks and the chromatic keys on a BLKPYRAMD track are kept from Quantizer either way. Until Scale Quantizer 0.1.5, the two cannot be installed together (they patch the same chromatic-key site; #1542).
- Its voice takes 2,119 Y and 248 X words on each DSP core, and its engine about 530 DSP instructions a sample on the core of a playing BLKPYRAMD track.
- The track is stored as FLEX with a signature in NEIGHBOR bytes stock never uses, so a stock OS opens the project with the track as FLEX.
- Heaviest load: a square-wave voice under DJ EQ in both FX slots of all eight tracks leaves 2 % of a DSP core in the emulator and may crackle on the chip; a lighter stack or the saw fits.
- Its ColdFire code runs from the DRAM runtime arena, which a set reserves once (about 10 MB of RAM) for all its DRAM modules.

## Tests and measurements

[TESTING.md](TESTING.md) records the commands, the source revision and every result: the native card build, module:verify, the emulator captures, the hardware report and the measurements; [CPU.md](CPU.md) sums up the cost. In the emulator one voice runs at most 530 instructions a sample (square wave), about twice SPRING REV; under DJ EQ in both FX slots of every track a square voice leaves 2 % of its core, which may not be enough on the chip. A 32.65 s stress run (eight tracks, three LFOs and 15 locks each) had no late DSP read-back.

## Authorship and licences

Zac Kyoti: the voice's DSP code, its calibration and voicing, the ColdFire machine, sequencer and live-play code, and its hardware testing. Adapted from Open303 by Robin Schmidt (MIT, Copyright (c) 2009 Robin Schmidt): its filter, oscillator and envelope algorithms. The machine registration follows repeat98's Analog BD (MIT). Modwerk contributors: the port onto the Modwerk builder and base, documentation, thumbnail and captures. Full terms in [LICENSE](LICENSE); exact pins and file hashes in `../../imports/blackpyramids-ec19918.json`. No stock firmware, extracted code or tables, built image or card is distributed here.

## Screens and audio

Real LCD captures from the headless emulator, in monochrome, of a native card build of this draft with BlackPyramids alone; their image, emulator, panel plan and PNG hashes are in [media/capture.json](media/capture.json). They show where the machine is and its pages, not audio or hardware behaviour.

![SRC SETUP with BLKPYRAMD assigned](media/ot-setup.png)
![The SRC page](media/ot-src.png)
![The machine list](media/ot-machine-list.png)
