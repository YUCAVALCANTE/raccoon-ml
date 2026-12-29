#!/usr/bin/env python3
"""Gera ementa/index.html a partir de ementa/fonte/site.json e de conteudo/jogo/mundos.json.

A ementa usa a mesma arte do jogo (colagem de laboratório): as cenas de img/cenas/, os bichos de
img/bichos/ e as fontes locais de fontes/. Todo texto vai para o HTML nas duas línguas (data-pt e
data-en), com o português já escrito; js/site.js só troca o idioma, abre os mundos e pausa as animações.

Uso: python3 ferramentas/gerar_ementa.py            (escreve ementa/index.html)
     python3 ferramentas/gerar_ementa.py --conferir (falha se o index.html estiver desatualizado)
"""
import html, json, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
S = json.loads((RAIZ / "ementa" / "fonte" / "site.json").read_text(encoding="utf-8"))
ICONES = json.loads((RAIZ / "ementa" / "fonte" / "icones.json").read_text(encoding="utf-8"))
AV = json.loads((RAIZ / "conteudo" / "avancado" / "indice.json").read_text(encoding="utf-8"))
JOGO_M = {m["nome"]: m for m in json.loads((RAIZ / "conteudo" / "jogo" / "mundos.json").read_text(encoding="utf-8"))["mundos"]}
e = lambda s: html.escape(str(s), quote=False)
a = lambda s: html.escape(str(s), quote=True)
JOGO = f"https://yucavalcante.com/{S['slug']}/"
URL = JOGO + "ementa/"


def T(txt, tag="span", cls="", attrs=""):
    """Texto bilíngue: txt = {"pt": ..., "en": ...}."""
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{attrs} data-pt="{a(txt["pt"])}" data-en="{a(txt["en"])}">{e(txt["pt"])}</{tag}>'


def L(pt, en):
    return {"pt": pt, "en": en}


def icone(nome):
    return f'<svg class="ico" viewBox="0 0 48 48" aria-hidden="true">{ICONES[nome]}</svg>'


nome, base, suf = S["nome"], S["base"], S["sufixo"]
n_mundos, n_atos = len(S["mundos"]), len(S["atos"])
linha = S["linha"]

# ---------- topo ----------
nav = [("jornada", L("Jornada", "Journey")), ("missao", L("Missão", "Mission")),
       ("personagens", L("Personagens", "Characters")), ("projeto", L("Projeto", "Project"))]
nav_html = "".join(f'<a href="#{i}">{T(t)}</a>' for i, t in nav)

stats = [(str(n_mundos), L("mundos", "worlds")), (str(n_atos), L("atos", "acts")),
         ("PT/EN", L("bilíngue", "bilingual")), ("0", L("custo", "cost"))]
stats_html = "".join(f'<li><b>{v}</b>{T(t)}</li>' for v, t in stats)

# ---------- jornada: cada ato é uma gaveta do arquivo, cada mundo uma etiqueta de espécime ----------
ROT = L("Ato", "Act")


def ato_de(m):
    return S["atos"][m["ato"] - 1]["nome"]


def titulo_de(m):
    return JOGO_M[m["nome"]]["titulo"]


def no(m, k):
    t = titulo_de(m)
    return f'''
            <li class="no-li">
              <button type="button" class="no" data-mundo="{m["n"]}" aria-controls="placa" aria-pressed="{"true" if k == 0 else "false"}">
                <img class="no-cena" src="../img/cenas/m{m["n"]:02d}.svg" alt="" width="112" height="84" loading="lazy">
                <span class="no-txt"><span class="no-n">Nº {m["n"]:02d}</span>{T(t, "span", "no-titulo")}<span class="no-nome" lang="en">{e(m["nome"])}</span></span>
              </button>
            </li>'''


