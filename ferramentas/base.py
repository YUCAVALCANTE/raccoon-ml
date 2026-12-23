"""Raccoon.ml · peças para escrever as lições: textos bilíngues, código traduzido, cartões, exercícios e camadas.

O código das missões é escrito uma vez, em português, e vira inglês pelo glossário (nomes de variável, coluna e arquivo).
Onde o glossário não basta: «português|english» no meio do código e, nos comentários, "# português || english".
"""
import json
import re
from pathlib import Path

FONTES = Path(__file__).resolve().parent / "fontes"

# Nomes que aparecem no código. A tradução vale para palavras inteiras, também em nomes de arquivo e de coluna.
# Cada mundo pode acrescentar os seus com glossario({...}) no topo do arquivo, antes de escrever o código.
GLOSSARIO = {
    "plotar": "plot", "fronteira": "boundary", "tinta": "ink", "indigo": "indigo", "ambar": "amber", "kraft": "kraft", "cinza": "grey", "vermelho": "red",
    "nome": "name", "dados": "data", "modelo": "model", "modelos": "models", "treino": "train", "teste": "test", "validacao": "validation",
    "previsao": "prediction", "previsoes": "predictions", "rotulo": "label", "rotulos": "labels", "classe": "class", "classes": "classes",
    "acuracia": "accuracy", "erro": "error", "erros": "errors", "media": "mean", "linha": "line", "linhas": "rows", "tipo": "kind", "barras": "bars", "coluna": "column", "colunas": "columns",
    "total": "total", "contagem": "count", "resultado": "result", "resultados": "results", "melhor": "best", "pior": "worst", "base": "baseline",
    "folha": "leaf", "folhas": "leaves", "concha": "shell", "conchas": "shells", "especie": "species", "amostra": "sample", "amostras": "samples",
    "coleta": "collection", "dia": "day", "dias": "days", "peso": "weight", "tamanho": "size", "largura": "width", "comprimento": "length", "altura": "height",
    "temperatura": "temperature", "umidade": "humidity", "chuva": "rain", "nivel": "level", "limiar": "threshold", "pontos": "points", "ponto": "point",
    "x_treino": "X_train", "x_teste": "X_test", "y_treino": "y_train", "y_teste": "y_test", "x_val": "X_val", "y_val": "y_val",
    "saida": "output", "resposta": "answer", "relatorio": "report", "tabela": "table", "arquivo": "file", "valor": "value", "valores": "values",
}


def glossario(novos):
    """Acrescenta nomes ao glossário (chame no topo do mundo, antes de qualquer codigo()).

    Um nome que já existe não pode mudar de tradução: o mesmo nome em português vira sempre o mesmo nome em inglês."""
    for k, v in novos.items():
        assert GLOSSARIO.get(k, v) == v, f"glossário: {k!r} já traduz para {GLOSSARIO[k]!r}, não para {v!r}"
    GLOSSARIO.update(novos)


def P(pt, en):
    return {"pt": pt, "en": en}


def _marcas(t, k):
    return re.sub(r"«([^|»]*)\|([^»]*)»", lambda m: m.group(k), t)


def _glossar(t):
    """Traduz os nomes do código; o que veio marcado com « » fica como foi escrito."""
    partes = re.split(r"(«[^|»]*\|[^»]*»)", t)
    return "".join(_marcas(p, 2) if p.startswith("«") else re.sub(r"[A-Za-zÀ-ÿ_][A-Za-zÀ-ÿ_]*", lambda m: _nome(m.group(0)), p) for p in partes)


def _nome(w):
    if w.startswith("_"):  # nomes internos das verificações
        return w
    if w in GLOSSARIO:
        return GLOSSARIO[w]
    if w.endswith("_") and w[:-1] in GLOSSARIO:  # pedaço de f-string: "vermelho_{quando}.csv"
        return GLOSSARIO[w[:-1]] + "_"
    if w.endswith("_") or w in GLOSSARIO.values():
        return w
    if "_" in w:  # nomes compostos: total_km, km_rota
        return "_".join(GLOSSARIO.get(x, x) for x in w.split("_"))
    return w


