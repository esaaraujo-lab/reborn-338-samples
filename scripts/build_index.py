#!/usr/bin/env python3
"""Build index.json — the master list of every sample in this repo.

Scans samples/<style>/<type>/ and writes index.json at the repo root.
The Reborn 338 app fetches index.json at runtime, so adding new folders
or files only needs this script re-run + commit — never a new app deploy.

Usage: python3 scripts/build_index.py
"""
import json
import wave
from datetime import datetime, timezone
from pathlib import Path

REPO = "esaaraujo-lab/reborn-338-samples"
BRANCH = "main"
ROOT = Path(__file__).resolve().parent.parent
SAMPLES = ROOT / "samples"

AUDIO_EXTS = {".wav", ".mp3", ".flac", ".ogg", ".aif", ".aiff"}
MIDI_EXTS = {".mid", ".midi"}


def wav_duration(path: Path):
    try:
        with wave.open(str(path), "rb") as w:
            return round(w.getnframes() / w.getframerate(), 2)
    except Exception:
        return None


def main():
    styles = {}
    for style_dir in sorted(p for p in SAMPLES.iterdir() if p.is_dir()):
        style = {}
        for type_dir in sorted(p for p in style_dir.iterdir() if p.is_dir()):
            # Optional per-type manifest (e.g. kit.json) with extra metadata.
            meta = {}
            for mf in ("kit.json", "manifest.json"):
                mp = type_dir / mf
                if mp.exists():
                    try:
                        meta = json.loads(mp.read_text())
                    except Exception:
                        meta = {}
                    break
            lanes = (meta.get("lanes") or {}) if isinstance(meta, dict) else {}
            files = []
            for f in sorted(type_dir.iterdir()):
                if not f.is_file() or f.suffix.lower() not in AUDIO_EXTS | MIDI_EXTS:
                    continue
                rel = f.relative_to(ROOT).as_posix()
                entry = {
                    "file": f.name,
                    "path": rel,
                    "url": f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{rel}",
                    "size_bytes": f.stat().st_size,
                    "kind": "midi" if f.suffix.lower() in MIDI_EXTS else "audio",
                }
                if f.suffix.lower() == ".wav":
                    entry["duration_s"] = wav_duration(f)
                lane = lanes.get(f.stem)
                if isinstance(lane, dict):
                    entry["lane"] = lane.get("lane", f.stem)
                    for k in ("key", "mode", "bpm", "variant"):
                        if lane.get(k) is not None:
                            entry[k] = lane[k]
                files.append(entry)
            if files:
                style[type_dir.name] = {"count": len(files), "files": files}
        if style:
            styles[style_dir.name] = style

    index = {
        "version": 1,
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "repo": REPO,
        "index_url": f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/index.json",
        "how_to_add": "Drop files in samples/<style>/<type>/, run python3 scripts/build_index.py, commit. The app reads index.json at runtime — no app deploy needed.",
        "styles": styles,
    }
    (ROOT / "index.json").write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n")
    total = sum(t["count"] for s in styles.values() for t in s.values())
    print(f"index.json: {len(styles)} styles, {total} files")


if __name__ == "__main__":
    main()