k = 0
gavetas = []
for n_ato, ato in enumerate(S["atos"], 1):
    ms = [m for m in S["mundos"] if m["ato"] == n_ato]
    itens = ""
    for m in ms:
        itens += no(m, k)
        k += 1
    gavetas.append(f'''
        <section class="gaveta" aria-labelledby="ato-{n_ato}">
          <h3 id="ato-{n_ato}" class="gaveta-rot"><span class="gaveta-n">{T(L(f"{ROT['pt']} {n_ato}", f"{ROT['en']} {n_ato}"))}</span>{T(ato["nome"])}</h3>
          {T(ato["desc"], "p", "gaveta-desc")}
          <ol class="nos">{itens}
          </ol>
        </section>''')

det_html = "".join(
    f'''
          <article class="m-det" id="mundo-{m["n"]:02d}" data-mundo="{m["n"]}" aria-labelledby="mt-{m["n"]}">
            <p class="m-ato">{T(L(f"{ROT['pt']} {m['ato']} · {ato_de(m)['pt']}", f"{ROT['en']} {m['ato']} · {ato_de(m)['en']}"))}</p>
            <h3 id="mt-{m["n"]}"><span class="m-num">Nº {m["n"]:02d}</span> {T(titulo_de(m))} <span class="m-nome" lang="en">{e(m["nome"])}</span></h3>
            <img class="m-cena" src="../img/cenas/m{m["n"]:02d}.svg" alt="" width="560" height="420" loading="lazy">
            {T(m["comp"], "p", "m-comp")}
            <p class="m-bloco"><b>{T(L("Missão prática", "Hands-on mission"))}</b>{T(m["missao"])}</p>
            <p class="m-bloco"><b>{T(L("Você sai sabendo", "You leave able to"))}</b>{T(m["sabe"])}</p>
          </article>''' for m in S["mundos"])

mapa_html = f'''
      <div class="mapa" data-mapa>
        <div class="arquivo">{"".join(gavetas)}
        </div>
        <div class="placa" id="placa" aria-live="polite">
          <span class="fita" aria-hidden="true"></span>
          <p class="placa-balao" aria-hidden="true"><span data-balao>01</span> / {n_mundos:02d}</p>
          {det_html}
          <div class="placa-nav">
            <button type="button" class="btn" data-passo="-1">{T(L("← Anterior", "← Previous"))}</button>
            <button type="button" class="btn primario" data-passo="1">{T(L("Próximo →", "Next →"))}</button>
          </div>
        </div>
      </div>'''

# ---------- ciclo de uma missão: etiquetas penduradas num varal ----------
ciclo_html = "".join(
    f'<li class="revela"><span class="c-n">{k:02d}</span>{T(c["nome"], "b")}{T(c["desc"], "span")}</li>'
    for k, c in enumerate(S["ciclo"], 1))

md = S["missao_demo"]
missao_html = f'''
      <div class="demo revela">
        <figure class="demo-cena moldura"><img src="../img/cenas/m14.svg" alt="" width="560" height="420" loading="lazy"><figcaption>{T(L("Mundo 14 · a classe rara", "World 14 · the rare class"))}</figcaption></figure>
        <div class="demo-txt ficha">
          <p class="demo-tag">{T(L("Missão de exemplo", "Sample mission"))}</p>
          {T(md["titulo"], "h3")}
          <ol class="demo-linha">
            <li>{T(L("A situação", "The situation"), "h4")}{T(md["cena"], "p")}</li>
            <li>{T(L("O que você faz", "What you do"), "h4")}{T(md["acao"], "p")}</li>
            <li class="ok">{T(L("Como sabe que acertou", "How you know you got it"), "h4")}{T(md["criterio"], "p")}</li>
            <li>{T(L("E se mudar?", "What if it changes?"), "h4")}{T(md["transferencia"], "p")}</li>
          </ol>
          <span class="carimbo" aria-hidden="true">{T(L("validado", "validated"))}</span>
        </div>
      </div>'''

pers_html = "".join(
    f'''<li class="revela p-{p["arte"]}">
          <div class="p-bicho"><img src="../img/bichos/{p["arte"]}.svg" alt="" loading="lazy"></div>
          <div class="p-cartao"><h3>{e(p["nome"])}</h3>{T(p["papel"], "p", "p-papel")}{T(p["desc"], "p", "p-desc")}</div>
        </li>''' for p in S["personagens"])

