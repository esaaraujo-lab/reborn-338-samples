# Kit inicial — sampler 3-M4T1C (Hard Techno)

Fonte: pasta **"Hard Techno"** no drive compartilhado (Google Drive),
todos os arquivos abaixo estão DENTRO dessa pasta. Montado em 05/12/2026.
Formato: WAV estéreo 24-bit, 44,1 kHz — carrega direto no sampler.

Pronto para embutir: estes WAVs são a matéria-prima do kit padrão
(ordem do Elton, 05/12 15:28 — música nova abre com o kit já carregado,
sem LOAD). O empacotamento no app é outra frente; nenhum .rbse foi montado aqui.

## Lanes preenchidas (7 de 11)

| Lane | Arquivo | Original no Drive | Pack de origem | Link |
|---|---|---|---|---|
| BD | BD.wav | RK_HTK2_Kick_01.wav | Riemann.Kollektion.Riemann.Hard.Techno.Kicks.2.WAV | https://drive.google.com/file/d/1qcwYDBU2upEN5htpuNKhnoCphJN-1QQj/view?usp=drivesdk |
| SD | SD.wav | HGT_Drum_Snare_One_Shot_Vresh.wav | Black.Octopus.Sound.Hard.Groove.Techno.By.Blackwarp.WAV | https://drive.google.com/file/d/1v8nbjWRlGOplo7ulAaqqIFB1OGI2W4qx/view?usp=drivesdk |
| CP | CP.wav | HGT_Drum_Clap_One_Shot_Formed.wav | Black.Octopus.Sound.Hard.Groove.Techno.By.Blackwarp.WAV | https://drive.google.com/file/d/15d7mehloCoaJQ2-jTcn47Q-OMmCDFbUC/view?usp=drivesdk |
| CH | CH.wav | HGT_Drum_Hat_Closed_One_Shot_Faktum.wav | Black.Octopus.Sound.Hard.Groove.Techno.By.Blackwarp.WAV | https://drive.google.com/file/d/1BZxjrOQBbxzLJmY5tUHHq-DW_27tlzGw/view?usp=drivesdk |
| OH | OH.wav | HGT_Drum_Hat_Open_One_Shot_Lampah.wav | Black.Octopus.Sound.Hard.Groove.Techno.By.Blackwarp.WAV | https://drive.google.com/file/d/1oOoTmMuO69rlN0AfcSipHZhsUFI0N5XP/view?usp=drivesdk |
| CC | CC.wav | HGT_Drum_Crash_One_Shot_Pret.wav | Black.Octopus.Sound.Hard.Groove.Techno.By.Blackwarp.WAV | https://drive.google.com/file/d/1R1jllj8Js-LlGArOtUk9k4UBVarPE154/view?usp=drivesdk |
| RC | RC.wav | HGT_Drum_Ride_One_Shot_Lettuce.wav | Black.Octopus.Sound.Hard.Groove.Techno.By.Blackwarp.WAV | https://drive.google.com/file/d/12K6yEnfvMbAApJgijrgXeGpxmSxyr91g/view?usp=drivesdk |

Verificação (python `wave`, todos abrem sem erro): BD 0,41s; SD 0,65s;
CP 0,37s; CH 0,14s; OH 0,51s; CC 3,43s; RC 1,71s.

## Lanes vazias (4 de 11) — falta na biblioteca

| Lane | Motivo |
|---|---|
| LT | Sem tom one-shot na biblioteca |
| MT | Sem tom one-shot na biblioteca |
| HT | Sem tom one-shot na biblioteca |
| RS | Sem rimshot one-shot na biblioteca |

Como foi verificado: pastas de one-shots de ~20 packs navegadas
(Riemann 1/3/4/7, Industrial Strength, SINEE, Whitenoise, Delectable,
Black Octopus, DOHT Schranz, VERKNIPT, Teknovault, SubSonic, Audentity,
Beatport Rage, Bluezone) + buscas globais filtradas por `mimeType =
audio/x-wav` com `name contains 'Tom'` e `'Rim'`. Os one-shots de tom e
rimshot que existem no Drive estão nas pastas dos cursos (Go Hero, Mr.
Bill, Make Music Now, Born To Produce) — FORA da pasta "Hard Techno" —
e por isso não entraram no kit. Os únicos arquivos "Toms" dentro da
biblioteca são coleções de 56–87 MB (vários toms num arquivo só), não
one-shots; cortar pedaço deles está fora do escopo.

Para completar: o Elton pode mandar os toms/rimshot da biblioteca do PC
dele, ou escolher um substituto percussivo — nada foi inventado aqui.
