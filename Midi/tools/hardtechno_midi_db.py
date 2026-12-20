#!/usr/bin/env python3
"""Banco MIDI/stems hard techno — material ORIGINAL derivado de medicoes
agregadas (perfil de steps/espectro/BPM), nunca transcricao de artistas.

Subcomandos:
  build                 gera patterns + .mid + index.json/csv (deterministico)
  validate [dir]        parseia todos os .mid e conta notas
  analyze <arquivo|URL> onset/BPM/espectro local; URL usa yt-dlp se existir
                        (audio temporario, apagado apos medir)
  stems <arquivo> <out> stems por filtro ffmpeg (grave/bass/mid/hat);
                        NAO e separacao de fontes, e recorte espectral

Sem dependencias alem da stdlib (numpy/ffmpeg opcionais p/ analyze).
Steps sao 0-indexados: bass antecipa em 3/7/11/15 (ultimo 16o antes do
beat, medido), kick em 0/4/8/12, offbeat reto 2/6/10/14 e o ponto fraco.
"""
import argparse, csv, hashlib, json, math, os, random, shutil, struct
import subprocess, sys, tempfile

PPQ = 480
STEP = PPQ // 4                      # 16o
# Repo layout: Midi/tools/<this file>, bank in Midi/midi + Midi/index.*
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Camelot menor -> (nome, pitch class da tonica)
CAMELOT = {"1A": ("Abm", 8), "2A": ("Ebm", 3), "3A": ("Bbm", 10),
           "4A": ("Fm", 5), "5A": ("Cm", 0), "6A": ("Gm", 7),
           "7A": ("Dm", 2), "8A": ("Am", 9), "9A": ("Em", 4),
           "10A": ("Bm", 11), "11A": ("F#m", 6), "12A": ("C#m", 1)}
# graus (semitons da tonica) por modo
MODES = {"menor": [0, 2, 3, 5, 7, 8, 10, 12],
         "frigio": [0, 1, 3, 5, 7, 8, 10, 12],
         "menor_harm": [0, 2, 3, 5, 7, 8, 11, 12]}
DEG_NAME = {0: "1", 1: "b2", 2: "2", 3: "b3", 5: "4", 7: "5",
            8: "b6", 10: "b7", 11: "7", 12: "8", 13: "b9", 15: "b10"}

STYLES = {  # bpm e carater medidos (eras) + densidade base
    "techno":    {"bpm": 133, "dens": 0.45, "mode": "menor"},
    "transicao": {"bpm": 148, "dens": 0.60, "mode": "menor"},
    "hard":      {"bpm": 155, "dens": 0.75, "mode": "frigio"},
    "schranz":   {"bpm": 160, "dens": 0.90, "mode": "frigio"},
}
WEIGHTS = {  # peso -> multiplicador densidade, velocity, FX
    "leve":   {"dens": 0.75, "vel": 84,  "dist": 12, "pcf_amt": 35,
               "pcf_res": 40, "delay_ms": 0,   "delay_fb": 0},
    "medio":  {"dens": 1.00, "vel": 96,  "dist": 28, "pcf_amt": 55,
               "pcf_res": 60, "delay_ms": 0,   "delay_fb": 0},
    "pesado": {"dens": 1.20, "vel": 108, "dist": 42, "pcf_amt": 75,
               "pcf_res": 78, "delay_ms": 97,  "delay_fb": 35},
    "extremo": {"dens": 1.40, "vel": 118, "dist": 58, "pcf_amt": 90,
                "pcf_res": 90, "delay_ms": 94,  "delay_fb": 48},
}
# delay sincronizado: colcheia pontuada a 155 = 290ms; slap curto ~1/2 16o
# (97ms) e o usado no bass; blip usa 3/16 (ver fx_presets no index).

DRUM_MAP = {  # voz Reborn -> nota GM (canal 10)
    "kick": 36, "rim": 37, "snare": 38, "clap": 39, "tom_lo": 41,
    "hat_closed": 42, "tom_mid": 45, "hat_open": 46, "tom_hi": 47,
    "crash": 49, "ride": 51, "cowbell": 56,
}
MACHINES = {  # papel de cada maquina no rack
    "909": ["kick", "clap", "hat_closed", "hat_open", "ride"],
    "808": ["kick", "rim", "clap", "tom_lo", "tom_mid", "cowbell"],
    "707": ["kick", "rim", "hat_closed", "hat_open", "crash", "tom_hi"],
}

