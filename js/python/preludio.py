"""Raccoon.ml: o que existe em volta do código da pessoa.

- plotar()/plot(): prega uma camada (pontos, linha ou barras) na prancha do jogo.
- fronteira()/boundary(): pinta a região de cada classe que um modelo desenha, atrás dos pontos.
- _rodar(): executa o código, guarda a saída e roda as verificações da missão, na ordem.
"""
import ast
import contextlib
import io
import json
import math
import os
import warnings
import re
import sys
import traceback

TINTAS = {"indigo": "indigo", "ambar": "ambar", "amber": "ambar", "kraft": "kraft", "tinta": "tinta", "ink": "tinta",
          "cinza": "cinza", "grey": "cinza", "gray": "cinza", "vermelho": "vermelho", "red": "vermelho"}
_LIMITE = 600  # pontos por camada, para a prancha continuar leve
_CAMADAS = []


def _num(v):
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None if v is None else str(v)
    if math.isnan(f) or math.isinf(f):
        return None
    return int(f) if f == int(f) and abs(f) < 1e15 else round(f, 5)


def _lista(v):
    if v is None:
        return None
    if hasattr(v, "tolist"):
        v = v.tolist()
    return [x[0] if isinstance(x, (list, tuple)) and len(x) == 1 else x for x in list(v)]


def plotar(x, y=None, classes=None, tipo="pontos", tinta="indigo", nome=None):
    """Prega uma camada na prancha do jogo.

    tipo="pontos": cada (x, y) vira um alfinete; classes (opcional) dá a cor de cada um.
    tipo="linha":  liga os pontos em ordem de x (uma reta, uma curva de erro).
    tipo="barras": x são os nomes e y as alturas.
    """
    t = TINTAS.get(str(tinta))
    if t is None:
        raise ValueError(f"tinta/ink {tinta!r}: " + ", ".join(sorted(set(TINTAS))))
    if tipo in ("pontos", "points") and y is None and hasattr(x, "shape") and len(getattr(x, "shape", ())) == 2:
        x, y = x[:, 0], x[:, 1]
    xs, ys, cs = _lista(x), _lista(y), _lista(classes)
    if tipo in ("linha", "line"):
        par = sorted(zip(xs, ys), key=lambda p: float(p[0]))
        xs, ys = [p[0] for p in par], [p[1] for p in par]
        tipo = "linha"
    elif tipo in ("barras", "bars"):
        xs = [str(v) for v in xs]
        tipo = "barras"
    else:
        tipo = "pontos"
    cam = {"tipo": tipo, "tinta": t, "nome": None if nome is None else str(nome),
           "x": [v if tipo == "barras" else _num(v) for v in xs[:_LIMITE]], "y": [_num(v) for v in ys[:_LIMITE]]}
    if cs is not None:
        cam["c"] = [str(v) for v in cs[:_LIMITE]]
    _CAMADAS.append(cam)


def plot(x, y=None, classes=None, kind="points", ink="indigo", name=None):
    """Pins a layer on the game's chart board."""
    plotar(x, y, classes, kind, ink, name)


def fronteira(modelo, X, nome=None, passos=36):
    """Pinta, atrás dos pontos, a região que o modelo dá a cada classe (duas colunas de X)."""
    import numpy as np
    X = np.asarray(X, dtype=float)
    x0, x1 = X[:, 0].min(), X[:, 0].max()
    y0, y1 = X[:, 1].min(), X[:, 1].max()
    mx, my = (x1 - x0) * .08 or 1, (y1 - y0) * .08 or 1
    gx = np.linspace(x0 - mx, x1 + mx, passos)
    gy = np.linspace(y0 - my, y1 + my, passos)
    xx, yy = np.meshgrid(gx, gy)
    grade = np.c_[xx.ravel(), yy.ravel()]
    if hasattr(modelo, "feature_names_in_"):
        import pandas as pd
        grade = pd.DataFrame(grade, columns=list(modelo.feature_names_in_))
    p = modelo.predict(grade).reshape(xx.shape)
    _CAMADAS.insert(0, {"tipo": "regiao", "tinta": "ambar", "nome": None if nome is None else str(nome),
                        "caixa": [_num(gx[0]), _num(gx[-1]), _num(gy[0]), _num(gy[-1])], "grade": [[str(v) for v in lin] for lin in p.tolist()]})


