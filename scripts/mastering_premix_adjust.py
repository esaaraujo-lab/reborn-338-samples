#!/usr/bin/env python3
"""Ajuste de masterizacao por estilo coerente com a pre-mix 8b (28/12/2026).

A correcao de hierarquia dos kits (premix_gain_staging.py) recuperou
1,2-4,2 dB de pico na soma do climax (medido nos kits Especial por ramo):
o master nao precisa mais clipar para segurar snare/hats no nivel do kick.
Ajustes por familia de estilo, em todos os presets (base + variantes):
- glue/mb thresholds diferenciados (antes -12 uniforme em tudo): hard cola
  no kick dominante (threshold baixo, banda grave trabalha), DnB banda media
  trabalha com snare perto (-2,5 rel), minimal/dinamico threshold alto para
  nao esmagar hats/percussao; banda aguda sempre mais solta (hats ja -7/-8 rel);
- clip_drive com teto por familia (folga da pre-mix compra menos clipping);
- LUFS alvo e tetos TP inalterados (faixas documentadas na skill).
Atualiza sha256/size do mastering/index.json. Idempotente.
"""
import glob, hashlib, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAM = {
    "hard": (["hard-techno-schranz", "schranz", "industrial", "hardcore-gabber", "hardgroove", "hardstyle"], -14.0, [-14.0, -13.0, -12.0], 2.5),
    "dnb": (["drum-and-bass", "neurofunk", "techstep", "jump-up-rollers", "jungle", "halftime", "liquid-dnb", "atmospheric-dnb", "dubstep"], -12.0, [-12.0, -13.0, -12.0], 1.5),
    "dinamico": (["minimal-deep", "dub-techno", "ambient-downtempo", "deep-house", "melodic-techno-prog-house", "acoustic-jazz", "lo-fi", "idm-glitch"], -9.0, [-9.0, -9.0, -10.0], 0.75),
    "geral": ([], -12.0, [-12.0, -12.0, -11.0], 2.0),
}
def family(style):
    for fam, (styles, *_rest) in FAM.items():
        if style in styles: return fam
    return "geral"

def main():
    changed = []
    for path in sorted(glob.glob(os.path.join(ROOT, "mastering", "presets", "*.json"))):
        p = json.load(open(path)); mb = p["master_bus"]; fam = family(p["style"])
        _, glue, mb_thr, clip_cap = FAM[fam]
        before = (mb.get("glue_threshold_db"), mb.get("mb_threshold_db"), mb.get("clip_drive_db"))
        mb["glue_threshold_db"] = glue
        mb["mb_threshold_db"] = mb_thr
        if mb.get("clip_drive_db", 0) > clip_cap: mb["clip_drive_db"] = clip_cap
        after = (mb["glue_threshold_db"], mb["mb_threshold_db"], mb["clip_drive_db"])
        if before != after:
            p.setdefault("calibration", {})["premix_2026_12_28"] = (
                f"familia {fam}: glue {glue} dB, mb {mb_thr}, clip teto {clip_cap} dB "
                "(pre-mix 8b; scripts/mastering_premix_adjust.py)")
            with open(path, "w") as f: json.dump(p, f, ensure_ascii=False, indent=2, sort_keys=True); f.write("\n")
            changed.append((p["id"], fam, before, after))
    idx_path = os.path.join(ROOT, "mastering", "index.json")
    idx = json.load(open(idx_path))
    for e in idx["presets"]:
        data = open(os.path.join(ROOT, e["file"]), "rb").read()
        e["sha256"] = hashlib.sha256(data).hexdigest(); e["size"] = len(data)
    with open(idx_path, "w") as f: json.dump(idx, f, ensure_ascii=False, indent=2); f.write("\n")
    print(f"presets ajustados: {len(changed)} de {len(glob.glob(os.path.join(ROOT,'mastering','presets','*.json')))}")
    for c in changed: print(c)

if __name__ == "__main__":
    main()
