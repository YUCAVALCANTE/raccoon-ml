"""a12 · Modelo em produção: joblib, prever() que recusa entrada ruim e o PSI dos sensores."""
from .pecas import NP, SK, P, escolha, escreva, ex, glossario, ideia, missao, numero, op

glossario({"COLUNAS": "COLUMNS", "FAIXAS": "RANGES", "treinar_e_salvar": "train_and_save", "prever": "predict_rows", "psi": "psi", "caminho": "path", "carregado": "loaded", "faixas_ok": "valid_ranges",
           "motivo": "reason", "ok": "ok", "referencia": "reference", "atual": "current", "bordas": "edges", "esperado": "expected", "visto": "seen",
           "pedidos": "requests", "respostas": "responses", "funil": "pipe", "oxigenio": "oxygen"})

_DADOS = '''import numpy as np
gerador = np.random.default_rng(12)
n = 600
temperatura = gerador.normal(28, 1.5, n)
salinidade = gerador.uniform(5, 35, n)
oxigenio = gerador.normal(6, 1, n)
X = np.column_stack([temperatura, salinidade, oxigenio])
floracao = ((temperatura - 28) * 1.2 - (oxigenio - 6) * 1.5 + gerador.normal(0, 1, n) > 1).astype(int)'''

_S1 = '''import joblib
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

def treinar_e_salvar(X, y, caminho):
    funil = make_pipeline(StandardScaler(), LogisticRegression()).fit(X, y)
    joblib.dump(funil, caminho)
    return funil

''' + _DADOS + '''
treinar_e_salvar(X, floracao, "alarme.joblib")
carregado = joblib.load("alarme.joblib")
print(carregado)
print(carregado.predict_proba(X[:3])[:, 1].round(2))'''

_S2 = '''COLUNAS = ["temperatura", "salinidade", "oxigenio"]
FAIXAS = {"temperatura": (10, 40), "salinidade": (0, 45), "oxigenio": (0, 15)}

def prever(modelo, linhas):
    respostas = []
    for linha in linhas:
        motivo = None
        for c in COLUNAS:
            v = linha.get(c)
            if isinstance(v, bool) or not isinstance(v, (int, float)) or v != v or not FAIXAS[c][0] <= v <= FAIXAS[c][1]:
                motivo = c
                break
        if motivo:
            respostas.append({"ok": False, "motivo": motivo})
        else:
            x = [[linha[c] for c in COLUNAS]]
            respostas.append({"ok": True, "previsao": float(modelo.predict_proba(x)[0, 1])})
    return respostas

from sklearn.linear_model import LogisticRegression
''' + _DADOS + '''
modelo = LogisticRegression().fit(X, floracao)
pedidos = [{"temperatura": 31.0, "salinidade": 20, "oxigenio": 4.5},
           {"temperatura": "31", "salinidade": 20, "oxigenio": 4.5},
           {"temperatura": 29.0, "salinidade": 999, "oxigenio": 6.0},
           {"temperatura": 27.5, "oxigenio": 6.2}]
for r in prever(modelo, pedidos):
    print(r)'''

_S3 = '''def psi(referencia, atual, faixas=10):
    bordas = np.quantile(referencia, np.linspace(0, 1, faixas + 1))
    bordas[0], bordas[-1] = -np.inf, np.inf
    esperado = np.histogram(referencia, bordas)[0] / len(referencia)
    visto = np.histogram(atual, bordas)[0] / len(atual)
    esperado, visto = np.maximum(esperado, 1e-4), np.maximum(visto, 1e-4)
    return float(np.sum((visto - esperado) * np.log(visto / esperado)))

gerador = np.random.default_rng(3)
referencia = gerador.normal(28, 1.5, 2000)
print("«mesma sonda:     |same probe:      »", round(psi(referencia, gerador.normal(28, 1.5, 500)), 3))
print("«sonda nova, +1 °C:|new probe, +1 °C: »", round(psi(referencia, gerador.normal(29, 1.5, 500)), 3))'''

