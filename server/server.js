// Servidor do Monta-Palavras: roda no mini PC e recebe os jogadores via PeerJS.
import fs from 'node:fs';
import { ServidorPeer } from './rede.js';
import { Sala } from './jogo.js';

const PEER_ID = process.env.PEER_ID || 'monta-palavras-srv-h3k8vd';
const banco = JSON.parse(fs.readFileSync(new URL('./rodadas.json', import.meta.url), 'utf8'));
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);
const sala = new Sala(banco); // uma única partida para todo mundo
log(`${banco.length} rodadas prontas`);

new ServidorPeer(PEER_ID, {
  onConexao(cliente) {
    let dentro = false;
    let visto = Date.now();
    const vigia = setInterval(() => { if (Date.now() - visto > 20000) cliente.fechar(); }, 5000);
    cliente.onMensagem = (msg) => {
      visto = Date.now();
      if (!msg || typeof msg.t !== 'string') return;
      if (msg.t === 'ping') return cliente.enviar({ t: 'pong', c: msg.c });
      if (msg.t === 'entrar') {
        if (dentro) return;
        if (sala.online().length >= 80) { cliente.enviar({ t: 'erro', texto: 'Jogo lotado, tente daqui a pouco.' }); return cliente.fechar(); }
        dentro = true;
        sala.entrar(cliente, msg);
        log(`+ ${cliente.jogador.nome} (${sala.online().length} online)`);
        return;
      }
      if (dentro) sala.receber(cliente, msg);
    };
    cliente.onFechar = () => {
      clearInterval(vigia);
      if (dentro) { sala.sair(cliente); log(`- ${cliente.jogador?.nome} saiu`); }
    };
  },
});

process.on('uncaughtException', (e) => log('erro não tratado:', e));
process.on('SIGTERM', () => process.exit(0));