# ---------- MIDI stdlib (writer + parser) ----------
def vlq(n):
    b = [n & 0x7F]; n >>= 7
    while n:
        b.append(0x80 | (n & 0x7F)); n >>= 7
    return bytes(reversed(b))

def track(events):
    """events: lista (tick, bytes) -> chunk MTrk com deltas."""
    out, last = b"", 0
    for tick, data in sorted(events, key=lambda e: e[0]):
        out += vlq(tick - last) + data; last = tick
    out += vlq(0) + b"\xff\x2f\x00"
    return b"MTrk" + struct.pack(">I", len(out)) + out

def write_midi(path, bpm, name, notes, channel=0):
    """notes: (start_step, dur_steps_float, midi_note, velocity, slide)"""
    tempo = int(60_000_000 / bpm)
    meta = [(0, b"\xff\x03" + vlq(len(name)) + name.encode()),
            (0, b"\xff\x51\x03" + tempo.to_bytes(3, "big")),
            (0, b"\xff\x58\x04\x04\x02\x18\x08")]
    ev = []
    for st, dur, note, vel, slide in notes:
        t0 = int(st * STEP); t1 = int((st + dur) * STEP)
        if slide:  # portamento ligado + overlap = slide 303
            ev.append((max(0, t0 - 1), bytes([0xB0 | channel, 65, 127])))
        ev.append((t0, bytes([0x90 | channel, note, vel])))
        ev.append((t1, bytes([0x80 | channel, note, 0])))
        if slide:
            ev.append((t1, bytes([0xB0 | channel, 65, 0])))
    smf = (b"MThd" + struct.pack(">IHHH", 6, 1, 2, PPQ)
           + track(meta) + track(ev))
    with open(path, "wb") as f:
        f.write(smf)
    return len(notes)

def parse_midi(path):
    """Parser SMF minimo p/ validacao: conta note_on, faixa, ticks."""
    d = open(path, "rb").read()
    assert d[:4] == b"MThd", "sem MThd"
    hlen, fmt, ntrk, ppq = struct.unpack(">IHHH", d[4:14])
    pos, notes, lo, hi, maxtick = 8 + hlen, 0, 128, -1, 0
    for _ in range(ntrk):
        assert d[pos:pos + 4] == b"MTrk", "sem MTrk"
        tlen = struct.unpack(">I", d[pos + 4:pos + 8])[0]
        p, end, tick, status = pos + 8, pos + 8 + tlen, 0, 0
        while p < end:
            delta = 0
            while True:
                b = d[p]; p += 1; delta = (delta << 7) | (b & 0x7F)
                if not b & 0x80: break
            tick += delta; maxtick = max(maxtick, tick)
            if d[p] & 0x80:
                status = d[p]; p += 1
            if status == 0xFF:
                p += 1; ln = 0
                while True:
                    b = d[p]; p += 1; ln = (ln << 7) | (b & 0x7F)
                    if not b & 0x80: break
                p += ln
            elif status in (0xF0, 0xF7):
                ln = 0
                while True:
                    b = d[p]; p += 1; ln = (ln << 7) | (b & 0x7F)
                    if not b & 0x80: break
                p += ln
            else:
                hi_nib = status & 0xF0
                nbytes = 1 if hi_nib in (0xC0, 0xD0) else 2
                if hi_nib == 0x90 and d[p + 1] > 0:
                    notes += 1; lo = min(lo, d[p]); hi = max(hi, d[p])
                p += nbytes
        pos = end
    return {"notes": notes, "note_min": lo if notes else None,
            "note_max": hi if notes else None, "ticks": maxtick,
            "bars": round(maxtick / (PPQ * 4), 2), "ppq": ppq}

# ---------- geracao de patterns (originais, semeados) ----------
def root_midi(pc, octave_base=36):
    """Tonica grave ~36-47 (C2-B2): grave dominante medido 54-94 Hz."""
    n = octave_base + pc
    return n if n <= 47 else n - 12

