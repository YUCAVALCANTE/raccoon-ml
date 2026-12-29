// Roda as soluções da Passarela no Pyodide 0.27.2 de verdade (o mesmo do jogo), medindo o tempo de cada uma.
// O jogo encerra o código depois de 15 s; aqui a regra é ficar abaixo de 9 s, para sobrar folga em aparelho fraco.
//   node testes/avancado_pyodide.mjs <pasta do pyodide> [a01 a02 ...]
// O Pyodide completo vem do release 0.27.2 no GitHub (pyodide-0.27.2.tar.bz2).
import { readFileSync, readdirSync } from 'node:fs';
const [pasta, ...ids] = process.argv.slice(2);
const { loadPyodide } = await import(`${pasta.replace(/\/$/, '')}/pyodide.mjs`);
const py = await loadPyodide({ indexURL: `${pasta.replace(/\/$/, '')}/` });
const CONJ = { numpy: ['numpy'], pandas: ['numpy', 'pandas'], sklearn: ['numpy', 'pandas', 'scikit-learn'], xgboost: ['numpy', 'pandas', 'scikit-learn', 'xgboost'], lightgbm: ['numpy', 'pandas', 'scikit-learn', 'lightgbm'] };
const ns = py.globals.get('dict')(); ns.set('__name__', 'preludio');
py.runPython(readFileSync(new URL('../js/python/preludio.py', import.meta.url), 'utf8'), { globals: ns });
const rodar = ns.get('_rodar');
const pasta2 = new URL('../conteudo/avancado/', import.meta.url);
const todas = readdirSync(pasta2).filter(f => /^a\d\d\.json$/.test(f)).map(f => f.slice(0, 3));
let ruins = 0, pior = 0;
for (const id of ids.length ? ids : todas) {
  const m = JSON.parse(readFileSync(new URL(`${id}.json`, pasta2), 'utf8'));
  for (const ex of m.exercicios.filter(e => e.tipo === 'codigo')) {
    await py.loadPackage([...new Set((ex.pacotes || []).flatMap(p => CONJ[p]))], { messageCallback: () => {} });
    // como o trabalhador do jogo: estes imports acontecem na preparação, antes do relógio de 15 s começar
    for (const p of ex.pacotes || []) { if (['sklearn', 'xgboost', 'lightgbm'].includes(p)) py.runPython('import sklearn.linear_model, sklearn.tree, sklearn.model_selection'); if (p === 'xgboost' || p === 'lightgbm') py.runPython(`import ${p}`); }
    const junta = (ex.junta || []).map(j => m.exercicios.find(x => x.id === j).solucao.pt + '\n\n').join('');
    const t = Date.now();
    py.runPython('import os, tempfile; os.chdir(tempfile.mkdtemp())');
    const r = JSON.parse(rodar(JSON.stringify({ pacotes: ex.pacotes || [], arquivos: ex.arquivos?.pt || {}, junta, antes: ex.antes?.pt || '', codigo: ex.solucao.pt, provas: ex.provas?.pt || '', verifica: ex.verifica.pt.map(v => v.teste) })));
    const s = (Date.now() - t) / 1000; pior = Math.max(pior, s);
    const ok = r.ok && r.verifica === -1 && s < 9;
    if (!ok) ruins++;
    console.log(`${ok ? 'ok ' : 'RUIM'} ${ex.id} ${s.toFixed(1)} s${ok ? '' : ` ${JSON.stringify(r.erro || r.verifica)} ${r.quebra || ''}`}`);
  }
}
console.log(`mais longa: ${pior.toFixed(1)} s`);
process.exit(ruins ? 1 : 0);
