// O gesto de quem espera (js/jogo/espera.js): aparece com a pessoa parada, some sozinho, para na terceira vez,
// não aparece enquanto ela mexe na tela, com uma janela aberta nem para quem pede menos movimento.
// Também confere a página inicial recolhida e o bicho que anda na barra.
// Uso: node testes/espera.mjs http://localhost:8765/   (servidor na raiz do repositório)
import { createRequire } from 'module';

const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
let oks = 0, falhas = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };
const b = await chromium.launch();
async function abrir(ms, opcoes = {}) {
  const p = await (await b.newContext({ locale: 'pt-BR', ...opcoes })).newPage();
  await p.addInitScript(ms => {
    window.ESPERA_MS = ms; window.OIS = 0;
    addEventListener('DOMContentLoaded', () => new MutationObserver(l => l.forEach(m => m.addedNodes.forEach(n => { if (n.classList?.contains('oi')) window.OIS++; }))).observe(document.body, { childList: true, subtree: true }));
  }, ms);
  await p.goto(BASE); await p.locator('a[href^="#/licao/"]').first().click(); await p.locator('.foco').waitFor();
  return p;
}
await Promise.all([
  (async () => {
    const p = await abrir(700);
    await p.locator('.oi').waitFor({ timeout: 5000 }); ok(await p.locator('.oi').textContent() === 'Oi!', 'o bicho diz oi');
    ok(await p.locator('.oi').getAttribute('aria-hidden') === 'true', 'o leitor de tela não é interrompido');
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'o gesto não cria rolagem lateral');
    await p.waitForTimeout(9500); ok(await p.evaluate(() => window.OIS) === 3, `três gestos e para (${await p.evaluate(() => window.OIS)})`);
    ok(await p.locator('.oi, .acena').count() === 0, 'o gesto some sozinho');
  })(),
  (async () => {
    const p = await abrir(1500);
    for (let i = 0; i < 8; i++) { await p.keyboard.press('Shift'); await p.waitForTimeout(550); }
    ok(await p.evaluate(() => window.OIS) === 0, 'quem está mexendo na tela não vê o gesto');
    await p.evaluate(() => { const d = document.createElement('dialog'); document.body.append(d); d.showModal(); });
    await p.waitForTimeout(3500); ok(await p.evaluate(() => window.OIS) === 0, 'com uma janela aberta, nada de gesto');
  })(),
  (async () => { const p = await abrir(400, { reducedMotion: 'reduce' }); await p.waitForTimeout(2500); ok(await p.evaluate(() => window.OIS) === 0, 'com movimento reduzido, nada de gesto'); })(),
  (async () => {
    // a página inicial começa recolhida: só a ala e o mundo em que a pessoa está ficam abertos
    const p = await (await b.newContext({ locale: 'pt-BR' })).newPage(); await p.goto(BASE); await p.locator('.ala').first().waitFor();
    ok(await p.locator('.bancadas-ala:visible').count() === 1 && await p.locator('.marcos:visible').count() === 1, 'uma ala e um mundo começam abertos');
    const ala = p.locator('.ala').nth(2), bt = ala.locator('.ala-cab button');
    await bt.click(); ok(await ala.locator('.bancadas-ala').isVisible() && await bt.getAttribute('aria-expanded') === 'true', 'o botão abre a ala');
    await ala.locator('.so-m-bt').first().click(); ok(await ala.locator('.marcos').first().isVisible(), 'e o mundo mostra as lições');
    await bt.click(); ok(!await ala.locator('.bancadas-ala').isVisible(), 'o mesmo botão recolhe a ala');
    // o Raccoon da barra anda enquanto ela avança e para quando chega
    await p.locator('a[href^="#/licao/"]').first().click(); await p.waitForTimeout(1200);
    ok(await p.locator('.foco-barra.anda').count() === 0, 'parado, o Raccoon não mexe as patas');
    const x = () => p.locator('.foco-nada').evaluate(e => e.getBoundingClientRect().left), antes = await x();
    await p.locator('.foco-btn').click(); ok(await p.locator('.foco-barra.anda').count() === 1, 'ele anda quando a barra avança');
    ok(await p.locator('.foco-nada .perna').evaluateAll(l => l.length === 4 && l.every(e => getComputedStyle(e).animationName === 'passo')), 'com as quatro patas');
    await p.waitForTimeout(1300); ok(await p.locator('.foco-barra.anda').count() === 0 && await x() > antes, 'avança para a frente e para');
  })(),
]);
await b.close();
console.log(`${oks} conferências ok, ${falhas} falharam`);
process.exit(falhas ? 1 : 0);
