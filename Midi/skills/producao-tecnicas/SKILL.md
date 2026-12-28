---
name: producao-tecnicas
description: "Técnicas de produção do Reborn 338 (20/12/2026): sub-ramo transversal da mega árvore — sound design 303, layering/sub, sidechain/ducking no que o Reborn permite (limites reais declarados), EQ/filtro por máquina, distorção/PCF, delay/reverb, automação, arranjo/tensão/clímax, masterização por voz/bus e psicologia de pista. Cada técnica: quando usar, máquina/knob/FX, ramos/produtores, link kit/MIDI stem/pattern."
---

# producao-tecnicas — Técnicas de produção (sub-ramo transversal)

Sub-ramo de TÉCNICAS da mega árvore: o "como soa" que atravessa
A hard (`ia-hard-techno`), B techno/vertentes
(`producao-techno-vertentes`) e C DnB (`ia-drum-and-bass`). O "em
que tom" é da irmã `producao-roda-de-notas` (base
`reborn-teoria-musical` §10); o "quando troca" é de
`producao-estrutura-automacao`; a regra de ouro anti-mecânica é de
`ia-producao-musical` §6; o mapa é `producao-techno-arvore`.
Geração: `ia-patterns`.

Formato de cada técnica: **quando usar · máquina/knob/FX do
Reborn · ramos/produtores · link** (kit no índice drum-kits,
kits Especiais `listed:true` por ramo; stem MIDI em
`Midi/index.json`/`produtores-midi.json`/`stems-midi.json`;
pattern/receita em `ia-patterns` e nas `producao-*`).

Arquivos irmãos desta pasta (ampliação 9, 20/12/2026 — pesquisa
web convertida pela fila pdf-to-md, fontes citadas em cada um):
`mixagem.md` (receita de mix por estilo×ritmo A/B/C + Hard DnB),
`masterizacao.md` (LUFS/TP por estilo, clipper/limiter, 3 eixos,
mapa para `reborn-masterizacao/estilos/`), `drum-machines.md`
(808/909/707 por ritmo: four-floor, schranz, two-step, halftime,
break, swing/shuffle/ghost/fills), `efeitos-por-estilo.md`
(DIST/PCF/COMP/DELY dedicado × Master, partida por estilo).
Esta SKILL.md é o índice e as técnicas transversais; o detalhe
por estilo mora nos irmãos, sem duplicar.

Limites reais do Reborn (declarados, não contornados em silêncio):
FX é rack dedicado por máquina (PCF, distorção, delay, compressor)
→ Master; não há sidechain verdadeiro chaveado pelo kick nem
envio/retorno livre estilo DAW; reverb não é assumido — espaço se
faz com delay (ver §6). Técnica que exige o que o rack não tem é
substituída pela equivalente possível, dita como equivalente.

## 1. Sound design 303

- **Quando**: definir o caráter da faixa antes do pattern — acid
  cortante, pedal grave, blip percussivo, linha melódica.
- **Máquina/knob/FX**: 303-1/303-2 — waveform (saw/square),
  TUNING, CUTOFF, RESONANCE, ENV MOD, DECAY, ACCENT; accent/slide
  por step no pattern. Saw + resonance alta = acid clássico;
  square + cutoff baixo = pedal oco/grave; decay curto + accent
  = blip. DW-303 é o motor principal (circuito modelado).
- **Ramos/produtores**: B acid (`producao-acid-303`, 303 esparsa
  com automação), A hard (303 como camada de tensão sobre pedal),
  C DnB (blip/lead curto). Famílias em
  `ia-hard-techno-produtores`.
- **Link**: stems `Midi/midi/bass` + `bass-produtor` (linhas com
  accent/slide e Camelot), `blip`/`blip-produtor` (blips);
  patterns via `ia-patterns`; tom em `producao-roda-de-notas` §3.

## 2. Layering e sub

- **Quando**: grave sem peso, kick e baixo brigando, ou parede
  fina no drop. Layering é divisão de função, não empilhamento.
- **Máquina/knob/FX**: um dono do grave por vez — kick 808 longo
  OU sub/pedal 303 sustentado OU reese (707/sample). Os outros:
  encurtar decay (808/909 BD DECAY/TUNE), subir oitava, calar nos
  tempos do dono. 303-1 pedal grave + 303-2 linha acima é o
  layering canônico (`producao-pedal-grave-303`). TUNE do kick na
  tônica da roda (`producao-roda-de-notas` §4).
