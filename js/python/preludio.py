"""Raccoon.ml: o que existe em volta do código da pessoa.

- plotar()/plot(): prega uma camada (pontos, linha ou barras) na prancha do jogo.
- fronteira()/boundary(): pinta a região de cada classe que um modelo desenha, atrás dos pontos.
- _rodar(): executa o código, guarda a saída e roda as verificações da missão, na ordem.
- Nível avançado: _confere() chama a função da pessoa em casos escondidos e guarda o caso que falhou (_NOTA).
"""
import ast
import contextlib
import copy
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


def _igual(a, b, tol=1e-6):
    """Compara respostas de qualquer formato: números com folga, listas, dicionários e vazios."""
    if hasattr(a, "tolist"):
        a = a.tolist()
    if hasattr(b, "tolist"):
        b = b.tolist()
    if a is None or b is None or isinstance(a, bool) or isinstance(b, bool):
        return a is b or (isinstance(a, bool) and isinstance(b, bool) and a == b)
    if isinstance(b, (int, float)):
        if not isinstance(a, (int, float)):
            return False
        if math.isnan(b) or math.isnan(a):
            return math.isnan(b) and math.isnan(a)
        return a == b or abs(a - b) <= max(abs(b) * tol, 1e-9)
    if isinstance(b, (list, tuple)):
        return isinstance(a, (list, tuple)) and len(a) == len(b) and all(_igual(x, y, tol) for x, y in zip(a, b))
    if isinstance(b, dict):
        return isinstance(a, dict) and set(a) == set(b) and all(_igual(a[k], b[k], tol) for k in b)
    return type(a) is type(b) and a == b


_NOTA = {}


def _curto(v):
    if hasattr(v, "shape") and len(getattr(v, "shape", ())) and v.shape[0] > 6:
        return f"<{type(v).__name__} {tuple(v.shape)}>"
    if isinstance(v, (tuple, list)):  # (np.float64(1.5), 2) aparece como (1.5, 2)
        v = type(v)(x.tolist() if hasattr(x, "tolist") and not hasattr(x, "shape") or getattr(x, "shape", None) == () else x for x in v)
    t = " ".join(repr(v.tolist() if hasattr(v, "tolist") else v).split())
    return t if len(t) <= 150 else t[:147] + "..."


def _confere(f, casos, esperado, tol=1e-6):
    """Chama a função da pessoa em cada caso e compara com a referência. Guarda o caso que falhou, para mostrar."""
    for c in casos:
        c = c if isinstance(c, tuple) else (c,)
        _NOTA.clear()
        _NOTA["chamada"] = f"{f.__name__}({', '.join(map(_curto, c))})"
        quer = esperado(*copy.deepcopy(c))
        veio = f(*copy.deepcopy(c))
        if not _igual(veio, quer, tol):
            _NOTA.update(veio=_curto(veio), quer=_curto(quer))
            return False
    _NOTA.clear()
    return True


_XGB = []


def _ajustar_xgboost():
    """O XGBoost 2.1 do Pyodide ainda não conhece as etiquetas do scikit-learn 1.6: sem isto, cross_val_score e clone quebram."""
    if _XGB:
        return
    import sklearn.base as sb
    import xgboost.sklearn as xs
    from sklearn.utils import ClassifierTags, RegressorTags

    def base(self):
        return sb.BaseEstimator.__sklearn_tags__(self)

    def classificador(self):
        t = base(self)
        t.estimator_type, t.classifier_tags = "classifier", ClassifierTags()
        t.target_tags.required = True
        return t

    def regressor(self):
        t = base(self)
        t.estimator_type, t.regressor_tags = "regressor", RegressorTags()
        t.target_tags.required = True
        return t

    for mix, f in ((sb.ClassifierMixin, classificador), (sb.RegressorMixin, regressor)):
        def seguro(self, orig=mix.__sklearn_tags__, f=f):
            try:
                return orig(self)
            except AttributeError:
                return f(self)
        mix.__sklearn_tags__ = seguro
    xs.XGBClassifier.__sklearn_tags__ = classificador
    xs.XGBRegressor.__sklearn_tags__ = regressor
    _XGB.append(1)


def _rodar(pedido):
    p = json.loads(pedido)
    _CAMADAS.clear()
    for nome, txt in p.get("arquivos", {}).items():
        if os.path.dirname(nome):
            os.makedirs(os.path.dirname(nome), exist_ok=True)
        with open(nome, "w", encoding="utf-8") as f:
            f.write(txt)
    if "xgboost" in p.get("pacotes", []):
        _ajustar_xgboost()
    saida = io.StringIO()
    ns = {"__name__": "__main__", "plotar": plotar, "plot": plot, "fronteira": fronteira, "boundary": boundary}
    r = {"ok": True, "erro": None, "verifica": None}
    with contextlib.redirect_stdout(saida), contextlib.redirect_stderr(io.StringIO()), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            if p.get("junta"):  # projeto avançado: o código das etapas anteriores roda calado e sem sujar a prancha
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(compile(p["junta"], "<junta>", "exec"), ns)
                _CAMADAS.clear()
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
        _NOTA.clear()
        ns.update(_perto=_perto, _usa=_usa, _confere=_confere, _igual=_igual, _saida=txt, _camadas=_CAMADAS, _codigo=p["codigo"], math=math, re=re, json=json)
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()), warnings.catch_warnings():
            warnings.simplefilter("ignore")
            # nível avançado: a referência e os casos escondidos entram depois do código da pessoa; se uma chamada dela
            # quebrar aqui, o teste que depende do resultado falha e mostra o motivo
            camadas = len(_CAMADAS)
            for bloco in ast.parse(p.get("provas") or "").body:
                try:
                    exec(compile(ast.Module([bloco], []), "<provas>", "exec"), ns)
                except Exception as e:  # noqa: BLE001
                    r.setdefault("quebra", f"{type(e).__name__}: {e}"[:300])
            del _CAMADAS[camadas:]
            for i, teste in enumerate(p["verifica"]):
                try:
                    bom = bool(eval(teste, ns))
                except Exception as e:  # noqa: BLE001
                    bom = False
                    # um nome das provas que não chegou a existir é só o eco da quebra anterior, que já está guardada
                    if not ("quebra" in r and isinstance(e, NameError) and str(getattr(e, "name", "")).startswith("_")):
                        r["quebra"] = f"{type(e).__name__}: {e}"[:300]
                if not bom:
                    r["verifica"] = i
                    if _NOTA:
                        r["nota"] = dict(_NOTA)
                    break
            else:
                r["verifica"] = -1
    r["camadas"] = list(_CAMADAS)
    return json.dumps(r, allow_nan=False, default=str)