def gen_bass(style, weight, variant, camelot):
    rng = random.Random(f"bass-{style}-{weight}-{variant}-{camelot}")
    st, w = STYLES[style], WEIGHTS[weight]
    scale = MODES[st["mode"]]
    dens = min(1.0, st["dens"] * w["dens"])
    steps = []  # (grau_semitom|None, accent, slide)
    for bar in range(2):
        for s in range(16):
            if s in (3, 7, 11, 15):      # antecipacao medida: sempre
                p = 0.97
            elif s % 4 == 0:             # sobre o kick: rumble, raro
                p = 0.18 * dens
            elif s in (2, 6, 10, 14):    # offbeat reto: ponto fraco
                p = 0.10 * dens
            else:
                p = dens * 0.85
            if rng.random() < p:
                # tonica domina; 5/b3/b6/frigio b2 como movimento
                deg = rng.choices([0, 0, 0, 12, 7, 3, 8, 1, 10, 5],
                                  weights=[30, 20, 15, 8, 9, 6, 5, 4, 2, 1])[0]
                if deg not in scale and deg != 12:
                    deg = 0
                steps.append((deg, rng.random() < 0.3,
                              rng.random() < 0.22))
            else:
                steps.append((None, False, False))
    # garante fechamento: ultimo step do 2o compasso antecipa o loop
    steps[31] = (0, True, steps[31][2])
    return steps

def gen_blip(style, weight, variant, camelot):
    rng = random.Random(f"blip-{style}-{weight}-{variant}-{camelot}")
    st, w = STYLES[style], WEIGHTS[weight]
    scale = MODES[st["mode"]]
    n = int(4 + 8 * st["dens"] * w["dens"])   # esparso: 4-13 notas/2comp
    pos = sorted(rng.sample(range(32), min(n, 32)))
    steps = [(None, False, False)] * 32
    for i, s in enumerate(pos):
        deg = rng.choice(scale) + 12          # oitava acima do bass
        steps[s] = (deg, rng.random() < 0.45, rng.random() < 0.35)
    return steps

def gen_drums(machine, style, weight, variant=0):
    rng = random.Random(f"drum-{machine}-{style}-{weight}-{variant}")
    st, w = STYLES[style], WEIGHTS[weight]
    dens = min(1.0, st["dens"] * w["dens"])
    voices = MACHINES[machine]
    grid = {v: [0] * 32 for v in voices}      # velocity por step
    for bar in range(2):
        b = bar * 16
        for s in (0, 4, 8, 12):
            grid["kick"][b + s] = w["vel"] + 12   # four-on-the-floor
        if machine == "808" and style in ("hard", "schranz"):
            grid["kick"][b + 14] = int(w["vel"] * 0.7)  # camada, nao dono
        for s in range(16):
            if "hat_closed" in grid and rng.random() < 0.55 + 0.45 * dens:
                # acento deslocado 1/6/13 (medido) + hats entre beats
                acc = s in (1, 6, 13)
                grid["hat_closed"][b + s] = int(w["vel"] *
                    (0.85 if acc else 0.5 if s % 2 else 0.35))
            if "ride" in grid and s % 2 == 1 and rng.random() < dens:
                grid["ride"][b + s] = int(w["vel"] * 0.55)
            if "rim" in grid and s in (3, 11) and rng.random() < 0.8:
                grid["rim"][b + s] = int(w["vel"] * 0.6)
            if "clap" in grid and s in (4, 12) and style != "techno":
                grid["clap"][b + s] = int(w["vel"] * 0.65)
            if "hat_open" in grid and s == 14 and rng.random() < 0.7:
                grid["hat_open"][b + s] = int(w["vel"] * 0.7)
            for tom in ("tom_lo", "tom_mid", "tom_hi", "cowbell"):
                if tom in grid and s in (7, 15) and rng.random() < dens * 0.6:
                    grid[tom][b + s] = int(w["vel"] * 0.75)
        if "crash" in grid and bar == 0:
            grid["crash"][0] = int(w["vel"] * 0.8)
    return grid

def steps_notation(steps):
    out = []
    for deg, acc, sld in steps:
        if deg is None:
            out.append(".")
        else:
            out.append(DEG_NAME.get(deg, str(deg))
                       + ("!" if acc else "") + ("~" if sld else ""))
    return " ".join(out)

