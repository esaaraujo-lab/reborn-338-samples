---
name: producao-dnb-pesado
description: "DnB pesado (darkstep/neurofunk/techstep/hardstep) — corpus medido da colecao, artistas mais bem avaliados, stems MIDI por maquina e receita Reborn 338; ramo C pesado da arvore de producao, conectado a kits x MIDI x patterns."
---

# producao-dnb-pesado — darkstep / neurofunk / techstep

Ramo C (DnB) da arvore (`producao-techno-arvore`), lado peso 5.
Estilo em profundidade: `ia-drum-and-bass`; pessoas: `ia-dnb-artistas-djs`;
kits: `ia-dnb-kits`; fusao hard: `ia-hard-drums-bass`; metodo/regra de
ouro: `ia-producao-musical`. Assinatura de estilo, nunca copia de faixa.

## Corpus medido (colecao, 21/12/2026)
- 590 faixas DnB analisadas por todas as partes; BPM mediano 140,
  111 a 160+, 91 a 170+, **99 pesadas a 165+ BPM**, 27 halftime ~85.
- Mods dominantes do corpus pesado: Orbit 2.0, Pitch Black Edition 2.0,
  Red Stripe - Drum & Bass, INFERNALIZER — kit escuro e parte do genero,
  nao enfeite: escolher kit Darkstep/Neurofunk do indice antes do pattern.
- Amen break detectavel (assinatura sd/bd densas sem four-floor) e
  evidência forte de DnB/jungle a 140+ (regra em `ia-estilos`).

## Artistas de referencia (peso 5) e stems
Stems MIDI originais no estilo, 8 compassos, por maquina (303-2 grave,
303-1 stab/blip, drums 808/909/707) no banco `Midi/midi/` do
reborn-338-samples, indice `Midi/stems-midi.json`:
Noisia, Mefjus, Phace, Black Sun Empire, Ed Rush & Optical, Bad Company,
Dom & Roland, Dillinja (base) + **Technical Itch, Dylan, Limewax,
Current Value, Spor, Evol Intent, Counterstrike, Billain, Audio,
Dieselboy, Concord Dawn, State of Mind, Optiv & BTK, Maztek, Prolix,
Jade, Misanthrop, Neonlight, Katharsys, The Panacea, Forbidden Society,
Gydra, Pythius, The Upbeats** (madrugada 21/12/2026, 120 stems novos).
Familia `dnb-pesado`: 174 BPM, pedal 72%, slide 58%, accent 38%.

## Receita Reborn
- **909 dona do kick**: two-step bd 0/10 (+ sincope 6/13 com parcimonia),
  snare 4/12, hats retos; um kick dono do grave por secao.
- **808 camada**: ghost snare 7/15, hats contratempo, tom curto — nunca
  segundo kick brigando pelo sub.
- **707 cola/metal**: hats impares, tom/cowbell como percussao industrial.
- **303-2 grave**: pedal reese frigio, cutoff ~40, reso ~78, distorcao
  dedicada so nela; sub mono abaixo de 120 Hz na masterizacao DnB.
- **303-1**: stab bII-i uma oitava acima, resposta curta, delay dedicado.
- Estrutura: frases 3/5/7/11/13 dessincronizadas por maquina, respiro
  antes do drop, climax unico escalonado, knobs assimetricos 1-3
  compassos, QC medindo gaps multiplos de 8 por maquina (alvo zero).
- Masterizacao: preset Drum and Bass, teto -1,0 dBTP, strips por canal
  e por voz (909 BD punch/SD snap, 808 fora do sub com HPF).

## Kits x MIDI x patterns
Kits: indice `drum-kits/index.json` (Darkstep/Neurofunk/Hard DnB,
`listed:true`; kit novo entra pelo indice, sem mexer nos apps).
MIDI: stems acima + `Midi/produtores-midi.json`. Patterns: `ia-patterns`
(two-step/halftime) e `producao-dnb-two-step`.

## Autoalimentacao
Toda faixa/mod/kit novo neste ramo devolve o aprendizado para esta skill
(artista, kit que combinou, medida de QC) e registra na
`skill-master-reborn`; a madrugada diaria busca artistas novos, gera
stems e cataloga aqui e em `ia-dnb-artistas-djs`.
