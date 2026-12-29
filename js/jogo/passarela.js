// Raccoon.ml: a Passarela do Mangue, o nível avançado. Uma passarela de madeira que entra no mangue à noite, com treze
// etiquetas de espécime penduradas nos postes, em cinco trechos. Cada etiqueta abre quando a pessoa termina o mundo de que ela
// depende, em qualquer ordem. O progresso fica em estado().avancado: não entra na ordem das lições, nos carimbos, no
// percentual nem no certificado.
import { t, tx, L, getLang } from './i18n.js';
import { h, limpar, rico, icone, bicho, cena } from './ui.js';
import * as E from './estado.js';
import { cursoCompleto } from './certificado.js';

const BASE = new URL('../../conteudo/avancado/', import.meta.url);
const pega = async u => { const r = await fetch(new URL(u, BASE)); if (!r.ok) throw new Error(u); return r.json(); };
export const carregarIndice = () => pega('indice.json');
const guardadas = new Map();
export async function carregarMissao(id) {
  if (!guardadas.has(id)) guardadas.set(id, await pega(`${id}.json`));
  return guardadas.get(id);
}

const mundoDe = (C, m) => C.mundos.find(x => x.numero === m.mundo);
const idsDe = w => [...w.licoes, w.desafio];
const jaMexeu = id => { const r = E.estado().avancado[id]; return !!(r && (r.concluida || r.passo > 0)); };
// Abre com o mundo ligado (ou com o curso inteiro). Uma missão começada nunca volta a fechar.
export const aberta = (C, m) => jaMexeu(m.id) || cursoCompleto(C) || idsDe(mundoDe(C, m)).every(id => E.estado().licoes[id]?.concluida);
const feita = id => !!E.estado().avancado[id]?.concluida;
export function contagem(C) {
  const ms = C.avancado.missoes;
  return { total: ms.length, feitas: ms.filter(m => feita(m.id)).length, abertas: ms.filter(m => aberta(C, m)).length };
}
const proxima = C => C.avancado.missoes.find(m => aberta(C, m) && !feita(m.id)) || null;
const falta = (C, m) => {
  const w = mundoDe(C, m), ids = idsDe(w);
  return { n: ids.filter(id => E.estado().licoes[id]?.concluida).length, total: ids.length, numero: w.numero };
};
const primeira = C => C.avancado.missoes.map(m => m.mundo).sort()[0];
const situacao = (C, c) => c.feitas === c.total ? L(`As ${c.total} etiquetas catalogadas`, `All ${c.total} tags catalogued`)
  : c.feitas ? h('span', {}, h('b', {}, L(`${c.feitas} de ${c.total} catalogadas`, `${c.feitas} of ${c.total} catalogued`)), ' · ', h('b', {}, L(`${c.abertas} abertas`, `${c.abertas} open`)))
    : c.abertas ? L(`${c.abertas} de ${c.total} etiquetas abertas`, `${c.abertas} of ${c.total} tags open`)
      : L(`${c.total} etiquetas. A primeira abre no Mundo ${primeira(C)}.`, `${c.total} tags. The first opens with World ${primeira(C)}.`);

const NOME = () => L('A Passarela do Mangue', 'The Mangrove Boardwalk');
const SELO = () => L('Nível avançado', 'Advanced level');
const ceu = () => h('div', { class: 'pm-ceu', 'aria-hidden': 'true' },
  h('img', { class: 'so-d', src: 'img/passarela/noite-d.svg', alt: '', width: 1440, height: 520, decoding: 'async' }),
  h('img', { class: 'so-m', src: 'img/passarela/noite-m.svg', alt: '', width: 720, height: 640, decoding: 'async' }));

// ---------- entrada na página inicial ----------
export function entrada(C) {
  if (!C.avancado.missoes.length) return null;
  return h('section', { class: 'pm-entrada', 'aria-labelledby': 'pm-e' }, ceu(),
    h('div', { class: 'pm-entrada-txt' },
      h('p', { class: 'pm-selo' }, SELO()),
      h('h2', { id: 'pm-e' }, NOME()),
      h('p', {}, L('Depois do laboratório, a passarela entra no mangue à noite: treze casos para resolver escrevendo código, com XGBoost, LightGBM, DBSCAN e Isolation Forest.', 'Past the lab, the boardwalk goes into the mangrove at night: thirteen cases to solve by writing code, with XGBoost, LightGBM, DBSCAN and Isolation Forest.')),
      h('p', { class: 'pm-sit' }, situacao(C, contagem(C))),
      h('a', { class: 'btn alt', href: '#/passarela' }, L('Descer para a passarela', 'Go down to the boardwalk'))));
}

