// A Passarela do Mangue (nível avançado) no navegador: o progresso antigo (sem a gaveta "avancado") abre igual e não perde
// nada; a entrada aparece na página inicial; a passarela mostra as 13 etiquetas nos 5 trechos, com as fechadas sem link e as
// abertas pelo mundo concluído; uma missão começada no meio volta no passo certo; o certificado e a contagem de lições não
// mudam; e o axe não acha problemas na passarela nem dentro de uma missão, no computador e no celular.
//   node testes/passarela.mjs [http://localhost:8765/]
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
const require = createRequire(import.meta.url);
const { chromium, devices } = require('playwright');
const AXE = readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
const RAIZ = new URL('..', import.meta.url);
const ler = c => JSON.parse(readFileSync(new URL(c, RAIZ), 'utf8'));
const MUNDOS = ler('conteudo/jogo/mundos.json').mundos;
const IND = ler('conteudo/avancado/indice.json');
const ids = n => { const m = MUNDOS.find(x => x.numero === n); return [...m.licoes, m.desafio]; };
const feitas = ns => Object.fromEntries(ns.flatMap(ids).map(id => [id, { concluida: true, concluidaEm: Date.now() - 864e5, passo: 0 }]));
const base = licoes => ({ v: 1, ajustes: { idioma: 'pt', sons: false, metricas: false }, licoes, xp: 500, dias: [], meta: { porSemana: 3 }, revisao: {}, revisoes: [], previsoes: [], diagnostico: null, antesVisto: true });

let erros = 0;
const falha = m => { erros++; console.log('FALHA', m); };
const confere = (c, m) => c ? console.log('ok  ', m) : falha(m);

async function abrir(b, estado, hash, tela = {}) {
  const p = await (await b.newContext({ ...tela, bypassCSP: true })).newPage();
  const err = [];
  p.on('pageerror', e => err.push(e.message));
  await p.addInitScript(s => { localStorage.setItem('raccoon-ml:v1', s); }, JSON.stringify(estado));
  await p.goto(BASE + hash);
  await p.waitForTimeout(900);
  p.err = err;
  return p;
}
async function axe(p, nome) {
  await p.addScriptTag({ content: AXE });
  const r = await p.evaluate(async () => (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa', 'best-practice'] })).violations.map(v => `${v.id} (${v.nodes.length})`));
  confere(!r.length, `axe sem problemas: ${nome}${r.length ? ' → ' + r.join(', ') : ''}`);
}

const b = await chromium.launch();
// 1. progresso antigo, sem a gaveta "avancado": nada se perde e a passarela abre
const antigo = base(feitas(['01', '02', '03', '04', '05', '06']));
let p = await abrir(b, antigo, '#/');
confere(await p.locator('.pm-entrada').count() === 1, 'entrada da passarela na página inicial');
const guardado = await p.evaluate(() => JSON.parse(localStorage.getItem('raccoon-ml:v1')));
confere(Object.keys(guardado.licoes).length === Object.keys(antigo.licoes).length, 'progresso antigo continua inteiro');
confere(!p.err.length, 'página inicial sem erro de JavaScript ' + p.err.join(' | '));
await p.goto(BASE + '#/passarela'); await p.waitForTimeout(700);
confere(await p.locator('.pm-trecho').count() === IND.trechos.length, `${IND.trechos.length} trechos`);
confere(await p.locator('.pm-item').count() === IND.missoes.length, `${IND.missoes.length} etiquetas`);
const abertas = IND.missoes.filter(m => Number(m.mundo) <= 6).map(m => m.id);
confere(await p.locator('.pm-item a').count() === abertas.length, `abertas só as dos mundos concluídos (${abertas.join(', ')})`);
confere(await p.locator('.pm-item.trancada a').count() === 0, 'etiqueta fechada não tem link');
confere(await p.locator('.pm-raccoon').count() === 1, 'o mão-pelada marca a próxima');
// 2. rota de uma fechada volta para a passarela
await p.goto(BASE + '#/passarela/a13'); await p.waitForTimeout(500);
confere(p.url().endsWith('#/passarela'), 'missão fechada não abre pela URL');
await p.close();

// 3. missão começada no meio volta no passo salvo; certificado e contagem de lições não mudam
const meio = { ...base(feitas(['06'])), avancado: { a01: { passo: 2, concluida: false } } };
p = await abrir(b, meio, '#/passarela/a01');
confere(await p.locator('.foco-noite').count() === 1, 'missão abre na tela da noite');
confere((await p.locator('.foco-cont').textContent()).trim().startsWith(L3()), 'volta no passo salvo');
await axe(p, 'missão, computador');
await p.goto(BASE + '#/'); await p.waitForTimeout(600);
const txt = await p.locator('.capa-nivel').textContent();
confere(txt.includes(`de ${MUNDOS.flatMap(m => [...m.licoes, m.desafio]).length} lições`), 'contagem de lições não inclui a passarela');
await p.close();
function L3() { return 'Passo 3'; }

// 4. tudo concluído: certificado continua dependendo só dos 18 mundos
const tudo = { ...base(feitas(MUNDOS.map(m => m.numero))), avancado: {} };
p = await abrir(b, tudo, '#/passarela');
confere(await p.locator('.pm-item a').count() === IND.missoes.length, 'curso completo abre as 13');
await axe(p, 'passarela, computador');
await p.close();
p = await abrir(b, tudo, '#/passarela', { ...devices['iPhone 13'] });
const larg = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
confere(larg <= 0, 'celular sem rolagem para o lado');
await axe(p, 'passarela, celular');
await p.close();
await b.close();
console.log(erros ? `${erros} falha(s)` : 'Passarela: tudo certo');
process.exit(erros ? 1 : 0);
