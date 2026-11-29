# BlackPyramids: tests

Source: Zac-Kyoti/octatrack-kyoti-fw at `c66cf6f93ce80fbc5c2ec99f209a8ecd7d82937c` (`octabam-modules/blackpyramids-303`,
byte for byte under `upstream/`; `sdk/imports/blackpyramids-ec19918.json`), with Modwerk's wrapper `manifest.py`, its
DSP-source script `bp_source.py` and the machine port in `sdk/machines/octatrack/module-adapters/machine-ports.json`.
Draft version 0.1.0-experimental. Everything below is software, emulator or the author's own evidence; this Modwerk
form has not run on a unit.

## Cross-compatibility (USB sets)

`npm run modules:compat -- --with blackpyramids` (the draft linked into `sdk/octabam/modules/` for the run): before
the machine port, 55 problems (24 stock sites the base's `ot_machines` table owns, 4 base take hooks, 3 declared
conflicts); with it, 0 problems beside the 30 active modules and the base.

`python3 -B -m unittest discover -s sdk/tests -p test_machine_events.py`: 12 tests pass, among them the port's
source binding and its glue assembling (`DRAFTS`), and the registry's PROTECT list with `OT`/1.

Known failure, run by hand with the draft added to the test's module list:
`test_no_kept_code_returns_into_the_middle_of_a_base_site` finds `jmp 0x400788ca` in `bp_runtime`
(`ot_chooser_level`, a replaced seam no site reaches, inside the base's 12-byte `mw_chooser_column` site). The USB
runtime will be built without the replaced seams' bodies; until then BlackPyramids has no USB package.

## Native card build

Modwerk's exporter in the toolchain image (`modwerk-source-tools`, image
`sha256:2c78cdad6a5bd803f2d5f21be5a39736129be4c65a64a29428b78ead011cf9d3`), offline, from a private SDK copy of this
checkout, on the original OS 1.40C (MAIN OS `164f31224bf61181…`):

```sh
python3 -B /app/scripts/export-composition-proofs.py /native/octabam /native/runs/alone --app /app --vendored-sdk \
  --static-stock --modules blackpyramids --menus /native/runs/menus.json \
  --select blackpyramids:true --select blackpyramids:false --cache --verbose --image-dir /native/images
```

The catalogue row was added for the run only (the exporter keeps catalogued ids), and the menus were Analog BD's
(`defaultChoosers`), since the browser builder does not know BlackPyramids yet.

| Selection | Result |
| --- | --- |
| BlackPyramids alone, Keep stock FX2 on | built; image `20a0bd24f3fe6fe9437616e9970ceed591702b20bed642980544255eee91531b` |
| BlackPyramids alone, Keep stock FX2 off | built; image `ab1881f213fff77c7501e0673c78bf9f6d158d670a3b8fb0c674a57785fd76bc` |

Build log: the runtime unit matches the author's build at 0x40a955e0 (39,736 B); payload A: voice 936 words at
P:0x01252 (SPRING REV's), DARK REV's helper moved to P:0x01656 and its three callers retargeted, the source seam
P:0x0039c → jsr P:0x014af; payload B: 932 words at P:0x01012, helper to P:0x01416, seam P:0x001a2 → jsr P:0x0126f.

`npm run module:verify -- blackpyramids` (run with the module listed on a local branch only, with a stub qualification
record, because listing needs hardware evidence; not committed): 166 selections in the coverage set, 28 built natively
and reproduced by the browser builder byte for byte outside the platform writes (BlackPyramids alone with and without
Keep stock FX2 among them), 138 refused on both sides for the same class of reason, 0 mismatches. Its pair table
refuses card builds beside Analog BD, FM Synth, POLY8, Scale Quantizer, Tape Echo and VECTOR, all declared in
`compatibility.conflicts`, and beside every custom DSP effect (no reviewed companion yet).

Test image for the MKI (browser builder, core logger included, BlackPyramids alone, Keep stock FX2 on): MAIN OS
`0b3b06413aa4335bb936b72e36f8ac761da4bd158cbbe137d768ff4a66e908b9`, update file `2b7580c2…` (version MWBP1), built
from this branch's module source at `15c823ee` (local branch bp-hwtest: the module listed, packages from its isolated
build).

## Emulator captures

