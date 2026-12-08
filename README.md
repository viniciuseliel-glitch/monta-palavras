> **Este jogo mudou:** agora faz parte do [Jogos ao Vivo](https://github.com/viniciuseliel-glitch/jogos) (site e servidor únicos). O site antigo só redireciona para https://viniciuseliel-glitch.github.io/jogos/monta-palavras/

# Monta-Palavras ao Vivo

Jogo multiplayer em tempo real, feito para celular: todo mundo recebe **as mesmas 7 letras** e tenta montar
o máximo de palavras (3 letras ou mais) em 2 minutos. Você vê ao vivo quantas palavras os outros têm (nunca quais).

- **Página** (`docs/`): GitHub Pages, instalável como app (PWA).
- **Servidor** (`server/`): Node no mini PC, recebe os jogadores via PeerJS (WebRTC) — não precisa abrir porta.
  A lista de palavras válidas da rodada fica só no servidor.

## Regras
- Toque nas letras (ou digite no teclado) para montar a palavra; Enter envia, espaço embaralha, Backspace apaga.
- Acentos não importam. A palavra precisa estar no dicionário.
- Pontos por tamanho: 3 = 10, 4 = 20, 5 = 35, 6 = 55, 7 letras = 100. +5 para quem achar uma palavra primeiro.
- Toda rodada tem uma palavra que usa as 7 letras. No fim aparecem as palavras que ninguém achou.
- 5 rodadas por partida: pódio e pontos zerados.
- Quem fica 3 min sem jogar é desconectado; ao voltar para a página reconecta sozinho e as palavras continuam lá.

## Rodadas
`server/rodadas.json` é gerado por `tools/montar-rodadas.mjs`: as palavras de 7 letras vêm do banco temático do
Palavra Secreta e as sub-palavras do dicionário `wbrazilian` do Debian (`/usr/share/dict/brazilian`).
Só entram rodadas com 25 a 220 palavras possíveis (359 rodadas).

## Rodar o servidor
```
cd server
npm install
npm start            # PEER_ID padrão: monta-palavras-srv-h3k8vd
npm test             # confere as rodadas
```
Teste local: `DEBUG=1 PEER_ID=algum-id-teste RODADAS=2 RODADA_S=90 node server.js` e abra a página com `?srv=algum-id-teste`
(`&perfil=2` simula outro jogador no mesmo navegador).

## Publicar mudanças na página
O Pages guarda cache por 10 min: ao mudar CSS/JS, aumente o `?v=N` no `docs/index.html`. Ícones: `python tools/icones.py`.