- **Ramos/produtores**: A schranz/hard (parede kick+pedal,
  `producao-schranz`, `producao-hard-150-158`), C DnB (sub/reese
  dono, 303 fora do grave), B minimal (um layer só, espaço).
- **Link**: kits Especiais `listed:true` por ramo no índice
  drum-kits (802 kits); stems `drums-808/909/707` + `bass`;
  esqueleto×camada em `producao-drums-808-909`.

## 3. Sidechain e ducking — no que o Reborn permite

- **Limite real**: o rack por máquina não tem compressor
  sidechain chaveado pelo kick. Não prometer "pump de DAW".
  O compressor do rack/Master é dinâmica, não ducking rítmico.
- **Equivalentes que funcionam**:
  1. **Ducking por pattern** (o principal): baixo/pedal cala ou
     encurta no tempo do kick — offbeat bass, gate curto, step
     vazio onde o BD bate. É o ducking histórico do techno.
  2. **Ducking por automação**: volume/cutoff da 303 ou do pad
     desce em arco a cada compasso desenhado no mapa (automação
     assimétrica 1–3 compassos, §7) — respira sem chave externa.
  3. **Ducking por filtro/PCF**: fechar cutoff nos tempos fortes
     tira energia do médio e abre espaço pro kick sem mexer no
     volume.
  4. **Arranjo**: tirar a camada que briga (metal para, máquina
     cala) — respiro estrutural (`producao-estrutura-automacao`).
- **Quando**: kick some atrás do baixo, drop sem impacto, groove
  "colado". Primeiro pattern, depois automação; compressor por
  último e nunca como substituto dos dois.
- **Ramos/produtores**: A hard (offbeat/pedal recortado), B
  techno clássico/minimal (espaço por arranjo), C DnB (sub cala
  no kick/snare do two-step).
- **Link**: stems `drums-808/909/707` para conferir onde o kick
  bate × `bass` onde o baixo cala; patterns `ia-patterns` com
  gate/step vazio.

## 4. EQ e filtro por máquina

- **Quando**: lama no grave-médio, 303 brigando com hats, kit de
  outro ramo entrando na faixa (uso cruzado da árvore).
- **Máquina/knob/FX**: primeiro o filtro da própria máquina —
  CUTOFF/RESONANCE da 303, TONE/DECAY de hats/snare 808/909/707;
  depois EQ do strip por máquina/voz e do Master (incl. M/S no
  Master Rack). Cortar antes de aumentar: tirar grave da 303-2
  quando o pedal é da 303-1; tirar médio do kick quando a 303
  mora ali. Cada máquina com sua faixa de frequência declarada.
- **Ramos/produtores**: todos; crítico no uso cruzado A×B×C e em
  kit intencional diferente por máquina (resolver na mix, nunca
  trocar o kit — `reborn-correcao-masterizacao-rbs`).
- **Link**: kits `listed:true` por ramo (o EQ muda por kit, medir
  por voz); stems por máquina para ouvir cada camada isolada.

## 5. Distorção e PCF

- **Quando**: acid sem mordida, hard sem parede, 303 limpa demais
  para o ramo. Distorção é caráter e também cola harmônica —
  distorce a nota, logo exige nota certa (`producao-roda-de-notas`
  QC: choque distorcido vira lama).
- **Máquina/knob/FX**: distorção do rack dedicado da 303 (antes
  do Master, nunca só no Master para "sujar tudo"); PCF como
  filtro programável/automatizado sobre a linha — varredura de
  PCF é o gesto acid quando o pattern é único. Dosar: distorção
  sobe com cutoff fechado para peso, abre com resonance para
  grito; automatizar os dois dessincronizados (§7).
- **Ramos/produtores**: A hard/schranz (parede), B acid (PCF +
  distorção como instrumento), C neuro (distorção no reese/707).
- **Link**: presets PCF/DIST registrados em `Midi/patterns.json`
  por pattern; stems `blip`/`bass-produtor` já com peso 1–5.

## 6. Delay e reverb (espaço)

