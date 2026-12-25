# Midi — produção musical unificada do Reborn 338

Biblioteca de mídia de produção: **skills ramificadas e unificadas + banco
MIDI** no mesmo lugar, para navegar para cima (estilo/família), para baixo
(receita/pattern) e para o lado (skill irmã) até produzir a faixa.

Regra: skill de produção mora **sempre aqui** (`Midi/skills/`), sem nome
pessoal; o banco MIDI mora em `Midi/midi/`. Material original derivado de
medições agregadas — sem melodias/samples copiados de artistas.

## Como navegar (cima → baixo → lado)

1. **Estilo/família** — `skills/ia-estilos` (resumo por estilo),
   `skills/ia-hard-techno`, `skills/ia-techno`, `skills/ia-drum-and-bass`.
2. **Referência de artista** — `skills/ia-hard-techno-produtores`
   (88 produtores + DJs por família/peso/BPM, com `produtores.md`/`djs.md`),
   `skills/ia-hardtechno-4decks` (assinatura medida: 155 BPM, grave
   dominante, bass antecipando nos steps 3/7/11/15).
3. **303** — `skills/ia-303-completa`, `skills/ia-synth-303`,
   `skills/ia-tb303-roland`, `skills/ia-manual-rebirth` (manual convertido),
   `skills/ia-patterns`.
4. **Teoria/pista** — `skills/reborn-teoria-musical` (Camelot §10),
   `skills/reborn-psicologia-musical`, `skills/dj-dnb-psicologia-pista`.
5. **Produzir/corrigir** — `skills/reborn-correcao-masterizacao-rbs`
   (analisar o conjunto, kits diferentes de propósito resolvidos na mix,
   masterização por voz medida, versões DJ + normal),
   `skills/reborn-masterizacao-voz-kits-mods` (kit x mod medido por voz,
   mod antigo -> peca masterizada), `skills/ia-producao-musical`,
   `skills/ia-motores-externos`,
   `skills/ia-mp3-midi`.
6. **Kits por estilo** — `skills/ia-dnb-kits` (250 kits DnB,
   um arquivo por kit), `skills/ia-hard-kits` (196 kits hard),
   `skills/ia-hard-drums-bass` (estilo novo: 24 mods
   `Hard Drum & Bass - <nome>`, 12 Camelot x 2 orientacoes,
   samples do pack ja masterizados por voz).
7. **Banco MIDI** — `skills/ia-hard-techno-midi-db` + `midi/` abaixo.

## Banco MIDI (`midi/`)

96 patterns originais validados: `midi/bass` 48 (linhas 303 com
antecipação 3/7/11/15, accent/slide, Camelot 1A–12A, pesos 1–5,
133/148/155/160 BPM) · `midi/blip` 24 (acid/blips) · `midi/drums` 24
(808/909/707). Índice: `patterns.json` / `patterns.csv` (graus por step,
accent/slide, Camelot, BPM, peso, presets PCF/DIST/delay).

```bash
python3 tools/hardtechno_midi_db.py validate   # parse + contagem de notas
python3 tools/hardtechno_midi_db.py build      # regenera MIDIs + índices
python3 tools/hardtechno_midi_db.py analyze <arquivo|URL>  # onset/BPM/steps
python3 tools/hardtechno_midi_db.py stems <arquivo> <pasta-saida>
```

## Índice machine-readable

`Midi/index.json` lista skills (ramo, caminho) e o banco MIDI para o app e
para agentes lerem sem varrer a árvore.

## Árvore massiva de produção (corpus medido)

Master navegável: `skills/producao-techno-arvore` (3216 únicos techno/vertentes + referências DnB/hard + artistas). Vertentes: `producao-schranz`, `producao-acid-303`, `producao-minimal-techno`, `producao-techno-classico`, `producao-hardcore-electro`. Artistas: `producao-hipnotico-seco`, `producao-sampler-techno`. Famílias: `producao-dnb-two-step`, `producao-halftime-85`, `producao-four-floor-melodico`, `producao-pedal-grave-303`, `producao-drums-808-909`, `producao-hard-150-158`, `producao-estrutura-automacao`.

## Banco MIDI por produtor/vertente (incorporado às máquinas)

122 linhas de baixo completas originais no estilo (61 produtores/vertentes
× 303-2 grave + 303-1 acid/blip), 8 compassos, accent=velocity, slide=legato,
knobs/FX por item em `produtores-midi.json`. Arquivos em
`midi/bass-produtor/<vertente>/` e `midi/blip-produtor/<vertente>/`.
Total do banco: 218 .mid (96 anteriores + 122). Assinatura/timbre, não
transcrição de faixa protegida.

## Três ramos (A hard × B techno/vertentes × C DnB)

A: `skills/ia-hard-techno` + produtores. B: `skills/producao-techno-vertentes`.
C: `skills/ia-drum-and-bass` + `produtores-dnb.md` + ramo massivo 21/12/2026 (`faixas-bem-avaliadas.md`, `corpus-circle-humanmistake.md`, `kits-midi-patterns-dnb.md`). Stems por máquina:
`midi/bass-produtor|blip-produtor|drums-808|909|707/` (821 .mid no banco; stems-midi.json 603, incl. 120 DnB pesado + 120 hard/techno madrugada 21/12/2026, atos P65–P88).
Toda skill liga kits (drum-kits) × MIDI stems (Midi/) × patterns (ia-patterns).

## Ramo catálogo próprio + kits especiais (20/12/2026)

`skills/producao-catalogo-proprio` — catalogo proprio medido (109 RBS unicos, familias casa/sampler-techno/DnB/referencia), indice `drum-kits/index.json` (802 kits: 788 mods + 14 especiais `listed:true` por ramo A hard/schranz/hard 4-decks, B techno/acid/minimal, C DnB two-step/halftime, Hard DnB, hipnótico-seco/sampler-techno; samples do pack masterizado, treatment [0,0,0]). Kits por maquina sao intencionais — resolver na mix/master por voz, nunca trocar.

## No teoria + tecnicas (20/12/2026)

`skills/producao-roda-de-notas` — circulo de quintas/Camelot aplicado:
tom/transposicao 303-1/303-2, baixo x kick x samples com altura,
mixagem harmonica entre ramos A/B/C, modulacao +1/-1/relativa/+2,
tabela Camelot->raiz 303, QC zero nota fora da escala (base
`skills/reborn-teoria-musical` secao 10). `skills/producao-tecnicas`
(+ `mixagem.md`, `masterizacao.md`, `drum-machines.md`,
`efeitos-por-estilo.md`) — tecnicas por estilo x ritmo: mix
(ganho/headroom, EQ por voz, glue, ducking no limite real do rack,
saturacao, delay, mono grave), master (LUFS/TP por estilo,
clipper/limiter, 3 eixos), drum machines 808/909/707 por ritmo
(four-floor, schranz, two-step, halftime, break, swing/ghost/fills),
efeitos DIST/PCF/COMP/DELY dedicado x Master. Fontes citadas em cada
arquivo; estimativa declarada onde nao ha fonte dedicada.

> Regra permanente: toda atualizacao de skill de samples/producao e todo kit novo e commitado neste repo sempre que precisar; kit/mod novo entra sozinho nos apps pelo indice online (listed), sem mexer nos apps nem release nova.