`scripts/capture-module-ui.py` with ot_emu `21b159be7e918d0cdf211c3a9f8b3966c8ed4a262b29b9fb4c41de10753a14c8` on the
Keep-on image above, MKII panel, empty scratch card, `--key-ms 50`; the plan and hashes are in `media/capture.json`.
SRC SETUP lists BLKPYRAMD as the sixth machine; YES assigns it (the side column shows a 3, SETUP shows WAVE, TUNE,
SLID, GATE and VOL); SRC shows PTCH, CUT, RES, ENV, DEC and ACC with the CUT-RES and DEC-ACC link clips; a double tap
of the track key on that track opens the machine list. Emulator audio: not tested.

## Hardware

This Modwerk form: the MWBP1 image above, flashed on the author's MKI (OS 1.40C), 4 November 2026, Zac Kyoti
(reported): every check passed.

1. Boot; the OS version reads MWBP1.
2. SRC SETUP lists BLKPYRAMD sixth; YES assigns it; the side column shows a 3.
3. SRC: PTCH CUT RES ENV DEC ACC with the CUT-RES and DEC-ACC clips; SETUP: WAVE TUNE SLID GATE VOL.
4. Notes on trigs, PTCH locks, a slide trig gliding without a retrigger, a trigless trig tying, an ACC lock accenting;
   by ear as the standalone 5b7dfb2f.
5. A second BLKPYRAMD on T2 refused; one on T5 accepted, both playing.
6. Track key; CHROMATIC four octaves, FUNC+LEFT/RIGHT 0-3 wrapping, PAGE the 17th note; MIDI notes (velocity above
   100 accented).
7. FLEX and STATIC tracks as stock; CHROMATIC on them keeps octaves 0/1, also right after a BLKPYRAMD track at 2 or 3.
8. FLEX settings back on leaving; WAVE kept across FLEX and back.
9. SPRING REV gone from FX2; PLATE REV and DARK REV as stock on another track.
10. Project save, edits, reload: the saved knobs back; after a power cycle the tracks are still BLKPYRAMD with their
    knobs.
11. A busy pattern (both voices, square WAVE, effects on the other tracks): no crackle or stall.

Not tested: an MKII, the USB form (none yet), and a card build beside other modules. The author's standalone image of the same source (`BLACKPYRAMIDS_303` FINAL
`5b7dfb2f…`, the same 936 / 932-word voice) on the author's MKI, 3 November 2026: every check passed (the author's
report; its checklist is in the upstream reference).

## Over the Modwerk base (in progress)

Card firmware is retired (12 November 2026): this module is listed on its package for the base, tested on a unit.
Nothing below has run on a unit yet.

- The voice's base form (the author's `tools/ot303/base_engine.py`, octatrack-kyoti-fw `ec19918`): one engine for both
  cores, 923 words, no RELOC (its X block is the claim's initial words), the raw-path test on a per-core word (RAWF), its
  exit a long BRA the base writes per core. The author's bench (`host_check.py`, `OT303_BASE=1`): both payloads
  bit-exact against the integer twin (324,368 samples, 43 notes, slides, ties, voice claims), at the card form's cycles a
  sample (saw 450.6 / 450.0, square 590.7 / 590.1).
- `hook_engines.blackpyramids_engine`: assembled with the author's `dsp_xasm.py` at two origins (923 words, 11
  relocations, one exit); each core's own assembly at every proof base, its exit written, equals the placed unit. Claims:
  X $7b04 + 248 words per core (RAWF 1 on core 0, 0 on core 1), Y $7a5 + 2,119 words on both cores.
- `build.py --octabam-machine blackpyramids`: 40,100 bytes of ColdFire, 8 hooks (its machine record and seven take
  records), 23 sites of its own; its render under the board's write lease (one Begin, one End); with the engine an ABI 10
  package of 57,006 bytes against a development twin of the beta base (default USB layout) carrying its trust row.