rub_html = "".join(
    f'<li>{T(r["nome"], "b")}<span class="r-nivel" aria-hidden="true">{"".join("<i></i>" for _ in range(k))}</span><span class="r-peso">{k}/{len(S["rubrica"])}</span>{T(r["ev"], "span", "r-ev")}</li>'
    for k, r in enumerate(S["rubrica"], 1))
NOTA = S.get("rubrica_nota", L("Domínio pede 80% ou mais na rubrica, com todos os critérios essenciais. XP não compensa erro crítico. Quem conclui recebe certificado de curso livre.", "Mastery takes 80% or more on the rubric, with every essential criterion met. XP never makes up for a critical mistake. Finishing earns a free-course certificate."))

hoje_html = "".join(f'<li>{T(x)}</li>' for x in S["mvp"]["itens"])
princ_html = "".join(f'<li class="revela"><span class="pr-n" aria-hidden="true">{k:02d}</span>{T(p["t"], "b")}{T(p["d"], "span")}</li>' for k, p in enumerate(S["principios"], 1))

course = {
    "@context": "https://schema.org", "@type": "Course", "name": S["seo"]["titulo"]["pt"],
    "description": S["seo"]["desc"]["pt"], "url": URL, "inLanguage": ["pt-BR", "en"], "isAccessibleForFree": True,
    "educationalLevel": "Iniciante", "teaches": S["seo"]["ensina"], "image": JOGO + "img/capa.png",
    "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
    "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
    "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
    "syllabusSections": [{"@type": "Syllabus", "name": f"Mundo {m['n']}: {titulo_de(m)['pt']} ({m['nome']})", "description": m["comp"]["pt"]} for m in S["mundos"]],
}

pagina = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; font-src 'self'; img-src 'self' data: https://*.goatcounter.com; connect-src 'self' https://*.goatcounter.com; manifest-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'">
<!-- Gerado por ferramentas/gerar_ementa.py a partir de ementa/fonte/. Não edite à mão. -->
<title>{e(S["seo"]["titulo"]["pt"])}</title>
<meta name="description" content="{a(S["seo"]["desc"]["pt"])}">
<meta name="theme-color" content="{S["cores"]["fundo"]}">
<meta name="color-scheme" content="dark">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="{a(S["seo"]["titulo"]["pt"])}">
<meta property="og:description" content="{a(S["seo"]["desc"]["pt"])}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{JOGO}img/capa.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../img/icone.svg" type="image/svg+xml">
<link rel="manifest" href="../manifest.webmanifest">
<link rel="preload" href="../fontes/source-serif-4-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/estilo.css?v={S["versao_css"]}">
<script type="application/ld+json">
{json.dumps(course, ensure_ascii=False, indent=1)}
</script>
</head>
<body data-titulo-pt="{a(S["seo"]["titulo"]["pt"])}" data-titulo-en="{a(S["seo"]["titulo"]["en"])}">
<a class="skip" href="#principal">{T(L("Pular para o conteúdo", "Skip to content"))}</a>

<header class="topo">
  <div class="topo-in">
    <a class="voltar-cf" href="/code-fauna/" aria-label="Voltar para a Code Fauna" data-aria-pt="Voltar para a Code Fauna" data-aria-en="Back to Code Fauna"><span aria-hidden="true">&lt;</span><span class="voltar-tx" aria-hidden="true"> Code Fauna</span></a>
    <a class="marca" href="#inicio"><img src="../img/icone.svg" alt="" width="30" height="30"><span>{e(base)}<b>{e(suf)}</b></span></a>
    <nav aria-label="Seções" data-aria-pt="Seções" data-aria-en="Sections">{nav_html}</nav>
    <div class="ajustes">
      <button type="button" class="ajuste" data-ajuste="movimento" aria-pressed="false" aria-label="Pausar animações" data-aria-pt="Pausar animações" data-aria-en="Pause animations"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg></button>
      <div class="lang" role="group" aria-label="Idioma / Language"><button type="button" data-set-lang="pt" aria-pressed="true">PT</button><button type="button" data-set-lang="en" aria-pressed="false">EN</button></div>
    </div>
  </div>
