# reborn-338-samples

Sample library for [Reborn 338](https://github.com/esaaraujo-lab/Reborn-338) — the
sounds that load into the 3-M4T1C sampler and the pattern tools, linked
straight from the app.

## Layout — by style and by type, never by pack

```
samples/
  <style>/            e.g. hard-techno
    one-shots/        BD, SD, hats, claps… (one WAV per lane)
    loops/            audio loops
    synths/           synth loops / synth one-shots
    midi/             .mid files (same loops as MIDI, for patterns)
```

No pack names anywhere — folders and files are named by style and type only.
File names are cleaned from the originals (pack prefix and generic words
removed, key/BPM kept when the original had it, e.g. `kick-01.wav`,
`snare-vresh.wav`, `bass-loop-150bpm-8.wav`).

## Contents — hard-techno (2026-12-05)

| Type | Files | Size |
|---|---|---|
| one-shots | 2,075 | ~640 MB |
| loops | 116 | ~190 MB |
| midi | 1,514 | 0.6 MB |
| **Total** | **3,705** | **~830 MB** |

- **one-shots**: starter kit (7 lanes) + curated drums from the library —
  kicks (744), snares (270), claps (299), hats (193), rides (86),
  toms (122), rimshots (19), percussion (157), plus bass / synth /
  screech / stab / fx shots. **Toms and rimshots are in the repo now** —
  the sampler's LT/MT/HT/RS lanes can be filled.
- **loops**: 13 synth loops wet+dry (160 BPM, key/mode in the manifest) +
  90 more loops spread across synth / bass / drum / kick / perc / vocal /
  lead loops.
- **midi**: all 1,501 MIDIs from the library + the 13 Purgatory synth-loop
  MIDIs (paired to the loops by key/mode, not by number).

## The master index — no app deploy needed

`index.json` at the repo root lists every folder and file by itself
(style → type → file, with direct URL, size and duration). The Reborn app
fetches it at runtime:

```
https://raw.githubusercontent.com/esaaraujo-lab/reborn-338-samples/main/index.json
```

**To add samples:** drop the files in `samples/<style>/<type>/`, run
`python3 scripts/build_index.py`, commit and push. The app sees the new
folders on its next fetch — no new Reborn deploy. (A GitHub Action also
regenerates `index.json` on every push, so a forgotten re-run is fixed
automatically.)

## What was left out — and why

The full "Hard Techno" library on Google Drive is **32,090 files / 39.68 GB**
(1,950 folders, inventoried 2026-12-05 — see `inventory.json` in the
author's workspace, not in this repo). GitHub repos should stay under ~1 GB,
so this repo holds a curated slice, in this priority order: one-shots first,
then loops, then MIDIs. Left out (still on Drive, nothing deleted):

- **Remaining one-shots** (~8,100 files): kicks, snares, claps, hats and
  percussion beyond the caps above — the caps take an even spread across
  packs, so every pack is represented.
- **Remaining loops** (~8,500 files): the loop pool is ~17 GB; only 90
  more loops fit after the one-shots.
- **Vocal shots / vocal words / DMVT words** (~500 files): skipped this
  round for budget; same for most **preset renders** (379 files / 428 MB —
  rendered synth one-shots) — the `synths/` folder is empty for now.
- **Dry variants of loops** (379 files / 822 MB): only the wet versions
  were uploaded (except the 13 Purgatory loops, which have wet+dry).
- **Stems** (252 files / 1.6 GB): full song parts, not one-shots or loops.
- **Celtic / world-folk folder** (96 files / 177 MB): not hard techno.
- **Previews, templates, tutorials, presets, docs** (3,856 files): not
  samples.
- **macOS `._` files** (322) and **1 empty file**: metadata / broken files.
- **Duplicates** (same name + size in more than one pack): kept once.

<!-- kits:start -->
## 707 kit library — harmonic kits on the Camelot wheel

`kits/` holds **96 complete RBR 707 kits** (Techno 6, Hard Techno 6, Schranz 6, Hardgroove 6, Acid 6, House 6, Electro 6, Drum and Bass 6, Deep House 6, Tech House 6, Minimal 6, Trance 6, Breakbeat 6, Jungle 6, Industrial 6, Hardcore 6), each with
11 lanes (BD SD LT MT HT RS CP CH OH CC RC) plus alt sounds (BD2 SD2 RS2 CP2)
as pure AIFF 16-bit stereo 44.1 kHz, generated from the one-shot pool above by
`tools/707-kits/build_library.py` in the Reborn 338 repo.

Every kit is declared in the **Camelot wheel** (the circle-of-fifths
adaptation used by Mixed In Key / Rekordbox / Serato / Traktor / VirtualDJ:
8A = A minor, 8B = C major) and distributed over the whole wheel
(1A×6, 1B×2, 2A×6, 2B×2, 3A×6, 3B×2, 4A×6, 4B×2, 5A×6, 5B×2, 6A×6, 6B×2, 7A×6, 7B×2, 8A×6, 8B×2, 9A×6, 9B×2, 10A×6, 10B×2, 11A×6, 11B×2, 12A×6, 12B×2 — minor keys predominate, as techno/hard/DnB live there).
The kit root is the tonic of its Camelot key: the kick is tuned to the root,
toms to the octave/third/fifth above it, and snare/rim/clap bodies to
compatible degrees — same key, ±1 on the wheel, or relative major/minor — so
the kit sounds harmonic with a 303 line in that key. Each sample was analyzed
individually (fundamental, nearest note, deviation in cents, periodicity
confidence; hats/cymbals are inharmonic and record `null` plus centroid) and
fine-tuned by resampling when within ~120 cents of its target.

The app fetches the kit index at runtime — no app deploy needed:

```
https://raw.githubusercontent.com/esaaraujo-lab/reborn-338-samples/main/kits/index.json
```

`kits/index.json` records per kit: id, name (style + Camelot, e.g.
"Hard Techno 8A 01"), style, bpm, camelot, root note/Hz; and per lane: file,
sha256, size, note, Hz, cents, camelot, tune_cents applied, centroid,
confidence, source, credit and license. `kits/analysis.json` is the full
sample-by-sample analysis cache the kits were built from.
<!-- kits:end -->