// ---------- o lugar ----------
const miniatura = id => h('div', { class: 'cena', 'aria-hidden': 'true' }, h('img', { src: `img/passarela/${id}.svg`, alt: '', width: 560, height: 420, decoding: 'async' }));

function etiqueta(C, m, k) {
  const ok = feita(m.id), livre = aberta(C, m), meio = !ok && (E.estado().avancado[m.id]?.passo || 0) > 0;
  const f = falta(C, m);
  const estado = ok ? [h('span', { class: 'visualmente-oculto' }, L('Catalogada', 'Catalogued'))] : meio ? [L('Continue de onde parou', 'Pick up where you left off')] : livre ? [L(`Aberta · ${m.minutos} min`, `Open · ${m.minutos} min`)]
    : [L('Fechada · ', 'Locked · '), h('b', {}, L(`Mundo ${f.numero}: ${f.n}/${f.total}`, `World ${f.numero}: ${f.n}/${f.total}`))];
  const corpo = [
    h('span', { class: 'pm-cordao', 'aria-hidden': 'true' }),
    h('span', { class: 'pm-tag' },
      h('span', { class: 'pm-furo', 'aria-hidden': 'true' }),
      h('span', { class: 'pm-n', 'aria-hidden': 'true' }, `Nº ${m.id.slice(1)}`),
      meio ? h('span', { class: 'pm-fita', 'aria-hidden': 'true' }) : null,
      h('span', { class: 'pm-cena' }, miniatura(m.id), livre ? null : h('span', { class: 'pm-cadeado', 'aria-hidden': 'true' }, icone('cadeado'))),
      ok ? h('span', { class: 'pm-carimbo', 'aria-hidden': 'true' }, L('catalogado', 'catalogued')) : null,
      h('span', { class: 'pm-texto' },
        h('b', { class: 'pm-titulo' }, tx(m.titulo)),
        h('span', { class: 'pm-estado' }, ...estado),
        h('span', { class: 'pm-resumo', id: `pr-${m.id}` }, tx(m.resumo))))];
  return h('li', { class: `pm-item g${k % 3} ${ok ? 'feita' : ''} ${meio ? 'meio' : ''} ${livre ? 'livre' : 'trancada'}` },
    livre ? h('a', { href: `#/passarela/${m.id}`, 'aria-describedby': `pr-${m.id}` }, ...corpo) : h('div', { class: 'pm-corpo' }, ...corpo));
}

export function telaPassarela(C, raiz, rodape) {
  const av = C.avancado, c = contagem(C), prox = proxima(C);
  const por = Object.fromEntries(av.missoes.map(m => [m.id, m]));
  limpar(raiz).append(h('article', { class: 'passarela' },
    h('header', { class: 'pm-topo' }, ceu(),
      h('div', { class: 'pm-abre' },
        h('a', { class: 'voltar', href: '#/' }, '← ', t('voltarMapa')),
        h('p', { class: 'pm-selo' }, SELO()),
        h('h1', { tabindex: '-1' }, NOME()),
        h('p', { class: 'pm-lead' }, L('Aqui não tem ordem. Cada etiqueta é um caso inteiro, e você escreve as funções que o resolvem; o jogo confere em dados que você não vê.', 'There is no order here. Each tag is a whole case, and you write the functions that solve it; the game checks them on data you do not see.')),
        h('p', { class: 'pm-sit' }, situacao(C, c)),
        h('nav', { class: 'pm-atalhos', 'aria-label': L('Trechos da passarela', 'Boardwalk stretches') }, av.trechos.map((tr, k) => h('button', { type: 'button', class: 'pm-atalho', onclick: () => { const alvo = document.getElementById(`pt-${k}`); alvo?.scrollIntoView({ behavior: 'smooth', block: 'start' }); alvo?.focus({ preventScroll: true }); } }, tx(tr.nome)))))),
    h('p', { class: 'pm-regra' }, L('Uma etiqueta abre quando você termina o mundo de que ela depende. Dá XP na primeira vez. O certificado e os carimbos continuam só com os 18 mundos.', 'A tag opens when you finish the world it depends on. It gives XP the first time. The certificate and the stamps still rest on the 18 worlds alone.')),
    h('div', { class: 'pm-tabuas' },
      av.trechos.map((tr, k) => h('section', { class: `pm-trecho t${k + 1}`, 'aria-labelledby': `pt-${k}` },
        h('h2', { class: 'pm-placa', id: `pt-${k}`, tabindex: '-1' }, tx(tr.nome)),
        h('div', { class: 'pm-corrimao', 'aria-hidden': 'true' }),
        h('ol', { class: 'pm-lista' }, tr.missoes.map((id, i) => etiqueta(C, por[id], i))))))), rodape);
  // o mão-pelada fica no corrimão, em cima da próxima etiqueta
  if (prox) { const li = raiz.querySelector(`a[href="#/passarela/${prox.id}"]`)?.closest('li'); li?.classList.add('atual'); li?.querySelector('a')?.setAttribute('aria-current', 'step'); li?.prepend(bicho('raccoon', 'pm-raccoon')); }
  rodape.classList.add('rodape-noite');
}