- **Limite real**: delay é do rack por máquina; reverb não é
  assumido na build — se não estiver no rack, não inventar envio.
  Espaço se constrói com delay curto/dub e arranjo.
- **Quando**: 303 seca demais, breakdown sem profundidade, blip
  que precisa responder a si mesmo.
- **Máquina/knob/FX**: delay sincronizado ao BPM da máquina dona
  da linha (303-2/blip, hats), feedback contido para não embolar
  slide; delay pontuado (3/8) para groove, 1/4 para dub/techno
  clássico. Breakdown: aumentar feedback/mix e fechar cutoff —
  a cauda vira o pad. Nunca delay com grave sustentado brigando
  com o sub: filtrar a camada ou calar no drop.
- **Ramos/produtores**: B dub/techno clássico e acid (delay
  preenchendo sem embolar), A hard (delay curto percussivo), C
  liquid/halftime (espaço no breakdown).
- **Link**: preset de delay em `Midi/patterns.json`; stems
  `blip-produtor` para ouvir resposta; kit 707 com samples de
  espaço no índice drum-kits.

## 7. Automação

- **Quando**: sempre — é o que separa faixa viva de loop. Pattern
  único só funciona com arco de automação desenhado.
- **Máquina/knob/FX**: CUTOFF/RESONANCE/ENV MOD/DECAY/ACCENT das
  303, PCF, TUNE/DECAY de kick/toms, volume/mute por máquina,
  FX do rack. Regra: knob se move a cada 1–3 compassos,
  assimétrico (sobe num ritmo, desce noutro, pausa sem aviso),
  dessincronizado por máquina — nunca varredura idêntica a cada 8
  (`ia-producao-musical` §6, `producao-estrutura-automacao`).
  Escalas medidas: densa (milhares de eventos), arco sobre
  pattern único, ou pontual (~55–60 eventos escolhidos).
- **Ramos/produtores**: B acid/minimal (automação é a estrutura),
  A hard (automação de tensão sobre pedal), C DnB (filtro do
  reese/sub). Modelos medidos em `producao-estrutura-automacao`.
- **Link**: stems MIDI com automação de referência via
  `produtores-midi.json`; patterns `ia-patterns`.

## 8. Arranjo, tensão e clímax

- **Quando**: faixa plana, drop que não cai, clímax que não é
  único. Arranjo é técnica, não enfeite posterior.
- **Máquina/knob/FX**: mapa de compassos de troca por máquina
  ANTES de compor; frases 3/5/7/11/13 dessincronizadas; tensão =
  filtro abrindo + camada entrando + modulação +1/+2 da roda
  (`producao-roda-de-notas` §6); respiro = máquina cala/metal
  para; clímax único escalonado, uma máquina de cada vez, nunca
  todas juntas. Intro/outro longos de DJ quando a faixa é para
  mixar (~7 min, entrada/saída com tempo).
- **Ramos/produtores**: todos; clímax escalonado e fill sem
  repetir medidos em `producao-estrutura-automacao`; arco por
  ramo em `producao-hard-150-158`, `producao-dnb-two-step`,
  `producao-four-floor-melodico`.
- **Link**: stems `drums-*`/`bass-produtor` por seção; kits
  Especiais por ramo para a camada do clímax.

## 8b. Pré-mix referenciada no kick (gain staging, 28/12/2026)

- **Quando**: antes de qualquer masterização, para a faixa nascer
  com hierarquia e folga — master sem ar (tudo no topo, clipando)
  não se conserta no limiter, se conserta aqui. Ponto de partida
  medido, não receita: ouvido e estilo mandam no ajuste final.
- **Referência**: o kick dono do grave (lane 909 ou 808, §2) é o
  zero relativo. Com ele em **−10 dBFS de pico**, os demais nascem
  abaixo, em dB relativos ao kick:
  | Elemento no Reborn | Pico alvo | Relativo |
  |---|---|---|
  | Kick (909/808 dona do grave) | −10 dBFS | 0 |
  | Baixo/pedal (303-2, sub da outra bateria) | −12 | −2 |
  | Snare/clap (909/808) | −14 | −4 |
  | Lead/acid (303-1) | −14 | −4 |
  | Hi-hat, percussão, ride (808/909/707) | −16 a −18 | −6 a −8 |
  | Pad/textura (sampler/707, FX longo) | −20 | −10 |
  | Retornos de FX (delay/reverb dedicados) | −22 | −12 |
