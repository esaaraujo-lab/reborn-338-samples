# Drum kits masterizados por voz (808/909)

`index.json` — tratamento de masterização por voz para os kits 808/909 de
todos os mods `.rbm` conhecidos. Os mods originais ficam intactos; o índice
só carrega parâmetros, nenhum sample. O 303 fica fora (não é sample).

## Formato

```json
{"format": "reborn-drum-kit-mastering-index", "version": 1,
 "generated": "…", "algorithm": {…},
 "counts": {"mods_total": 845, "mods_playable": 764, "kits": 763},
 "kits": [{"name": "INFO name do mod", "file": "arquivo.rbm",
           "style": "hard techno", "camelot": "11A",
           "slots": {"808": {"BD": [gain_db, hpf_hz, drive], …},
                     "909": {"BD1": […], …}},
           "metrics": {"808": {"slots": 24, "peak_db": …, "rms_db": …,
                               "crest": …, "centroid_hz": …,
                               "sub60": …, "dc_max": …}, "909": {…}}}]}
```

- Só slots presentes e mensuráveis (peak > −60 dB). Slots 808:
  `BD SD1..SD5 N1..N4 CB CH CL CP CY HC HT LC LT MA MC MT OH RS`;
  909: `BD1..BD4 SD1..SD5 SDN1..SDN3 LT MT HT RS HC CHH OHH CCY RCY`.
- `style`/`camelot` só quando conhecidos. Dedup por INFO name
  (case-insensitive), preferindo o mod com mais slots mensuráveis.
  Ordenado por nome.

## Algoritmo

Medido por slot: peak, RMS, crest, centroide espectral, fração sub-60 Hz, DC.

- **gain_db** = alvo de peak por papel − peak medido, clamp [−12, +12].
  Alvos: BD −1, SD/CP −2, toms −3, hats/cymbals −6, resto −3.
  Crest baixo (< 8 dB) reduz o ganho em `(8 − crest) × 0.5` — sample já
  denso/clipado não é empurrado.
- **hpf_hz**: BD 25, SD/CP 80, toms 60, hats/cymbals 250; resto pelo
  espectro (sub60 > 0,15 → 40; centroide < 500 → 60; < 2000 → 100; senão
  180). |DC| > 0,01 eleva o mínimo a 60 (exceto BD). Clamp [20, 400].
- **drive** 0..0,5: crest ≥ 14 → `min(0,5, (crest−14) × 0,03)`;
  clipado (peak ≥ −0,1 e crest ≤ 6) → 0,15; senão 0.
- **metrics**: mediana por máquina (peak/RMS/crest/centroide), média de
  sub60, máximo |DC|.

## Regenerar

Script: `tools/drum-kits-mastered/build_index.py` no repo do Reborn 338
(usa `orb mod unpack`, paralelo, só leitura dos mods).

## Pack assado (2026-12-20)

Todos os kits 808/909 (788 kits, 31.499 slots, 10.833 samples únicos)
com a masterização por voz **assada no sample** do pack — mesmo DSP do
app (DC fora, HPF 1 polo, gain, soft-clip tanh, teto −0,3 dBFS), só os
bytes do SSND mudam (chunks INST/MARK de loop intactos). Todo slot do
índice v2 está com `treatment: [0, 0, 0]`: nunca tratamento assado e
parâmetro ativos juntos. Mod `.rbm` cru carregado direto segue recebendo
o treatment do índice embutido do app. Kits 707 não entraram: já nascem
masterizados/afinados por lane (BD −3, hats −9..−10,5 dB medianos).

## Hard Drum & Bass (2026-12-20)

24 kits novos do estilo Hard Drum & Bass (`Hard Drum & Bass - <nome>`,
12 Camelot 1A-12A x 2 orientacoes: 808 DnB x 909 hard e inverso, pais
do mesmo Camelot). Os slots apontam para os samples assados do pack
dos kits pais (treatment [0,0,0], sem retratar) e os `.rbm`
correspondentes estao no repo de mods — mod novo ja nasce
masterizado, e o app baixa os samples do pack sem precisar do `.rbm`.