- `npm run modules:compat -- --with blackpyramids`: one meeting left, Scale Quantizer's `qz_panel_stage` at
  `0x4004fc84` (#1542).
- Known limit: with BlackPyramids' trust row the beta base's USB Audio variant `tracks-post` is 144 bytes over the
  1,310,720 bytes a unit's base takes as a USB update (the default layout fits with about 1.3 KB to spare).

## Performance

All emulator figures, on the MWBP1 MAIN OS (`0b3b0641…`, the image flashed for the hardware report). Not chip timing.

### DSP: the voice

`ot_emu --dsp --sequencer --internal-clock --frames 3000 --dsp-stopwatch <span>` with the voice and a test line poked
into the loaded Part and pattern (notes, ties, slides; T2 on core 1, T6 on core 0), spans `1:1a2:221` and `0:39c:426`
(each core's per-track source seam). Executed instructions per 16-sample frame, the track's worst frame:

| Case | Core 1 | Core 0 |
| --- | ---: | ---: |
| A stock track, the same line | 514 | 520 |
| BlackPyramids, saw (WAVE 0) | 6,594 | 6,608 |
| BlackPyramids, square (WAVE 127) | 8,284 | 8,298 |
| Square, CUT/RES/ENV/ACC/VOL 127, ACC locks on every note | 8,284 | 8,298 |

### DSP: whole cores under load

The load-audit build of ot_emu (our repository's `tools/load_audit`, datasheet cycles, no memory stalls), each core's
four-track loop (`1:17a:333`, `0:372:53e`), 3,000 frames, the first 100 dropped. The stress project below, every track
playing; with BlackPyramids, T1 and T5 square at the knob extremes. Cycles a sample, peak (mean):

| Stack | Image | Core 1 | Core 0 |
| --- | --- | ---: | ---: |
| DJ EQ on every FX1, LO-FI on every FX2 | original OS | 3,562 (3,500) | 3,564 (3,502) |
| the same | MWBP1, no BlackPyramids track | 3,572 (3,510) | 3,575 (3,512) |
| the same | MWBP1, BlackPyramids on T1 and T5 | 4,165 (4,058) | 4,167 (4,060) |
| DJ EQ in FX1 and FX2 of every track | original OS | 3,826 (3,753) | 3,828 (3,755) |
| the same | MWBP1, BlackPyramids on T1 and T5 | 4,429 (4,312) | 4,431 (4,313) |

Budget: 4,535 a sample (72,560 a block). The heaviest stack leaves 104 cycles a sample on core 0. The author's
reference measured the chip at about 1.16 times its emulator cycle table (an earlier build of the voice, its hardware
meter); by that factor the heaviest stack exceeds a core, so a square voice there may crackle. Not measured on a unit.

### ColdFire

The same load-audit runs, every frame-interrupt episode (IPL 5 and above, `OT_ISR_OUT`) after the project load, in
executed instructions (not cycles; cache and wait states not modelled):

| Image, stress project | Longest | Mean |
| --- | ---: | ---: |
| original OS | 42,478 | 11,297 |
| MWBP1, no BlackPyramids track | 43,408 | 11,859 |
| MWBP1, BlackPyramids on T1 and T5 | 54,677 | 13,273 |

`ot_emu --profile` (PC sampled every 64 instructions) over 3,000 frames of the test line, both voices square: 28,067
instructions a frame against 24,096 on the original OS; the emulator's idle share (3,990 instructions a sample) from
62.3 % to 56.0 %.

### Stress

The project: a real 1.40C export (kept local), mutated by `tools/harness/stress_project.py`'s own `mutate_bank`,
`set_project_text`, `set_markers` and loop sample with DJ EQ on every FX1 and LO-FI on every FX2: eight tracks, three
active LFOs per track, 15 locked slots on every step of A01-A04 (1,024 trigs, 21,120 locks); then T1 and T5 signed
BLKPYRAMD in every Part with WAVE, CUT, RES, ENV, ACC and VOL at 127. `ot_emu --dsp --sequencer --internal-clock
--frames 90000` (32.65 s), once with each core's source span on the stopwatch: both ended REACHED, 0 of 69,120,000
DSP read-back words late, the voice's span at most 8,472 (core 1) and 8,453 (core 0) instructions a frame. Only A01
played (16 dense steps).

`npm run perf:audit -- check sdk/drafts/blackpyramids/evidence/performance.json`:

```
✓ record          dsp record for blackpyramids@0.1.0-experimental
✓ cycles          1 x 530 = 530 of 3120 per sample per core (17%), measured 530 per instance
· stock benchmark 530 vs SPRING REV (the voice takes its program space) 257.5 (2.06x); the dearest stock effect is 293.375; justified in the record
✓ stress          whole image under ot_emu: eight tracks, 3 LFOs and 15 locked slots, 32.65 s, no late read-back, no hang
```

The author's host model (`host_check.py`, DSP cycles a sample): saw 451 average and 489 worst frame, square 591 and 636.

### Memory

DSP P: 936 words (core 0) and 932 (core 1) over SPRING REV's 1,063, DARK REV's 35-word helper moved to SPRING's end.
X: SPRING REV's five records (716 words a core) rewritten with the voice's data, and 248 working words `X:$7b04-$7bfb`
a core. Y: 2,119 words `$7a5-$feb` a core. ColdFire: a 39,736-byte runtime in DRAM, inside the DRAM runtime arena a set
reserves once (10,487,808 bytes) for all its DRAM modules.
