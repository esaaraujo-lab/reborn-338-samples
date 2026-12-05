# reborn-338-samples

Sample library for [Reborn 338](https://github.com/esaaraujo-lab/Reborn-338) — the
kits that load into the 3-M4T1C sampler, linked straight from the app.

## How the app links it

Each kit lives in its own folder with a `kit.json` manifest (lane, file,
source pack, duration). The app fetches the manifest and the WAVs by raw URL:

- Raw: `https://raw.githubusercontent.com/esaaraujo-lab/reborn-338-samples/main/kits/<kit>/<file>.wav`
- jsDelivr: `https://cdn.jsdelivr.net/gh/esaaraujo-lab/reborn-338-samples@main/kits/<kit>/<file>.wav`

## Kits

| Kit | Lanes | Status |
|---|---|---|
| [kit-inicial-hard-techno](kits/kit-inicial-hard-techno/) | 7 / 11 | LT, MT, HT, RS empty — no tom/rimshot one-shots in the library yet |

## Sources

One-shots sourced from the author's Hard Techno pack library (Riemann
Kollektion, Black Octopus Sound, and others — see each kit's `kit.json` for
the exact pack per sample). The WAV files themselves are added to the repo
only when the author decides to publish them here; until then the manifest
links to the original files on Google Drive.
