// Raccoon.ml: roda o Python (Pyodide) fora da página. Um laço infinito não trava a tela: o jogo encerra este worker e abre outro.
// O Pyodide e as bibliotecas vêm do jsDelivr, só quando a pessoa abre a primeira missão com código.
// O código da pessoa não alcança a rede nem a página: o módulo "js" do Python recebe um objeto quase vazio.
const BASE = 'https://cdn.jsdelivr.net/pyodide/v0.27.2/full/';
importScripts(BASE + 'pyodide.js');

// Conjuntos por assunto: o scikit-learn traz o numpy e o scipy junto; o pandas só quando a missão lê tabela.
const CONJUNTOS = {
  numpy: { nomes: ['numpy'] },
  pandas: { nomes: ['numpy', 'pandas'] },
  sklearn: { nomes: ['numpy', 'pandas', 'scikit-learn'] },
  // nível avançado: só as missões de boosting baixam estes (uns 6 MB cada)
  xgboost: { nomes: ['numpy', 'pandas', 'scikit-learn', 'xgboost'] },
  lightgbm: { nomes: ['numpy', 'pandas', 'scikit-learn', 'lightgbm'] },
};
let pronto = null, rodar = null;
const carregados = new Set();

async function iniciar() {
  const py = await loadPyodide({ indexURL: BASE, jsglobals: { setTimeout: (...a) => setTimeout(...a), clearTimeout: n => clearTimeout(n), Object } });
  const txt = await (await fetch(new URL('preludio.py', self.location.href))).text();
  const ns = py.globals.get('dict')();
  ns.set('__name__', 'preludio');
  py.runPython(txt, { globals: ns });
  rodar = ns.get('_rodar');
  return py;
}
async function preparar(pacotes) {
  const py = await (pronto = pronto || iniciar());
  for (const p of pacotes || []) {
    if (carregados.has(p)) continue;
    const c = CONJUNTOS[p];
    await py.loadPackage([...c.nomes, ...(c.rodas || []).map(r => BASE + r)], { messageCallback: () => {} });
    if (p === 'sklearn' || p === 'xgboost' || p === 'lightgbm') py.runPython('import sklearn.linear_model, sklearn.tree, sklearn.model_selection');
    if (p === 'xgboost') py.runPython('import xgboost');
    if (p === 'lightgbm') py.runPython('import lightgbm');
    carregados.add(p);
  }
}

self.onmessage = async e => {
  const { id, tipo, pedido } = e.data;
  try {
    await preparar(pedido?.pacotes);
    if (tipo === 'preparar') { self.postMessage({ id, fim: true }); return; }
    self.postMessage({ id, fase: 'rodando' });
    self.postMessage({ id, fim: true, r: JSON.parse(rodar(JSON.stringify(pedido))) });
  } catch (err) {
    self.postMessage({ id, fim: true, falha: String(err?.message || err).slice(0, 300) });
  }
};