def cod(t):
    """Código em português -> {"pt": ..., "en": ...}."""
    t = t.strip("\n")
    pt, en = [], []
    for lin in t.split("\n"):
        c, sep, com = lin.partition("# ")
        if sep and "||" in com and c.count('"') % 2 == 0:
            a, b = com.split("||", 1)
            pt.append(_marcas(c, 1) + "# " + a.strip())
            en.append(_glossar(c) + "# " + b.strip())
        else:
            pt.append(_marcas(lin, 1))
            en.append(_glossar(lin))
    return {"pt": "\n".join(pt), "en": "\n".join(en)}


def arq(**nomes):
    """Arquivos da missão: nome_sem_extensao=(extensão, texto pt, texto en)."""
    r = {"pt": {}, "en": {}}
    for n, (ext, a, b) in nomes.items():
        r["pt"][f"{n}.{ext}"] = a
        r["en"][f"{_nome(n)}.{ext}"] = b
    return r


def csv(colunas, linhas):
    def um(k):
        f = lambda v: "" if v is None else str(v[k] if isinstance(v, dict) else v)
        return "\n".join([",".join(c if k == "pt" else _nome(c) for c in colunas)] + [",".join(map(f, ln)) for ln in linhas]) + "\n"
    return "csv", um("pt"), um("en")


# ---------- cartões e exercícios ----------
def ideia(titulo, texto, quem=None, termo=None, **mais):
    c = {"titulo": P(*titulo), "texto": [P(*t) for t in texto]}
    if quem:
        c["quem"] = quem
    if termo:
        c["termo"] = {"termo": P(*termo[0]), "def": P(*termo[1])}
    c.update(mais)
    return c


def _mais(e, quem, mais):
    if quem:
        e["quem"] = quem
    e.update(mais)
    return e


def op(pt, en, fb_pt, fb_en, ok=False):
    return {"texto": P(pt, en), "ok": ok, "fb": P(fb_pt, fb_en)}


def escolha(pergunta, opcoes, pistas, explica, quem=None, **mais):
    return _mais({"tipo": "escolha", "pergunta": P(*pergunta), "opcoes": opcoes, "pistas": [P(*p) for p in pistas], "explicacao": P(*explica)}, quem, mais)


def numero(pergunta, valor, pistas, explica, tol=0, unidade=None, erros=(), quem=None, **mais):
    e = {"tipo": "numero", "pergunta": P(*pergunta), "valor": valor, "tol": tol, "erros": [{"valor": v, "fb": P(a, b), **({"tol": t[0]} if t else {})} for v, a, b, *t in erros],
         "pistas": [P(*p) for p in pistas], "explicacao": P(*explica)}
    if unidade:
        e["unidade"] = P(*unidade)
    return _mais(e, quem, mais)


def banca(pergunta, bancada, pistas, explica, previsao=None, quem=None, **mais):
    e = {"tipo": "bancada", "pergunta": P(*pergunta), "bancada": bancada, "pistas": [P(*p) for p in pistas], "explicacao": P(*explica)}
    if previsao:
        q, ops, certa, ex = previsao
        e["previsao"] = {"pergunta": P(*q), "opcoes": [P(*o) for o in ops], "certa": certa, "explica": P(*ex)}
    return _mais(e, quem, mais)


def codigo(pergunta, base, solucao, verifica, pistas, certo, pacotes=(), pecas=(), arquivos=None, painel=None, quem=None, **mais):
    """verifica: [(teste em Python, retorno pt, retorno en)], do erro mais comum para o mais fino."""
    v = {"pt": [], "en": []}
    for teste, a, b in verifica:
        c = cod(teste)
        v["pt"].append({"teste": c["pt"], "fb": a})
        v["en"].append({"teste": c["en"], "fb": b})
    e = {"tipo": "codigo", "pergunta": P(*pergunta), "base": cod(base), "solucao": cod(solucao), "verifica": v,
         "pistas": [P(*p) for p in pistas], "certo": P(*certo)}
    if pecas:
        cs = [cod(p) for p in pecas]
        e["pecas"] = {"pt": [c["pt"] for c in cs], "en": [c["en"] for c in cs]}
    if pacotes:
        e["pacotes"] = list(pacotes)
    if arquivos:
        e["arquivos"] = arquivos
    if painel:
        e["painel"] = painel
    return _mais(e, quem, mais)


def licao(titulo, minutos, cartoes, exercicios, diario, quem="raccoon", seo=None):
    return {"titulo": P(*titulo), "minutos": minutos, "quem": quem, "cartoes": cartoes, "exercicios": exercicios, "diario": P(*diario), "seo": seo}
