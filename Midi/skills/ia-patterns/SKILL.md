---
name: ia-patterns
description: "Gera patterns E música completa para o editor de pattern (Passo 6 do plano de interação) — 303, 808, 909 e sampler. Não gera só pattern avulso: gera a faixa inteira — patterns + a ALTERNÂNCIA deles (ordem, variação, fill, arranjo)."
---

# ia-patterns — Motor de geração de patterns e MÚSICA COMPLETA (Reborn 338)

Gera patterns E música completa para o editor de pattern (Passo 6 do plano de interação) — 303, 808, 909 e sampler. Não gera só pattern avulso: gera a faixa inteira — patterns + a ALTERNÂNCIA deles (ordem, variação, fill, arranjo).

## Princípio: OFFLINE-FIRST

- A base é o gerador LOCAL (Rust nativo e/ou Python, sem API): funciona sem rede, sem login, sem chave.
- API free sem login (ex.: Pollinations texto, sem chave) é só SUGESTÃO opcional online, atrás de uma opção desligada por padrão. Nunca é obrigatória.
- Nada que exija login ou chave. O motor é só para standalone e web — o VST NÃO tem IA (decisão de produção, 04/12 11:39).

## O gerador local

- **Markov:** cadeia treinada nos patterns da própria música + corpus; gera notas/passos prováveis, não aleatórios puros.
- **Ritmos euclidianos (Bjorklund):** distribui k batidas em n passos — para 808/909 (bombo, caixa, hats).
- **Escalas:** 37 escalas (como o GENERATE do ORB-338X) + todas as teclas; notas geradas sempre dentro da escala escolhida.
- **GENERATE / ALTER / SHIFT (como o ORB-338X):** GENERATE escreve um pattern novo na escala (down, up, accent, slide, nota, com pausas); ALTER muda o pattern que já existe; SHIFT desloca -2/-1/aleatório/+1/+2 passos. RESET volta ao início; UNDO/REDO percorrem as mudanças.
- **Seed determinística:** mesma seed → mesmo pattern. Obrigatória para testes.

## Música completa (arranjo), não só pattern avulso

- O motor gera a FAIXA INTEIRA: patterns de cada instrumento + a ALTERNÂNCIA deles — ordem dos patterns, variação a cada repetição (ALTER leve), fill no fim de 4/8 compassos, estrutura (intro / desenvolvimento / quebra / fim).
- Saída: cadeia de patterns (song mode) com variações e fills, pronta para tocar do início ao fim.
- Controles: estrutura, duração (compassos), densidade de variação, frequência de fill, seed.

## Referência: Meggy (Reborn AI)

- A "Reborn AI" tem como referência a Meggy, no repo `esaaraujo-lab/gdi_server` (`gdi-meggy.js`, ApiService, builds desktop/native, plano de evolução) — o agente que implementar o motor lê esse repo antes de desenhar a integração.
- O motor local (Markov / euclidiano / escalas) é a base; a Meggy é referência de arquitetura/serviço, não dependência — o gerador funciona sem ela e sem rede.

- `PluginPattern` (notas 303) / steps de bateria (808/909) / slices do sampler. Sempre válido: 16 passos, notas na escala, valores dentro dos limites do instrumento.
- Nunca inventa instrumento, mod ou parâmetro fora do pattern.

## Aceite

- Gera pattern válido offline (rede desligada) para 303, 808 e 909.
- Mesma seed, mesmo pattern (teste com seed fixa).
- Sugestão online só com a opção ligada e com rede; sem rede, cai para o local sem erro.

## Procedimento de uso e aceite

1. Escolher instrumento, escala, densidade e seed; GENERATE para pattern novo, ALTER/SHIFT para variar o existente.
2. Música completa: definir estrutura/duração/fills e gerar a cadeia de patterns do song mode.
3. Aceite: válido offline (16 passos, na escala), mesma seed = mesmo pattern, online só como sugestão opt-in.
4. Integrações: `ia-pattern` (standalone + web); VST sem IA.

## Relacionadas

- `ia-pattern` — integração standalone + web.
- `ia-master` — roteamento.
- `ia-estilos` — escalas/estilos.