def boundary(model, X, name=None, steps=36):
    """Paints, behind the points, the region the model gives each class."""
    fronteira(model, X, name, steps)


def _perto(a, b, tol=.01):
    """a está perto de b? tol é relativa (0.01 = 1%)."""
    try:
        return abs(float(a) - float(b)) <= max(abs(b) * tol, 1e-9)
    except (TypeError, ValueError):
        return False


def _usa(codigo, *nomes):
    """O código usa algum destes nomes (função, método, atributo ou variável)? Comentários não contam."""
    try:
        arv = ast.parse(codigo)
    except SyntaxError:
        return False
    vistos = {n.id for n in ast.walk(arv) if isinstance(n, ast.Name)} | {n.attr for n in ast.walk(arv) if isinstance(n, ast.Attribute)}
    vistos |= {n.arg for n in ast.walk(arv) if isinstance(n, ast.keyword)} | {str(n.value) for n in ast.walk(arv) if isinstance(n, ast.Constant)}
    return any(n in vistos for n in nomes)


def _rodar(pedido):
    p = json.loads(pedido)
    _CAMADAS.clear()
    for nome, txt in p.get("arquivos", {}).items():
        if os.path.dirname(nome):
            os.makedirs(os.path.dirname(nome), exist_ok=True)
        with open(nome, "w", encoding="utf-8") as f:
            f.write(txt)
    saida = io.StringIO()
    ns = {"__name__": "__main__", "plotar": plotar, "plot": plot, "fronteira": fronteira, "boundary": boundary}
    r = {"ok": True, "erro": None, "verifica": None}
    with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(io.StringIO()), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            if p.get("antes"):
                exec(compile(p["antes"], "<antes>", "exec"), ns)
            arv = ast.parse(p["codigo"], "<codigo>")
            # como num notebook: se a última linha é uma expressão, o valor dela aparece
            fim = arv.body.pop() if arv.body and isinstance(arv.body[-1], ast.Expr) else None
            exec(compile(arv, "<codigo>", "exec"), ns)
            if fim is not None:
                v = eval(compile(ast.Expression(fim.value), "<codigo>", "eval"), ns)
                if v is not None:
                    print(v)
        except BaseException as e:  # noqa: BLE001
            r["ok"] = False
            linha = getattr(e, "lineno", None) if isinstance(e, SyntaxError) else None
            if linha is None:
                for q in traceback.extract_tb(e.__traceback__):
                    if q.filename == "<codigo>":
                        linha = q.lineno
            r["erro"] = {"tipo": type(e).__name__, "msg": str(e.msg if isinstance(e, SyntaxError) else e)[:400], "linha": linha}
    txt = saida.getvalue()
    r["saida"] = txt if len(txt) < 6000 else txt[:6000] + "\n(...)"
    if r["ok"] and p.get("verifica"):
        ns.update(_perto=_perto, _usa=_usa, _saida=txt, _camadas=_CAMADAS, _codigo=p["codigo"], math=math, re=re, json=json)
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            for i, teste in enumerate(p["verifica"]):
                try:
                    bom = bool(eval(teste, ns))
                except Exception as e:  # noqa: BLE001
                    bom = False
                    r["falha"] = f"{type(e).__name__}: {e}"
                if not bom:
                    r["verifica"] = i
                    break
            else:
                r["verifica"] = -1
    r["camadas"] = list(_CAMADAS)
    return json.dumps(r, allow_nan=False, default=str)