- **Master da pré-mix**: com tudo tocando no clímax, pico entre
  **−6 e −3 dBFS**. Essa folga é o espaço que a masterização por
  voz/bus/Master (§9) usa; pré-mix batendo 0 não tem o que
  masterizar, só o que achatar.
- **Mudou o kick, muda tudo junto**: kick em −8 em vez de −10
  sobe a tabela inteira +2 (baixo −10, snare/lead −12, hats −14
  a −16, pad −18, FX −20) e o master da pré-mix sobe junto —
  conferir se ainda sobra folga. Nunca subir um elemento isolado
  para "aparecer": lead sumido se resolve tirando médio do resto
  (§4, corte antes de boost), não empurrando o lead para cima do
  snare.
- **Baixo colado no kick**: em four-on-floor/psy o baixo mora no
  contratempo e anda colado no kick — os −2 dB relativos só
  funcionam porque os dois não batem juntos (§2, um dono do
  grave; §3, ducking por pattern). Baixo sobreposto ao kick no
  mesmo step pede mais distância ou ducking, não a tabela cega.
- **Como medir no Reborn**: render/mute por máquina e por lane
  (solo do kick, depois cada elemento), pico em dBFS por elemento
  no clímax; ajustar nível de voz/mixer da máquina, nunca o
  volume master para compensar. Registrar antes/depois junto do
  LUFS/TP final (§9). Pico ≠ loudness: sample com crest alto
  (snare estalado) pode bater −14 e soar menor que hat sustentado
  em −18 — conferir de ouvido e no espectro, tabela é largada.
- **Por ramo**: hard/schranz aceita kick mais dominante (baixo
  −3/−4 relativos, parede de hats mais baixa); DnB two-step pede
  snare mais perto do kick (−2/−3, snare é metade do groove);
  minimal/hipnótico vive de hats/percussão — subir −6 relativos
  no máximo, sem passar do lead. Desvio consciente se declara no
  QC da faixa; desvio por descuido é defeito.
- **Link**: §2 (dono do grave), §3 (ducking), §4 (médio do
  resto), §9 (masterização usa a folga); kits `listed:true` já
  masterizados por voz partem desta hierarquia — kit novo se
  confere contra ela antes de publicar.

## 9. Masterização por voz e por bus

- **Quando**: faixa pronta que não traduz fora do rack, kit
  diferente por máquina brigando, export que soa menor que a
  reprodução. Masterizar é o último passo, não o conserto da mix.
- **Máquina/knob/FX**: ordem — voz (strip/EQ/dinâmica por máquina
  e por lane) → bus da máquina → Master (preset de estilo +
  Master Rack: trim, sub clean, EQ M/S, stereo) → export. Kit
  escolhido é intencional: resolve-se na mix/master por voz,
  nunca trocando o kit. Preset salvo na faixa (.rbs guarda
  mastering; sem chunk = original). Export tem de renderizar o
  que a reprodução toca: kit de cada máquina + mastering escolhido.
- **Ramos/produtores**: todos; detalhe e presets em
  `reborn-masterizacao-voz-kits-mods` e
  `reborn-correcao-masterizacao-rbs`; espectro-alvo por ramo nas
  `producao-*` (ex. grave dominante 40–120 Hz no hard).
- **Link**: kits `listed:true` já masterizados por voz no pack;
  medir antes/depois (LUFS/TP/espectro) e registrar.

## 10. Psicologia de pista

- **Quando**: decidir o que a técnica faz com quem dança — toda
  técnica acima tem um efeito de pista ou é vaidade de estúdio.
- **Máquina/knob/FX**: expectativa e quebra (frase irregular,
  silêncio antes do drop), tensão/resolução (filtro + roda +1/+2
  → tônica firme), repetição com variação mínima (pattern único +
  automação), surpresa contida (uma camada nova por vez, clímax
  único), corpo (sub na tônica, um dono do grave), memória
  (motivo 303 curto que volta transformado). Base em
  `reborn-psicologia-musical` e `dj-dnb-psicologia-pista`.
