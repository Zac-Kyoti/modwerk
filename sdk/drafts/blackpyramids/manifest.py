"""BLACKPYRAMIDS -- BLKPYRAMD, a 303-style voice (adapted from Open303, recalibrated on the original circuit) on the
DSP56300 as a track machine, one per DSP core.

Modwerk's port of octabam's blackpyramids-303 (Zac Kyoti). `upstream/` holds the author's files from
Zac-Kyoti/octatrack-kyoti-fw at e525f92, byte for byte (sdk/imports/blackpyramids-e525f92.json): the
declaration `upstream/octabam-modules/blackpyramids-303/manifest.py` (one DRAM unit, bp_runtime.s, re-linked and
compared with the author's own bytes every build; its detours, pokes and the FLEX renderer SymbolRef). Nothing
inside `upstream/` is edited here. This file re-exports that MODULE and changes only what is Modwerk's:

  * the name and key (no product trademark in a module name: Modwerk's guidelines);
  * no dsp_source: the author's manifest names octabam's card-build integrate step (bp_image.py, the voice written
    over SPRING REV's words). Modwerk builds no card firmware; over the base the voice is a packaged engine on the
    per-track source site's hook chain, so the field is dropped as the manifest loads;
  * no UI-loop detour: the author's bp_uitail (the one-per-core net, a jsr at the UI loop's tail 0x40062d1c) is
    the machine's ui_tick over the base (machine-ports.json), so that detour is dropped here;
  * no idle-feed detour: the author's ot_idle_hook (the stock silent renderer 0x400047f0) sends a BLKPYRAMD track
    whose core has not had its tables through ot_render, outside any lease. Over the base a refused lease falls back
    to that renderer, so the signed record reached the stock source before the engine was placed and stopped the
    core's frames (MKI, 30 November 2026). Every record goes through bp_render's lease instead, which the board grants
    only once the engine is enabled on that core, and the tables stream through it;
  * no conflicts: the author's are card-build placements (ANALOG BD, SPRING REV, SYNTH MACHINE, ...). Over the base
    the machine table, the take hooks and the DSP hook chain carry BLKPYRAMD beside each of them.
"""

import dataclasses
import pathlib
import runpy

from remix import schema
from remix.schema import Category, Proof

_HERE = pathlib.Path(__file__).resolve().parent
_UPSTREAM = _HERE / "upstream" / "octabam-modules" / "blackpyramids-303" / "manifest.py"


def _without_dsp_source(**fields):
    fields.pop("dsp_source", None)
    return _MODULE(**fields)


_MODULE = schema.Module
schema.Module = _without_dsp_source
try:
    MODULE = runpy.run_path(str(_UPSTREAM), run_name="remix_manifest_blackpyramids")["MODULE"]
finally:
    schema.Module = _MODULE
MODULE = dataclasses.replace(
    MODULE,
    name="blackpyramids",
    key="BLACKPYRAMIDS",
    doc="BLKPYRAMD: a 303-style voice (adapted from Open303, recalibrated on the original circuit) as a track machine, "
        "one per DSP core, played by the sequencer, the chromatic keys and MIDI.",
    detours=tuple(d for d in MODULE.detours if d.symbol not in ("bp_uitail", "ot_idle_hook")),
    conflicts=(),
    category=Category.MACHINES, author="Zac Kyoti", author_url="https://github.com/Zac-Kyoti",
    proof=Proof.HARDWARE,
    proof_note="the author's MKI: the standalone image of this voice (936 / 932 words), 3 Nov 2026; one per core "
               "and the Part-switch fix in octabam's form, 28 Nov 2026; this Modwerk form over the base not yet")