</header>

<main id="principal">
  <section class="cena" id="inicio" aria-labelledby="titulo">
    <div class="wrap cena-in">
      <figure class="hero-cena" aria-hidden="true">
        <img class="hero-fundo" src="../img/cenas/capa.svg" alt="" width="1440" height="860">
        <img class="hero-guia" src="../img/bichos/raccoon.svg" alt="" width="316" height="216">
      </figure>
      <div class="hero-txt">
        <p class="kicker"><a href="/code-fauna/">Code Fauna</a> / {T(S["hero"]["kicker"])}</p>
        <h1 id="titulo">{e(base)}<span>{e(suf)}</span></h1>
        <p class="slogan" lang="en">{e(S["slogan"])}</p>
        {T(S["hero"]["lead"], "p", "lead")}
        <div class="hero-acoes">
          <a class="btn primario grande" href="../">{T(L("Jogar agora", "Play now"))}</a>
          <a class="btn" href="#jornada">{T(L("Ver a ementa", "See the syllabus"))}</a>
        </div>
        <p class="status">{T(L("Jogo completo · 18 mundos, grátis", "Full game · 18 worlds, free"))}</p>
      </div>
    </div>
    <div class="wrap"><ul class="stats">{stats_html}</ul></div>
  </section>

  <section id="sobre" class="faixa">
    <div class="wrap sobre">
      <div class="sobre-txt folha revela">{T(L("Sobre o curso", "About the course"), "p", "rotulo")}{T(S["sobre"]["texto"], "p")}</div>
      <dl class="sobre-dl folha revela">
        <div>{T(L("Para quem é", "Who it is for"), "dt")}{T(S["sobre"]["publico"], "dd")}</div>
        <div>{T(L("Lugar na coleção", "Place in the collection"), "dt")}{T(S["sobre"]["lugar"], "dd")}</div>
        <div>{T(L("Número no portfólio", "Portfolio number"), "dt")}<dd>Nº {S["num"]:02d} · {e(linha)}</dd></div>
      </dl>
    </div>
  </section>

  <section id="jornada" class="faixa">
    <div class="wrap">
      <h2><small>{T(L("A jornada · ementa", "The journey · syllabus"))}</small>{T(S["jornada"]["titulo"])}</h2>
      {T(S["jornada"]["texto"], "p", "intro")}
      {T(L(f"São {n_mundos} mundos em {n_atos} atos, guardados em quatro gavetas do arquivo da estação. Toque numa etiqueta para ver a missão e o que você sai sabendo.", f"{n_mundos} worlds in {n_atos} acts, kept in four drawers of the station's archive. Tap a tag to see its mission and what you leave able to do."), "p", "intro dica")}
{mapa_html}
    </div>
  </section>

  <section id="missao" class="faixa">
    <div class="wrap">
      <h2><small>{T(L("Ciclo de jogo", "Game loop"))}</small>{T(L("Como funciona uma missão", "How a mission works"))}</h2>
      <ol class="ciclo">{ciclo_html}</ol>
{missao_html}
    </div>
  </section>

  <section id="personagens" class="faixa">
    <div class="wrap">
      <h2><small>{T(L("Personagens", "Characters"))}</small>{T(S["personagens_titulo"])}</h2>
      <ul class="pers">{pers_html}</ul>
    </div>
  </section>

  <section id="projeto" class="faixa">
    <div class="wrap final">
      <div class="folha revela">
        <h2><small>{T(L("Projeto final", "Final project"))}</small>{T(S["projeto"]["titulo"])}</h2>
        {T(S["projeto"]["texto"], "p")}
        <ul class="rubrica">{rub_html}</ul>
        {T(NOTA, "p", "nota")}
      </div>
      <div class="folha hoje revela">
        <h2><small>{T(L("No ar", "Live"))}</small>{T(S["mvp"]["titulo"])}</h2>
        {T(S["mvp"]["texto"], "p")}
        <ul class="chips">{hoje_html}</ul>
        <a class="btn primario" href="../">{T(L("Jogar agora", "Play now"))}</a>
      </div>
    </div>
  </section>

  <section id="avancado" class="faixa">
    <div class="wrap">
      <div class="folha revela">
        <h2><small>{T(L("Nível avançado", "Advanced level"))}</small>{T(L("A Passarela do Mangue", "The Mangrove Boardwalk"))}</h2>
        {T(L(f"Depois do laboratório, {len(AV['missoes'])} casos inteiros para resolver escrevendo funções em Python, com XGBoost, LightGBM, DBSCAN e Isolation Forest. É opcional: cada missão abre com um mundo, em qualquer ordem, e nada aqui muda o certificado.", f"Past the lab, {len(AV['missoes'])} whole cases to solve by writing Python functions, with XGBoost, LightGBM, DBSCAN and Isolation Forest. It is optional: each mission opens with a world, in any order, and nothing here changes the certificate."), "p")}
        <ul class="chips">{"".join(T(m["titulo"], "li") for m in AV["missoes"])}</ul>
        <a class="btn" href="../#/passarela">{T(L("Ver a passarela", "See the boardwalk"))}</a>
      </div>
    </div>
  </section>

  <section id="principios" class="faixa">
    <div class="wrap">
      <h2><small>{T(L("Princípios", "Principles"))}</small>{T(S["principios_titulo"])}</h2>
      <ul class="princ">{princ_html}</ul>
    </div>
  </section>