- **Ramos/produtores**: A hard (pressão e catarse), B techno
  (hipnose e groove), C DnB (impacto e respiro). Produtores/DJs
  por família em `ia-hard-techno-produtores` e
  `ia-dnb-artistas-djs`.
- **Link**: stems por produtor (`produtores-midi.json`) para
  estudar onde a tensão mora; patterns `ia-patterns`.

## 11. QC de técnicas

- [ ] Um dono do grave por vez; kick/sub/pedal sem briga (§2)?
- [ ] Ducking por pattern/automação, sem prometer sidechain (§3)?
- [ ] Cada máquina com faixa de frequência; corte antes de boost?
- [ ] Distorção/PCF sobre nota certa da roda, dosados por ramo?
- [ ] Delay sincronizado, sem embolar slide nem brigar com sub?
- [ ] Automação assimétrica 1–3 compassos, dessincronizada (§7)?
- [ ] Mapa de arranjo com clímax único escalonado (§8)?
- [ ] Pré-mix referenciada no kick: hierarquia −2/−4/−8/−10/−12
      relativos e master −6 a −3 dBFS antes de masterizar (§8b)?
- [ ] Master por voz→bus→Master, kit intencional preservado,
      export = reprodução (§9)?
- [ ] Efeito de pista nomeável para cada técnica usada (§10)?

## 12. Referências cruzadas

- `producao-roda-de-notas` — irmã: tom, Camelot, modulação.
- `reborn-teoria-musical` — base teórica (§10 roda completa).
- `producao-techno-arvore` — mapa A/B/C; `ia-hard-techno` (A),
  `producao-techno-vertentes` (B), `ia-drum-and-bass` (C).
- `ia-producao-musical` §6 — regra de ouro anti-mecânica.
- `producao-estrutura-automacao`, `producao-drums-808-909`,
  `producao-pedal-grave-303`, `producao-acid-303` — transversais.
- `reborn-masterizacao-voz-kits-mods`,
  `reborn-correcao-masterizacao-rbs`, `reborn-psicologia-musical`.
- `ia-patterns` — geração de patterns e música completa.

## Bibliotecas conectadas (kits × MIDI stems × patterns)

1. Kits/samples: reborn-338-samples `drum-kits/` + índice drum-kits (802 kits, especiais por ramo `listed:true`), `ia-hard-kits` (196), `ia-dnb-kits` (250).
2. MIDI stems por máquina: reborn-338-samples `Midi/midi/` (bass/blip/drums + bass-produtor/blip-produtor/drums-808/909/707), índices `Midi/index.json`, `Midi/produtores-midi.json`, `Midi/stems-midi.json`.
3. Patterns: `ia-patterns` + receitas `producao-*` do corpus medido. Árvore: `producao-techno-arvore` (A hard `ia-hard-techno`, B `producao-techno-vertentes`, C `ia-drum-and-bass`); teoria `producao-roda-de-notas`/`reborn-teoria-musical`, técnicas `producao-tecnicas`.

### Correção rodada nos kits/mods + masterização (28/12/2026)

Medidos os 499 kits listados autorais (21.825 slots, 4.424 samples únicos):
antes, mediana relativa ao BD — snare −0,6, clap −0,4, hats −3,3, ride/crash
−3,2/−3,8, toms −2,0/−2,3, percussão −1,2. Tudo no nível do kick: a
hierarquia §8b não existia nos kits. Correção só por atenuação em
`treatment[0]` do índice (index-driven, sem mexer no app, BD intacto, voz
já abaixo do alvo intocada, comunidade não tocada): 19.343 slots corrigidos,
499/499 kits; depois snare −4 (DnB −2,5), hats −7 (hard −8, minimal −6),
ride/crash −8 (DnB/minimal −7), toms −6, percussão/noise −8. Soma de clímax
dos kits Especial por ramo: pico recuperado hard 4,2 dB, DnB 1,2, minimal
1,7, techno 2,3, acid 1,7 (RMS −0,3 a −2,6). Script idempotente
`scripts/premix_gain_staging.py` + relatório `drum-kits/premix-2026-12-28.json`
no reborn-338-samples. Masterização por estilo ajustada junto
(`reborn-masterizacao` §6.6). Ouvido do Elton no app é a prova final; voz que
sumir se resolve subindo o alvo do ramo no script, nunca voltando o kit todo.