MISSAO = missao(("Modelo em produção: joblib, prever() e PSI", "A model in production: joblib, predict_rows() and PSI"), 40, "17",
    ("Levar o alarme de floração para fora do caderno: salvar o pipeline inteiro com joblib, escrever um prever() que recusa entrada ruim com o motivo e medir com o PSI quando os sensores mudaram.", "Take the bloom alarm out of the notebook: save the whole pipeline with joblib, write a predict_rows() that refuses bad input with a reason and measure with PSI when the sensors changed."), [
    ideia(("Do caderno para a sonda", "From the notebook to the probe"), [
        ("O alarme de floração vai rodar sozinho, todo dia, ligado à sonda da baía. Três coisas mudam quando o modelo sai do caderno: ele precisa ser **guardado** e carregado igualzinho; vai receber **entradas ruins** (texto, valor faltando, 999); e o mundo vai **mudar** sem avisar, como no Mundo 17.", "The bloom alarm will run on its own, every day, wired to the bay probe. Three things change when the model leaves the notebook: it must be **saved** and loaded exactly as it was; it will receive **bad input** (text, missing values, 999); and the world will **change** without warning, as in World 17."),
        ("Guarde o **pipeline inteiro**, com a escala junto. Se você salvar só o modelo, alguém vai esquecer de padronizar a entrada, e o alarme vai responder bobagem sem dar erro nenhum.", "Save the **whole pipeline**, scaler included. If you save only the model, someone will forget to standardise the input, and the alarm will answer nonsense without raising any error.")], quem="tavares"),
    ex(("joblib guarda, prever() protege", "joblib saves, predict_rows() protects"), [
        ("`joblib.dump(funil, \"alarme.joblib\")` grava o objeto treinado num arquivo; `joblib.load` traz de volta, pronto para o `predict`. Abra só arquivos que você mesmo gravou: carregar um `.joblib` executa código.", "`joblib.dump(pipe, \"alarme.joblib\")` writes the trained object to a file; `joblib.load` brings it back, ready for `predict`. Only open files you saved yourself: loading a `.joblib` runs code."),
        ("Na frente do modelo vai uma função que **confere cada linha**: as colunas estão lá? São números? Estão numa faixa possível? Linha ruim recebe uma resposta clara com o motivo, em vez de uma previsão inventada.", "In front of the model goes a function that **checks each row**: are the columns there? Are they numbers? Are they in a possible range? A bad row gets a clear answer with the reason, instead of a made-up prediction.")],
        '''import joblib

joblib.dump(funil, "alarme.joblib")
carregado = joblib.load("alarme.joblib")
print(carregado.predict_proba([[31.0, 20, 4.5]])[0, 1])   # mesma resposta de antes || same answer as before
print(carregado.predict_proba([[31.0, 20, 999]])[0, 1])   # responde, e não devia || it answers, and it should not''', quem="tavares"),
    ideia(("O PSI mede a mudança", "PSI measures the change"), [
        ("O **PSI** (índice de estabilidade da população) compara como uma coluna se distribuía no treino com como ela chega agora. Divida a referência em 10 faixas com o mesmo número de leituras e compare as proporções: `PSI = Σ (atual − referência) · ln(atual / referência)`.", "**PSI** (population stability index) compares how a column was spread in training with how it arrives now. Split the reference into 10 bins with the same number of readings and compare the proportions: `PSI = Σ (current − reference) · ln(current / reference)`."),
        ("Regra de bolso do mercado: abaixo de **0,1**, estável; de 0,1 a **0,25**, vale olhar; acima, a coluna mudou e o modelo precisa ser conferido. Faixa vazia vira uma proporção mínima, para o logaritmo não explodir.", "Industry rule of thumb: below **0.1**, stable; from 0.1 to **0.25**, worth a look; above that, the column changed and the model needs checking. An empty bin gets a minimum proportion, so the logarithm does not blow up.")], quem="tavares",
        termo=(("PSI", "PSI"), ("Population Stability Index: soma de (atual − referência) × ln(atual / referência) nas faixas da referência. Mede quanto a distribuição de uma coluna mudou desde o treino.", "Population Stability Index: the sum of (current − reference) × ln(current / reference) over the reference bins. It measures how much a column's distribution changed since training."))),
], [
    escolha(("O alarme usa `StandardScaler` e `LogisticRegression` num pipeline. O que gravar com `joblib`?", "The alarm uses `StandardScaler` and `LogisticRegression` in a pipeline. What should be saved with `joblib`?"), [
        op("O pipeline inteiro, já treinado: a escala e o modelo viajam juntos", "The whole trained pipeline: the scaler and the model travel together", "Quem carregar chama `predict` nos valores crus e recebe a resposta certa.", "Whoever loads it calls `predict` on raw values and gets the right answer.", True),
        op("Só a LogisticRegression, que é a parte que aprende de verdade", "Only the LogisticRegression, which is the part that really learns", "A escala também aprendeu (média e desvio do treino). Sem ela, a entrada chega na escala errada.", "The scaler learned too (training mean and spread). Without it, input arrives on the wrong scale."),
        op("Os coeficientes num arquivo de texto, para qualquer linguagem ler", "The coefficients in a text file, so any language can read them", "Dá para fazer, mas sem a escala e a ordem das colunas eles não servem.", "It can be done, but without the scaler and the column order they are useless."),
        op("Os dados de treino, para treinar de novo toda vez que o alarme ligar", "The training data, so it can retrain every time the alarm starts", "Treinar de novo a cada vez muda o modelo sem ninguém ver, e é lento.", "Retraining each time changes the model unseen, and it is slow.")],
        [("Que partes do pipeline aprenderam alguma coisa no `fit`?", "Which parts of the pipeline learned something during `fit`?"), ("O `StandardScaler` guarda a média e o desvio do treino.", "`StandardScaler` stores the training mean and spread."), ("Mandar o bolo sem a receita do recheio: quem recebe monta outro bolo.", "Sending the cake without the filling recipe: whoever receives it builds another cake.")],
        ("O pipeline é a unidade de entrega: pré-processamento e modelo, juntos, num arquivo só.", "The pipeline is the unit of delivery: preprocessing and model, together, in one file.")),
    escreva("treinar_e_salvar", ("Escreva `treinar_e_salvar(X, y, caminho)`: treine um **pipeline** com `StandardScaler` e `LogisticRegression`, grave-o com `joblib` no `caminho` e devolva o pipeline treinado.", "Write `train_and_save(X, y, path)`: train a **pipeline** with `StandardScaler` and `LogisticRegression`, save it with `joblib` at `path` and return the trained pipeline."),
        '''import joblib
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

def treinar_e_salvar(X, y, caminho):
    pass

''' + _DADOS + '''
treinar_e_salvar(X, floracao, "alarme.joblib")
import os
if os.path.exists("alarme.joblib"):
    carregado = joblib.load("alarme.joblib")
    print(carregado)
    print(carregado.predict_proba(X[:3])[:, 1].round(2))''', _S1,
        [('_os.path.exists("_teste.joblib")', "O arquivo não foi gravado. Use `joblib.dump(objeto, caminho)` com o caminho recebido.", "The file was not written. Use `joblib.dump(object, path)` with the path you received."),
         ('type(_c).__name__ == "Pipeline" and any(type(p).__name__ == "StandardScaler" for p in _c.named_steps.values())', "O arquivo precisa guardar o pipeline inteiro, com o `StandardScaler` dentro.", "The file must hold the whole pipeline, with the `StandardScaler` inside."),
         ('_r is not None and (_c.predict_proba(_X)[:, 1] == _r.predict_proba(_X)[:, 1]).all()', "Devolva o mesmo pipeline treinado que foi gravado: o carregado precisa responder igual.", "Return the same trained pipeline that was saved: the loaded one must answer the same.")],
        [("O que entra no `make_pipeline`, e o que vai para o arquivo?", "What goes into `make_pipeline`, and what goes into the file?"), ("`funil = make_pipeline(StandardScaler(), LogisticRegression()).fit(X, y)` e `joblib.dump(funil, caminho)`.", "`pipe = make_pipeline(StandardScaler(), LogisticRegression()).fit(X, y)` and `joblib.dump(pipe, path)`."), ("Confira carregando de volta: o `print` mostra os dois passos.", "Check by loading it back: the `print` shows both steps.")],
        ("Um arquivo, e qualquer programa em Python com o mesmo scikit-learn recebe o alarme pronto. Anote a versão do scikit-learn junto: arquivos de versões diferentes podem não abrir.", "One file, and any Python program with the same scikit-learn gets the alarm ready. Note the scikit-learn version alongside: files from different versions may not open."),
        provas='''import os as _os, joblib as _jl, numpy as _np
_g = _np.random.default_rng(4)
_X = _g.normal(0, 1, (120, 3)) * [1.5, 9, 1] + [28, 20, 6]
_y = (_X[:, 0] - 28 > 0).astype(int)
_r = treinar_e_salvar(_X, _y, "_teste.joblib")
_c = _jl.load("_teste.joblib") if _os.path.exists("_teste.joblib") else None''',
        erradas=[([("    joblib.dump(funil, caminho)\n", "")], "FileNotFoundError"), ([("make_pipeline(StandardScaler(), LogisticRegression())", "LogisticRegression()")], 2), ([("    return funil", "    return LogisticRegression().fit(X[:50], y[:50])")], 3)],
        outras=['''import joblib
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
def treinar_e_salvar(X, y, caminho):
    p = Pipeline([("escala", StandardScaler()), ("modelo", LogisticRegression(max_iter=500))])
    p.fit(X, y)
    with open(caminho, "wb") as f:
        joblib.dump(p, f)
    return p'''], pacotes=SK),
    escreva("prever", ("Escreva `prever(modelo, linhas)`. Cada linha é um dicionário. Para cada uma, confira `temperatura`, `salinidade` e `oxigenio`, **nessa ordem**: a coluna precisa existir, ser número (`int` ou `float`, não texto nem `NaN`) e estar na faixa de `FAIXAS` (pontas valem). Na primeira que falhar, responda **`{\"ok\": False, \"motivo\": coluna}`**; se todas passarem, **`{\"ok\": True, \"previsao\": probabilidade}`**.", "Write `predict_rows(model, rows)`. Each row is a dictionary. For each one, check `temperature`, `salinity` and `oxygen`, **in that order**: the column must exist, be a number (`int` or `float`, not text or `NaN`) and be within `RANGES` (ends included). At the first one that fails, answer **`{\"ok\": False, \"reason\": column}`**; if all pass, **`{\"ok\": True, \"prediction\": probability}`**."),
        '''COLUNAS = ["temperatura", "salinidade", "oxigenio"]
FAIXAS = {"temperatura": (10, 40), "salinidade": (0, 45), "oxigenio": (0, 15)}

def prever(modelo, linhas):
    respostas = []
    return respostas

from sklearn.linear_model import LogisticRegression
''' + _DADOS + '''
modelo = LogisticRegression().fit(X, floracao)
pedidos = [{"temperatura": 31.0, "salinidade": 20, "oxigenio": 4.5},
           {"temperatura": "31", "salinidade": 20, "oxigenio": 4.5},
           {"temperatura": 29.0, "salinidade": 999, "oxigenio": 6.0},
           {"temperatura": 27.5, "oxigenio": 6.2}]
for r in prever(modelo, pedidos):
    print(r)''', _S2,
        [('_confere(lambda l: prever(_m, l), [([_boa],)], lambda l: _ref(_m, l))', "Linha boa: `{'ok': True, 'previsao': ...}`, com a probabilidade da classe 1 (`predict_proba(...)[0, 1]`), as colunas na ordem de `COLUNAS`.", "A good row: `{'ok': True, 'prediction': ...}`, with the class-1 probability (`predict_proba(...)[0, 1]`), the columns in `COLUMNS` order."),
         ('_confere(lambda l: prever(_m, l), [([{"temperatura": 28.0, "oxigenio": 6.0}, {"temperatura": 28.0, "salinidade": 20}],)], lambda l: _ref(_m, l))', "Coluna faltando: responda `ok` falso com o nome dela em `motivo`, sem parar com erro.", "A missing column: answer `ok` false with its name in `reason`, without stopping with an error."),
         ('_confere(lambda l: prever(_m, l), [([{"temperatura": "31", "salinidade": 20, "oxigenio": 5}, {"temperatura": 28.0, "salinidade": float("nan"), "oxigenio": 5}, {"temperatura": 28.0, "salinidade": 20, "oxigenio": True}],)], lambda l: _ref(_m, l))', "Texto, `NaN` e `True` não são números para o alarme. `NaN` é o único valor diferente de si mesmo (`v != v`).", "Text, `NaN` and `True` are not numbers to the alarm. `NaN` is the only value not equal to itself (`v != v`)."),
         ('_confere(lambda l: prever(_m, l), [([{"temperatura": 40, "salinidade": 0, "oxigenio": 15}, {"temperatura": 9.9, "salinidade": 999, "oxigenio": 5}, {"temperatura": 25.0, "salinidade": 46, "oxigenio": -1}],)], lambda l: _ref(_m, l))', "Fora da faixa também é motivo, e o motivo é a **primeira** coluna que falha. As pontas da faixa valem.", "Out of range is a reason too, and the reason is the **first** column that fails. The ends of the range count.")],
        [("Para cada linha, o que pode dar errado em cada coluna?", "For each row, what can go wrong in each column?"), ("`v = linha.get(c)` devolve `None` quando falta; `isinstance(v, (int, float))` filtra texto; `isinstance(v, bool)` precisa vir antes, porque `True` também é `int`.", "`v = row.get(c)` returns `None` when missing; `isinstance(v, (int, float))` filters out text; `isinstance(v, bool)` must come first, because `True` is also an `int`."), ("Na portaria, quem não tem crachá não entra, e o porteiro diz por quê.", "At the front desk, whoever has no badge does not get in, and the guard says why.")],
        ("O 999 da sonda agora recebe “salinidade” como motivo, em vez de um alarme falso. É assim que se descobre um sensor quebrado no primeiro dia, e não no fim do mês.", "The probe's 999 now gets “salinity” as its reason, instead of a false alarm. That is how a broken sensor is found on day one, not at the end of the month."),
        provas='''import numpy as _np
from sklearn.linear_model import LogisticRegression as _LR
_g = _np.random.default_rng(5)
_X = _g.normal(0, 1, (100, 3)) * [1.5, 9, 1] + [28, 20, 6]
_m = _LR().fit(_X, (_X[:, 0] > 28).astype(int))
_boa = {"temperatura": 30.5, "salinidade": 18, "oxigenio": 5.0}
_C = ["temperatura", "salinidade", "oxigenio"]
_F = {"temperatura": (10, 40), "salinidade": (0, 45), "oxigenio": (0, 15)}
def _ref(m, ls):
    out = []
    for l in ls:
        bad = next((c for c in _C if isinstance(l.get(c), bool) or not isinstance(l.get(c), (int, float)) or l[c] != l[c] or not _F[c][0] <= l[c] <= _F[c][1]), None)
        out.append({"ok": False, "motivo": bad} if bad else {"ok": True, "previsao": float(m.predict_proba([[l[c] for c in _C]])[0, 1])})
    return out''',
        erradas=[([("isinstance(v, bool) or ", "")], 3), ([("not FAIXAS[c][0] <= v <= FAIXAS[c][1]", "not FAIXAS[c][0] < v < FAIXAS[c][1]")], 4)],
        outras=['''import math
import numpy as np
COLUNAS = ["temperatura", "salinidade", "oxigenio"]
FAIXAS = {"temperatura": (10, 40), "salinidade": (0, 45), "oxigenio": (0, 15)}
def valido(v, a, b):
    return type(v) in (int, float) and not math.isnan(v) and a <= v <= b
def prever(modelo, linhas):
    saida = []
    for l in linhas:
        ruim = [c for c in COLUNAS if not valido(l.get(c), *FAIXAS[c])]
        if ruim:
            saida.append({"ok": False, "motivo": ruim[0]})
        else:
            saida.append({"ok": True, "previsao": float(modelo.predict_proba(np.array([[l[c] for c in COLUNAS]]))[0][1])})
    return saida'''], pacotes=SK),
    numero(("Numa coluna dividida em **duas** faixas, o treino tinha **50%** em cada. Agora chegam **80%** na primeira e **20%** na segunda. Quanto dá o **PSI**? Use ln(1,6) ≈ 0,47 e ln(0,4) ≈ −0,92.", "In a column split into **two** bins, training had **50%** in each. Now **80%** arrive in the first and **20%** in the second. What is the **PSI**? Use ln(1.6) ≈ 0.47 and ln(0.4) ≈ −0.92."), 0.417,
           [("Cada faixa contribui com (atual − referência) × ln(atual / referência).", "Each bin contributes (current − reference) × ln(current / reference)."), ("Primeira: (0,8 − 0,5) × ln(1,6). Segunda: (0,2 − 0,5) × ln(0,4).", "First: (0.8 − 0.5) × ln(1.6). Second: (0.2 − 0.5) × ln(0.4)."), ("0,3 × 0,47 = 0,141 e (−0,3) × (−0,92) = 0,276. Some.", "0.3 × 0.47 = 0.141 and (−0.3) × (−0.92) = 0.276. Add them.")],
           ("0,141 + 0,276 ≈ 0,42: bem acima de 0,25. As duas parcelas são positivas: o PSI nunca é negativo, e qualquer mudança soma.", "0.141 + 0.276 ≈ 0.42: well above 0.25. Both terms are positive: PSI is never negative, and any change adds up."), tol=0.01,
           erros=[(0.141, "Essa é só a primeira faixa. Some a segunda.", "That is only the first bin. Add the second.", 0.005), (-0.135, "O sinal da segunda parcela: (−0,3) × (−0,92) é positivo.", "The sign of the second term: (−0.3) × (−0.92) is positive.", 0.01)]),
    escreva("psi", ("Sem ajuda. Escreva `psi(referencia, atual, faixas=10)`: as bordas das faixas são os **quantis da referência** (as pontas viram `-inf` e `inf`); calcule a proporção de cada faixa nos dois conjuntos, troque proporções abaixo de **0,0001** por 0,0001 e devolva **Σ (atual − referência) · ln(atual / referência)**.", "No help this time. Write `psi(reference, current, bins=10)`: the bin edges are the **reference quantiles** (the ends become `-inf` and `inf`); compute each bin's proportion in both sets, replace proportions below **0.0001** with 0.0001 and return **Σ (current − reference) · ln(current / reference)**."),
        '''import numpy as np

def psi(referencia, atual, faixas=10):
    pass

gerador = np.random.default_rng(3)
referencia = gerador.normal(28, 1.5, 2000)
print(psi(referencia, gerador.normal(28, 1.5, 500)))
print(psi(referencia, gerador.normal(29, 1.5, 500)))''', "import numpy as np\n\n" + _S3,
        [('_confere(psi, [(_ref1, _ref1)], _ref)', "Comparar a referência com ela mesma dá PSI zero. As bordas saem de `np.quantile(referencia, np.linspace(0, 1, faixas + 1))`.", "Comparing the reference with itself gives a PSI of zero. The edges come from `np.quantile(reference, np.linspace(0, 1, bins + 1))`."),
         ('_confere(psi, [(_ref1, _mesma), (_ref1, _quente)], _ref, 1e-6)', "Proporção de cada faixa: contagem ÷ tamanho do conjunto, nos dois. Depois some (atual − referência) × ln(atual ÷ referência).", "Each bin's proportion: count ÷ set size, for both. Then add up (current − reference) × ln(current ÷ reference)."),
         ('_confere(psi, [(_ref1, _longe), (_ref2, _ref2 + 0.3, 5)], _ref, 1e-6)', "Com faixas vazias, o logaritmo explode: troque proporções abaixo de 0,0001 por 0,0001. E respeite o número de `faixas` recebido.", "With empty bins, the logarithm blows up: replace proportions below 0.0001 with 0.0001. And respect the number of `bins` received.")],
        [("Como fazer 10 faixas com o mesmo número de leituras da referência?", "How do you make 10 bins with the same number of reference readings?"), ("`np.histogram(x, bordas)[0] / len(x)` dá as proporções; `np.maximum(p, 1e-4)` evita o zero.", "`np.histogram(x, edges)[0] / len(x)` gives the proportions; `np.maximum(p, 1e-4)` avoids zero."), ("As pontas `-inf` e `inf` garantem que leitura nova mais quente que todas ainda caia na última faixa.", "The `-inf` and `inf` ends make sure a new reading hotter than all the others still falls in the last bin.")],
        ("Mesma sonda: PSI perto de 0,01. Sonda nova, 1 °C mais quente: passa de 0,25. É o número que dispara a revisão do modelo antes que os alarmes errados apareçam.", "Same probe: PSI near 0.01. New probe, 1 °C warmer: past 0.25. That is the number that triggers a model review before the wrong alarms show up."),
        provas='''import numpy as _np
def _ref(r, a, f=10):
    b = _np.quantile(r, _np.linspace(0, 1, f + 1))
    b[0], b[-1] = -_np.inf, _np.inf
    e = _np.maximum(_np.histogram(r, b)[0] / len(r), 1e-4)
    v = _np.maximum(_np.histogram(a, b)[0] / len(a), 1e-4)
    return float(_np.sum((v - e) * _np.log(v / e)))
_g = _np.random.default_rng(10)
_ref1 = _g.normal(28, 1.5, 3000)
_mesma, _quente, _longe = _g.normal(28, 1.5, 800), _g.normal(29, 1.5, 800), _g.normal(40, 1, 300)
_ref2 = _g.uniform(0, 10, 1000)''',
        erradas=[([("np.maximum(esperado, 1e-4), np.maximum(visto, 1e-4)", "esperado, visto")], 3), ([("np.log(visto / esperado)", "np.log(esperado / visto)")], 2), ([("np.linspace(0, 1, faixas + 1)", "np.linspace(0, 1, 11)")], 3)],
        outras=['''import numpy as np
import pandas as pd
def psi(referencia, atual, faixas=10):
    q = list(np.quantile(referencia, np.linspace(0, 1, faixas + 1)))
    q[0], q[-1] = -np.inf, np.inf
    e = pd.cut(pd.Series(referencia), q, right=False).value_counts(sort=False, normalize=True).clip(lower=1e-4).values
    a = pd.cut(pd.Series(atual), q, right=False).value_counts(sort=False, normalize=True).clip(lower=1e-4).values
    return float(((a - e) * np.log(a / e)).sum())'''], pacotes=SK),
], ("Em produção: grave o **pipeline inteiro** com `joblib`; ponha na frente um `prever()` que **recusa entrada ruim com o motivo**; e vigie as colunas com o **PSI** (abaixo de 0,1 estável, acima de 0,25 mudou).", "In production: save the **whole pipeline** with `joblib`; put a `predict_rows()` in front that **refuses bad input with a reason**; and watch the columns with **PSI** (below 0.1 stable, above 0.25 changed)."))