def build(outdir=ROOT):
    index = []
    keys = list(CAMELOT)
    # --- bass 303: 4 estilos x 4 pesos x 3 variantes = 48
    for si, style in enumerate(STYLES):
        for wi, weight in enumerate(WEIGHTS):
            for v in range(3):
                cam = keys[(si * 3 + wi + v * 5) % 12]
                steps = gen_bass(style, weight, v, cam)
                root = root_midi(CAMELOT[cam][1])
                notes = [(i, 1.6 if sld else 0.9, root + deg,
                          min(127, WEIGHTS[weight]["vel"] + (18 if acc else 0)),
                          sld)
                         for i, (deg, acc, sld) in enumerate(steps)
                         if deg is not None]
                pid = f"bass-{style}-{weight}-{v+1:02d}-{cam}"
                rel = f"midi/bass/{pid}.mid"
                write_midi(os.path.join(outdir, rel), STYLES[style]["bpm"],
                           pid, notes, channel=0)
                index.append(dict(id=pid, tipo="bass303", estilo=style,
                    bpm=STYLES[style]["bpm"], peso=weight, camelot=cam,
                    tonalidade=CAMELOT[cam][0], root_midi=root,
                    modo=STYLES[style]["mode"], compassos=2,
                    notas=len(notes), arquivo=rel,
                    steps=steps_notation(steps)))
    # --- blips 303-1: 4 estilos x 3 pesos x 2 variantes = 24
    for si, style in enumerate(STYLES):
        for wi, weight in enumerate(("leve", "medio", "pesado")):
            for v in range(2):
                cam = keys[(si * 5 + wi * 2 + v * 7 + 3) % 12]
                steps = gen_blip(style, weight, v, cam)
                root = root_midi(CAMELOT[cam][1]) + 12
                notes = [(i, 1.8 if sld else 0.7, root + deg,
                          min(127, WEIGHTS[weight]["vel"] + (16 if acc else 0)),
                          sld)
                         for i, (deg, acc, sld) in enumerate(steps)
                         if deg is not None]
                pid = f"blip-{style}-{weight}-{v+1:02d}-{cam}"
                rel = f"midi/blip/{pid}.mid"
                write_midi(os.path.join(outdir, rel), STYLES[style]["bpm"],
                           pid, notes, channel=1)
                index.append(dict(id=pid, tipo="blip303", estilo=style,
                    bpm=STYLES[style]["bpm"], peso=weight, camelot=cam,
                    tonalidade=CAMELOT[cam][0], root_midi=root,
                    modo=STYLES[style]["mode"], compassos=2,
                    notas=len(notes), arquivo=rel,
                    steps=steps_notation(steps)))
    # --- drums: 3 maquinas x 4 estilos x 2 pesos = 24
    for machine in MACHINES:
        for style in STYLES:
            for weight in ("medio", "pesado"):
                grid = gen_drums(machine, style, weight)
                notes = [(s, 0.5, DRUM_MAP[v], min(127, vel), False)
                         for v, row in grid.items()
                         for s, vel in enumerate(row) if vel]
                pid = f"drums{machine}-{style}-{weight}"
                rel = f"midi/drums/{pid}.mid"
                write_midi(os.path.join(outdir, rel), STYLES[style]["bpm"],
                           pid, notes, channel=9)
                index.append(dict(id=pid, tipo=f"drums{machine}",
                    estilo=style, bpm=STYLES[style]["bpm"], peso=weight,
                    camelot="", tonalidade="", root_midi="",
                    modo="", compassos=2, notas=len(notes), arquivo=rel,
                    steps="; ".join(f"{v}:" + "".join(
                        "X" if x else "." for x in row)
                        for v, row in grid.items())))
    fx = {f"{s}/{w}": dict(estilo=s, peso=w, bpm=STYLES[s]["bpm"],
            pcf_amount=WEIGHTS[w]["pcf_amt"],
            pcf_resonance=WEIGHTS[w]["pcf_res"],
            dist=WEIGHTS[w]["dist"],
            delay_bass_ms=WEIGHTS[w]["delay_ms"],
            delay_blip_ms=round(3 * 60000 / STYLES[s]["bpm"] / 4),
            delay_feedback=WEIGHTS[w]["delay_fb"],
            nota="PCF/DIST audiveis ou desligados; delay so 303/stab")
          for s in STYLES for w in WEIGHTS}
    doc = {"descricao": "Patterns originais derivados de medicoes agregadas "
           "(155 BPM, bass 3/7/11/15, espectro grave); sem melodias/"
           "samples de artistas.", "ppq": PPQ, "steps_0indexados": True,
           "drum_map_gm_canal10": DRUM_MAP, "fx_presets": fx,
           "patterns": index}
    with open(os.path.join(outdir, "patterns.json"), "w") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
    with open(os.path.join(outdir, "patterns.csv"), "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(index[0].keys()))
        wr.writeheader(); wr.writerows(index)
    return index

def validate(outdir=ROOT):
    files = []
    for base, _, fs in os.walk(os.path.join(outdir, "midi")):
        files += [os.path.join(base, f) for f in fs if f.endswith(".mid")]
    total, bad = 0, []
    for p in sorted(files):
        try:
            r = parse_midi(p); total += r["notes"]
            assert r["notes"] > 0 and 0 <= r["note_min"] <= r["note_max"] <= 127
        except Exception as e:
            bad.append((p, str(e)))
    print(f"MIDIs: {len(files)}  notas totais: {total}  invalidos: {len(bad)}")
    for p, e in bad:
        print("  RUIM", p, e)
    return 0 if not bad and files else 1

# ---------- analise local / URL + stems por filtro ----------
def _decode(path, sr=22050):
    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr),
         "-f", "f32le", "-"])
    import numpy as np
    return np.frombuffer(raw, dtype=np.float32), sr

