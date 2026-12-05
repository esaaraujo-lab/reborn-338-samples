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

## Kits

| Kit | Lanes | Status |
|---|---|---|
| [hard-techno / one-shots](samples/hard-techno/one-shots/) | 7 / 11 | LT, MT, HT, RS empty — no tom/rimshot one-shots in the library yet |