// ---------- coleção e caderno ----------
export function secaoColecao(C) {
  if (!C.avancado.missoes.length) return null;
  const c = contagem(C), tudo = c.feitas === c.total;
  return h('section', { class: 'pm-colecao', 'aria-labelledby': 'pc-t' },
    h('span', { class: `carimbo ${tudo ? 'ganho' : ''}`, 'aria-hidden': 'true' }, icone('estrela')),
    h('div', {}, h('p', { class: 'pm-selo' }, SELO()), h('h2', { id: 'pc-t' }, NOME()),
      h('p', {}, situacao(C, c), '. ', L('Esta conta é separada: não muda os carimbos nem o certificado.', 'This count is separate: it does not change the stamps or the certificate.')),
      h('a', { class: 'btn alt mini', href: '#/passarela' }, L('Ir para a passarela', 'Go to the boardwalk'))),
    h('ol', { class: 'pc-tags' }, C.avancado.missoes.map(m => {
      const ok = feita(m.id);
      return h('li', { class: ok ? 'ok' : '' }, h('span', { 'aria-hidden': 'true' }, m.id.slice(1)), h('span', { class: 'visualmente-oculto' }, `${tx(m.titulo)}${ok ? L(', catalogada', ', catalogued') : L(', por catalogar', ', not catalogued yet')}`));
    })));
}

export function secaoCaderno(C) {
  const feitas = C.avancado.missoes.filter(m => feita(m.id));
  if (!feitas.length) return null;
  const corpo = h('div', {}, h('p', { class: 'vazio-txt' }, L('Abrindo as anotações…', 'Opening the notes…')));
  Promise.all(feitas.map(m => carregarMissao(m.id))).then(ds => {
    const termos = ds.flatMap(d => (d.cartoes || []).filter(x => x.termo).map(x => x.termo));
    limpar(corpo).append(termos.length ? h('dl', { class: 'termos' }, termos.flatMap(x => [h('dt', {}, tx(x.termo)), h('dd', {}, tx(x.def))])) : '',
      h('ul', { class: 'regras' }, ds.map(d => rico(d.diario, 'li'))));
  }).catch(() => limpar(corpo).append(h('p', {}, t('erroCarregar'))));
  return h('section', { class: 'caderno-mundo caderno-noite' }, miniatura(feitas.at(-1).id), h('h2', {}, `${SELO()} · ${NOME()}`), corpo);
}

// ---------- rascunhos: o código da pessoa fica só neste aparelho, separado do progresso ----------
const CH = 'raccoon-ml:rascunhos';
const ler = () => { try { return JSON.parse(localStorage.getItem(CH)) || {}; } catch { return {}; } };
const grava = o => { try { localStorage.setItem(CH, JSON.stringify(o)); } catch { /* sem armazenamento: o rascunho não é guardado */ } };
const chave = (tipo, id) => `${tipo}:${getLang()}:${id}`;
export const rascunhos = {
  ler: id => ler()[chave('r', id)] ?? null,
  guardar: (id, codigo) => { const o = ler(); if (codigo == null) delete o[chave('r', id)]; else o[chave('r', id)] = codigo.slice(0, 20000); grava(o); },
  aceito: id => ler()[chave('ok', id)] ?? null,
  aceitar: (id, codigo) => { const o = ler(); o[chave('ok', id)] = codigo.slice(0, 20000); o[chave('r', id)] = o[chave('ok', id)]; grava(o); },
  apagar: () => { try { localStorage.removeItem(CH); } catch { /* sem armazenamento */ } },
};