</main>

<footer class="rodape">
  <div class="wrap rodape-in">
    <img class="rodape-guia" src="../img/bichos/raccoon.svg" alt="" width="158" height="108" loading="lazy">
    <div>
    <p><a class="marca" href="#inicio"><img src="../img/icone.svg" alt="" width="28" height="28"><span>{e(base)}<b>{e(suf)}</b></span></a></p>
    {T(L(f"{nome} faz parte da Code Fauna, uma coleção gratuita e open source de jogos para aprender tecnologia. O jogo está completo e no ar; esta ementa resume o que há nele.", f"{nome} is part of Code Fauna, a free and open source collection of games to learn technology. The game is complete and live; this syllabus sums up what is in it."), "p")}
    <p class="links"><a href="../">{T(L("Jogar", "Play"))}</a><a href="../aulas/">{T(L("Aulas abertas", "Open lessons"))}</a><a href="/code-fauna/">{T(L("Todos os jogos da Code Fauna", "All Code Fauna games"))}</a><a href="https://github.com/YUCAVALCANTE/{S["slug"]}">{T(L("Código no GitHub", "Code on GitHub"))}</a><a href="/code-fauna/privacidade/">{T(L("Privacidade", "Privacy"))}</a><a href="/code-fauna/termos/">{T(L("Termos de uso", "Terms of use"))}</a></p>
    {T(L("Código sob AGPL-3.0, conteúdo e arte sob CC BY-NC-SA 4.0.", "Code under AGPL-3.0, content and art under CC BY-NC-SA 4.0."), "p", "licenca")}
    </div>
  </div>
</footer>
<script src="/code-fauna/js/medicao.js" defer></script>
<script src="js/site.js?v={S["versao_css"]}"></script>
</body>
</html>
'''

arq = RAIZ / "ementa" / "index.html"
if "--conferir" in sys.argv:
    if not arq.exists() or arq.read_text(encoding="utf-8") != pagina:
        sys.exit("ementa/index.html desatualizado: rode python3 ferramentas/gerar_ementa.py")
    print("ementa/index.html em dia com ementa/fonte/.")
else:
    arq.write_text(pagina, encoding="utf-8")
    print(f"ementa/index.html gerado: {n_mundos} mundos, {n_atos} atos.")
