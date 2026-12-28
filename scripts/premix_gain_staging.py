#!/usr/bin/env python3
"""Correcao de pre-mix referenciada no kick (28/12/2026).

Mede o pico de cada sample do pack dos kits listados (autorais) e grava
em treatment[0] (gain_db) a atenuacao que coloca cada voz na hierarquia
da pre-mix (producao-tecnicas 8b), relativa ao BD da mesma maquina:
snare/clap -4 (DnB -2.5), hats -7 (hard -8, minimal -6), ride/crash -8
(DnB/minimal -7), toms/congas -6, percussao -8 (minimal -6), noise -8.
So atenua: voz ja abaixo do alvo fica como esta (identidade do kit);
BD nunca muda (e a referencia). Idempotente: considera o gain ja gravado.
Kits nao listados (comunidade) nao sao tocados.
"""
import aifc, collections, json, math, os, statistics, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, "drum-kits", "index.json")

def branch(kit):
    name, style, br = kit["name"].lower(), (kit.get("style") or "").lower(), (kit.get("branch") or "").lower()
    if "minimal" in br or "minimal" in name: return "minimal"
    if "dnb" in br or "drum & bass" in style or name.startswith("dnb") or "club loop" in name or "eb@ss" in name: return "dnb"
    if "hard" in style or br.startswith("a-") or "petduo" in name or "subterraneo" in name or name.startswith("black tie"): return "hard"
    if "acid" in style or "acid" in br: return "acid"
    return "techno"

def target_rel(slot, br):
    s = slot.upper()
    if s.startswith("BD"): return 0.0
    if s.startswith("SD") or s == "CP": return -2.5 if br == "dnb" else -4.0
    if s in ("CH", "OH", "CHH", "OHH"): return {"hard": -8.0, "minimal": -6.0}.get(br, -7.0)
    if s in ("CY", "CCY", "RCY"): return -7.0 if br in ("dnb", "minimal") else -8.0
    if s in ("HT", "MT", "LT", "HC", "LC"): return -7.0 if br == "hard" else -6.0
    if s in ("RS", "CB", "CL", "MA", "MC"): return -6.0 if br == "minimal" else -8.0
    if s.startswith("N"): return -8.0
    return -8.0

_cache = {}
def peak_db(sha):
    if sha not in _cache:
        p = os.path.join(ROOT, "drum-kits", "pack", sha + ".aif")
        a = aifc.open(p); raw = a.readframes(a.getnframes()); a.close()
        x = np.frombuffer(raw, dtype=">i2").astype(np.float64) / 32768.0
        pk = float(np.max(np.abs(x))) if len(x) else 0.0
        _cache[sha] = 20 * math.log10(pk) if pk > 0 else -99.0
    return _cache[sha]

def main():
    idx = json.load(open(IDX))
    listed = [k for k in idx["kits"] if k.get("listed")]
    before = collections.defaultdict(list); after = collections.defaultdict(list)
    changed_slots = changed_kits = total_slots = 0
    by_branch = collections.Counter(); kits_by_branch = collections.Counter()
    for kit in listed:
        br = branch(kit); kits_by_branch[br] += 1; kit_changed = False
        for mach, slots in kit["slots"].items():
            bd = max(peak_db(s["sha256"]) + s["treatment"][0]
                     for n, s in slots.items() if n.upper().startswith("BD"))
            for name, s in slots.items():
                total_slots += 1
                eff = peak_db(s["sha256"]) + s["treatment"][0]
                before[name.upper()].append(eff - bd)
                delta = min(0.0, target_rel(name, br) - (eff - bd))
                if delta < -0.05:
                    s["treatment"][0] = round(s["treatment"][0] + delta, 2)
                    changed_slots += 1; by_branch[br] += 1; kit_changed = True
                after[name.upper()].append(peak_db(s["sha256"]) + s["treatment"][0] - bd)
        changed_kits += kit_changed
    idx["algorithm"]["premix_2026_12_28"] = (
        "pre-mix referenciada no kick (producao-tecnicas 8b): treatment[0] dos kits "
        "listados atenua cada voz ao alvo relativo ao BD da maquina (snare -4, DnB -2.5; "
        "hats -7, hard -8, minimal -6; ride/crash -8; toms -6; percussao/noise -8); "
        "so atenuacao, BD intacto, comunidade nao tocada; scripts/premix_gain_staging.py")
    idx["generated"] = "2026-12-28T20:23:00-03:00"
    with open(IDX, "w") as f: json.dump(idx, f, ensure_ascii=False, indent=1)
    def med(d, n): return round(statistics.median(d[n]), 2)
    report = {
        "kits_listados": len(listed), "kits_por_ramo": dict(kits_by_branch),
        "slots_medidos": total_slots, "samples_unicos_medidos": len(_cache),
        "slots_corrigidos": changed_slots, "kits_corrigidos": changed_kits,
        "slots_corrigidos_por_ramo": dict(by_branch),
        "rel_ao_bd_mediana_antes": {n: med(before, n) for n in sorted(before)},
        "rel_ao_bd_mediana_depois": {n: med(after, n) for n in sorted(after)},
    }
    with open(os.path.join(ROOT, "drum-kits", "premix-2026-12-28.json"), "w") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    print(json.dumps(report, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