def analyze(src):
    tmp = None
    if src.startswith(("http://", "https://")):
        ytdlp = shutil.which("yt-dlp")
        if not ytdlp:
            sys.exit("yt-dlp nao encontrado no PATH; instale ou passe "
                     "arquivo local. Nenhum download feito.")
        tmp = tempfile.mkdtemp(prefix="htdb-")
        subprocess.check_call([ytdlp, "-x", "--audio-format", "opus",
                               "-o", os.path.join(tmp, "a.%(ext)s"), src])
        src = os.path.join(tmp, os.listdir(tmp)[0])
    try:
        import numpy as np
        x, sr = _decode(src)
        hop = sr // 100
        n = len(x) // hop
        env = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12)
        onset = np.maximum(np.diff(env), 0); onset -= onset.mean()
        ac = np.correlate(onset, onset, "full")[len(onset) - 1:]
        best = max(((ac[l] + 0.5 * ac[2 * l] if 2 * l < len(ac) else ac[l], bpm)
                    for bpm in np.arange(120, 175, 0.25)
                    for l in [int(round(6000 / bpm))]))
        bpm = float(best[1])
        # perfil de onset por step (16), fase no kick mais forte
        spb = 60 / bpm; step_s = spb / 4
        prof = np.zeros(16); cnt = np.zeros(16)
        o = np.maximum(np.diff(env), 0)
        for i, v in enumerate(o):
            s = int((i / 100) / step_s) % 16
            prof[s] += v; cnt[s] += 1
        prof = (prof / np.maximum(cnt, 1)); prof /= prof.max()
        # espectro por bandas (Welch simples)
        N = 8192; win = np.hanning(N); acc = None
        for i in range(0, max(1, len(x) - N), N // 2):
            s = np.abs(np.fft.rfft(x[i:i + N] * win)) ** 2
            acc = s if acc is None else acc + s
        f = np.fft.rfftfreq(N, 1 / sr); tot = acc[f >= 20].sum()
        bands = {f"{a}-{b}": round(float(acc[(f >= a) & (f < b)].sum()
                 / tot * 100), 1)
                 for a, b in [(20, 40), (40, 60), (60, 90), (90, 120),
                              (120, 200), (200, 1000), (1000, 4000),
                              (4000, 11025)]}
        print(json.dumps({"bpm_est": bpm, "dur_s": round(len(x) / sr, 1),
                          "onset_por_step": [round(float(v), 3) for v in prof],
                          "bandas_pct": bands}, indent=1))
    finally:
        if tmp:
            shutil.rmtree(tmp, ignore_errors=True)  # audio nunca fica

def stems(src, outdir):
    os.makedirs(outdir, exist_ok=True)
    filt = {"grave_20-120": "lowpass=f=120",
            "bass_60-250": "highpass=f=60,lowpass=f=250",
            "mid_800-4000": "highpass=f=800,lowpass=f=4000",
            "hat_6000+": "highpass=f=6000"}
    for name, af in filt.items():
        dst = os.path.join(outdir, name + ".wav")
        subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", src,
                               "-af", af, dst])
        print(dst)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build"); sub.add_parser("validate")
    a = sub.add_parser("analyze"); a.add_argument("src")
    s = sub.add_parser("stems"); s.add_argument("src"); s.add_argument("out")
    args = ap.parse_args()
    if args.cmd == "build":
        idx = build()
        from collections import Counter
        print("patterns:", len(idx), dict(Counter(i["tipo"] for i in idx)),
              "notas:", sum(i["notas"] for i in idx))
    elif args.cmd == "validate":
        sys.exit(validate())
    elif args.cmd == "analyze":
        analyze(args.src)
    elif args.cmd == "stems":
        stems(args.src, args.out)
