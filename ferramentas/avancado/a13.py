"""a13 · Ponta da passarela: projeto aberto. A pessoa escreve a avaliação honesta, escolhe o modelo (boosting vale), decide o
limiar e escreve o relatório. Cada etapa é testada pelo comportamento, em dados que não aparecem, com o código dela mesma."""
from .pecas import SK, P, escolha, escreva, ex, glossario, ideia, missao, op

glossario({"avaliar": "evaluate", "escolher": "choose_model", "decidir_limiar": "pick_threshold", "relatorio_final": "final_report",
           "amonia": "ammonia", "mortandade": "die_off", "dobras": "folds", "candidatos": "candidates", "precisoes": "precisions",
           "recalls": "recalls", "validos": "valid", "melhor": "best", "corte_final": "final_cut", "positivos": "positives", "limiares": "thresholds"})

_DADOS = '''import numpy as np
import pandas as pd
gerador = np.random.default_rng(18)
n = 600
tabela = pd.DataFrame({"temperatura": gerador.normal(28, 2, n), "oxigenio": gerador.normal(5.5, 1.3, n),
                       "salinidade": gerador.uniform(5, 35, n), "chuva": gerador.exponential(20, n), "amonia": gerador.gamma(2, 0.15, n)})
risco = 2.2 * ((tabela.oxigenio < 4.5) & (tabela.temperatura > 28.5)) + 1.8 * (tabela.amonia > 0.55) + 0.02 * tabela.chuva + gerador.normal(0, 0.6, n)
mortandade = (risco > 1.5).astype(int)
tabela.loc[gerador.random(n) < 0.06, "oxigenio"] = np.nan'''

# dados escondidos: o mesmo processo, outra semente e outro tamanho
_ESC = '''import numpy as _np, pandas as _pd
def _dados(_s, _n):
    _g = _np.random.default_rng(_s)
    _t = _pd.DataFrame({"temperatura": _g.normal(28, 2, _n), "oxigenio": _g.normal(5.5, 1.3, _n), "salinidade": _g.uniform(5, 35, _n), "chuva": _g.exponential(20, _n), "amonia": _g.gamma(2, 0.15, _n)})
    _r = 2.2 * ((_t.oxigenio < 4.5) & (_t.temperatura > 28.5)) + 1.8 * (_t.amonia > 0.55) + 0.02 * _t.chuva + _g.normal(0, 0.6, _n)
    _t.loc[_g.random(_n) < 0.06, "oxigenio"] = _np.nan
    return _t, (_r > 1.5).astype(int)
from sklearn.model_selection import StratifiedKFold as _SKF, cross_val_score as _cvs, cross_val_predict as _cvp
from sklearn.pipeline import make_pipeline as _mp
from sklearn.impute import SimpleImputer as _SI
from sklearn.preprocessing import StandardScaler as _SS
from sklearn.linear_model import LogisticRegression as _LR
_lr = lambda: _mp(_SI(), _SS(), _LR())'''

_AVALIAR = '''from sklearn.model_selection import StratifiedKFold, cross_val_score

def avaliar(modelo, X, y):
    dobras = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)
    return float(cross_val_score(modelo, X, y, cv=dobras, scoring="roc_auc").mean())
'''
_ESCOLHER = '''from sklearn.ensemble import HistGradientBoostingClassifier

def escolher():
    return HistGradientBoostingClassifier(max_depth=3, max_iter=60)
'''
_LIMIAR = '''from sklearn.model_selection import cross_val_predict
from sklearn.metrics import precision_recall_curve

def decidir_limiar(modelo, X, y, recall_min):
    dobras = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)
    prob = cross_val_predict(modelo, X, y, cv=dobras, method="predict_proba")[:, 1]
    precisoes, recalls, limiares = precision_recall_curve(y, prob)
    validos = [(p, c, r) for p, r, c in zip(precisoes[:-1], recalls[:-1], limiares) if r >= recall_min]
    p, c, r = max(validos)
    return float(c), float(p), float(r)
'''
_RELATORIO = '''def relatorio_final(X, y):
    modelo = escolher()
    auc = avaliar(modelo, X, y)
    corte, p, r = decidir_limiar(modelo, X, y, 0.8)
    return "\\n".join([
        "«## Pergunta|## Question»", "«Quais semanas trazem risco de mortandade de caranguejo-uçá?|Which weeks bring a risk of mangrove crab die-off?»", "",
        "«## Dados|## Data»", f"{len(X)} «semanas|weeks», {y.mean():.0%} «com mortandade|with die-off», {X.isna().sum().sum()} «leituras faltando|missing readings».", "",
        "«## Modelo|## Model»", type(modelo).__name__, "",
        "«## Resultado|## Result»", f"AUC {auc:.2f} «na validação cruzada estratificada de 5 dobras|in stratified 5-fold cross-validation».",
        f"«Limiar|Threshold» {corte:.2f}: «precisão|precision» {p:.2f}, recall {r:.2f}.", "",
        "«## Limites|## Limits»", "«Dados simulados de uma estação; conferir com coletas reais antes de usar.|Simulated data from one station; check against real samples before use.»"])
'''

MISSAO = missao(("Ponta da passarela: projeto aberto com boosting", "End of the boardwalk: open project with boosting"), 90, "18",
    ("O projeto de fechamento: avaliar com honestidade, escolher o modelo (HistGradientBoosting, Random Forest, o que você quiser), decidir o limiar do alarme e escrever o relatório. O jogo confere tudo em dados que você não vê.", "The closing project: evaluate honestly, choose the model (HistGradientBoosting, Random Forest, whatever you like), decide the alarm threshold and write the report. The game checks everything on data you do not see."), [
    ideia(("A última plataforma", "The last platform"), [
        ("Na ponta da passarela fica a estação que mede a água do mangue toda semana: temperatura, oxigênio, salinidade, chuva e amônia. Às vezes os caranguejos-uçá morrem em massa. A pergunta é sua para responder: **quais semanas trazem risco de mortandade?**", "At the end of the boardwalk stands the station that measures the mangrove water every week: temperature, oxygen, salinity, rain and ammonia. Sometimes the mangrove crabs die in large numbers. The question is yours to answer: **which weeks bring a risk of die-off?**"),
        ("São quatro etapas, e cada uma usa o código que você escreveu na anterior: a **avaliação**, o **modelo**, o **limiar** e o **relatório**. O jogo troca os dados por outros, do mesmo jeito de medir, e confere se o seu código continua certo.", "There are four steps, and each one uses the code you wrote in the one before: the **evaluation**, the **model**, the **threshold** and the **report**. The game swaps the data for other data, measured the same way, and checks that your code is still right.")], quem="tavares"),
    ex(("Comece pela linha de base", "Start with a baseline"), [
        ("Antes de qualquer boosting, veja quanto um modelo simples consegue. A regressão logística com imputação e escala chega perto de **0,88** de AUC aqui. O seu modelo precisa passar de **0,90** nos dados escondidos.", "Before any boosting, see how far a simple model gets. Logistic regression with imputation and scaling gets close to **0.88** AUC here. Your model must go past **0.90** on the hidden data."),
        ("O risco vem de **combinações** (pouco oxigênio **e** água quente), e a regressão logística só soma efeitos. Árvores e boosting enxergam a combinação, e o `HistGradientBoostingClassifier` ainda aceita as leituras faltando sem imputação.", "The risk comes from **combinations** (low oxygen **and** warm water), and logistic regression only adds effects up. Trees and boosting see the combination, and `HistGradientBoostingClassifier` even accepts the missing readings without imputation.")],
        '''from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

simples = make_pipeline(SimpleImputer(), StandardScaler(), LogisticRegression())
print(avaliar(simples, tabela, mortandade))   # perto de 0,88 || close to 0.88''', quem="tavares"),
], [
    escreva("avaliar", ("**Avaliação.** Escreva `avaliar(modelo, X, y)`: a **média da AUC** numa validação cruzada **estratificada de 5 dobras**, embaralhada com `random_state=0`. O modelo que você recebe não pode sair treinado da função.", "**Evaluation.** Write `evaluate(model, X, y)`: the **mean AUC** over a **stratified 5-fold** cross-validation, shuffled with `random_state=0`. The model you receive must not leave the function trained."),
        '''from sklearn.model_selection import StratifiedKFold, cross_val_score

def avaliar(modelo, X, y):
    pass

''' + _DADOS + '''
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
print(avaliar(make_pipeline(SimpleImputer(), StandardScaler(), LogisticRegression()), tabela, mortandade))''',
        _AVALIAR + "\n" + _DADOS + '''
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
print(avaliar(make_pipeline(SimpleImputer(), StandardScaler(), LogisticRegression()), tabela, mortandade))''',
        [('_confere(lambda X, y: avaliar(_lr(), X, y), [(_X1, _y1)], lambda X, y: float(_cvs(_lr(), X, y, cv=_SKF(5, shuffle=True, random_state=0), scoring="roc_auc").mean()), 1e-9)', "Use `StratifiedKFold(n_splits=5, shuffle=True, random_state=0)` e `scoring=\"roc_auc\"`, e devolva a média.", "Use `StratifiedKFold(n_splits=5, shuffle=True, random_state=0)` and `scoring=\"roc_auc\"`, and return the mean."),
         ('(avaliar(_m := _lr(), _X1, _y1) is not None) and not hasattr(_m[-1], "coef_")', "O modelo recebido saiu treinado. Deixe o `cross_val_score` treinar cópias, sem chamar `fit` nele.", "The model you received came out trained. Let `cross_val_score` train copies, without calling `fit` on it.")],
        [("Que objeto escolhe as dobras, e que nome tem a métrica no `scoring`?", "Which object picks the folds, and what is the metric called in `scoring`?"), ("`StratifiedKFold(n_splits=5, shuffle=True, random_state=0)` vai no `cv=`; a AUC é `\"roc_auc\"`.", "`StratifiedKFold(n_splits=5, shuffle=True, random_state=0)` goes in `cv=`; AUC is `\"roc_auc\"`."), ("Estratificar mantém a mesma parte de semanas com mortandade em cada dobra.", "Stratifying keeps the same share of die-off weeks in every fold.")],
        ("Essa função é a régua do projeto inteiro: todo modelo que você testar passa por ela, com as mesmas dobras.", "This function is the ruler for the whole project: every model you try goes through it, with the same folds."),
        provas=_ESC + '''
_X1, _y1 = _dados(5, 300)''',
        erradas=[([("StratifiedKFold(n_splits=5, shuffle=True, random_state=0)", "5")], 1), ([('scoring="roc_auc"', 'scoring="accuracy"')], 1), ([("    return float(", "    modelo.fit(X, y)\n    return float(")], 2)],
        outras=['''from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import roc_auc_score
from sklearn import clone
import numpy as np
def avaliar(modelo, X, y):
    aucs = []
    for tr, te in StratifiedKFold(5, shuffle=True, random_state=0).split(X, y):
        m = clone(modelo).fit(X.iloc[tr], y.iloc[tr])
        aucs.append(roc_auc_score(y.iloc[te], m.predict_proba(X.iloc[te])[:, 1]))
    return float(np.mean(aucs))'''], pacotes=SK, criterio="avaliacao"),
    escreva("escolher", ("**Modelo.** Escreva `escolher()`: devolva o modelo que você quer usar, **sem treinar**. Pode ser boosting, floresta, um pipeline, o que quiser. O jogo avalia a sua escolha com a sua `avaliar`, em dados escondidos com leituras faltando: precisa passar de **0,90** de AUC. Se o modelo sorteia algo (floresta, subamostra), fixe o `random_state`: o relatório confere os números rodando de novo.", "**Model.** Write `choose_model()`: return the model you want to use, **untrained**. It can be boosting, a forest, a pipeline, anything. The game evaluates your choice with your `evaluate`, on hidden data with missing readings: it must go past **0.90** AUC. If the model draws anything at random (forest, subsampling), fix its `random_state`: the report checks the numbers by running again."),
        '''from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

def escolher():
    return make_pipeline(SimpleImputer(), StandardScaler(), LogisticRegression())

''' + _DADOS + '''
print(type(escolher()).__name__, avaliar(escolher(), tabela, mortandade))''',
        _ESCOLHER + "\n" + _DADOS + '''
print(type(escolher()).__name__, avaliar(escolher(), tabela, mortandade))''',
        [('hasattr(_e := escolher(), "fit") and hasattr(_e, "predict_proba") and not hasattr(_e, "classes_")', "Devolva um modelo **sem treinar** que tenha `fit` e `predict_proba`.", "Return an **untrained** model that has `fit` and `predict_proba`."),
         ('avaliar(escolher(), _X2, _y2) > 0.90', "Nos dados escondidos, a AUC ficou abaixo de 0,90. O risco vem de combinações: experimente árvores ou boosting.", "On the hidden data, AUC stayed below 0.90. The risk comes from combinations: try trees or boosting.")],
        [("A regressão logística soma efeitos. Que modelos enxergam “pouco oxigênio **e** água quente” juntos?", "Logistic regression adds effects up. Which models see “low oxygen **and** warm water” together?"), ("`HistGradientBoostingClassifier()` aceita `NaN` sem imputação; uma `RandomForestClassifier` precisa de um `SimpleImputer` na frente.", "`HistGradientBoostingClassifier()` accepts `NaN` without imputation; a `RandomForestClassifier` needs a `SimpleImputer` in front."), ("Profundidade menor e taxa mais baixa costumam ajudar com poucas centenas de semanas.", "Smaller depth and a lower rate tend to help with a few hundred weeks.")],
        ("Escolha feita com a régua honesta da etapa anterior, e conferida em dados que você não viu.", "A choice made with the honest ruler from the previous step, and checked on data you did not see."),
        provas=_ESC + '''
_X2, _y2 = _dados(7, 500)''',
        erradas=[([("    return HistGradientBoostingClassifier(max_depth=3, max_iter=60)", "    return HistGradientBoostingClassifier().fit([[0], [1], [0], [1]], [0, 1, 0, 1])")], 1)],
        outras=['''from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
def escolher():
    return make_pipeline(SimpleImputer(), RandomForestClassifier(n_estimators=150, random_state=0))''', '''from sklearn.ensemble import HistGradientBoostingClassifier
def escolher():
    return HistGradientBoostingClassifier()'''], pacotes=SK, criterio="modelo", junta=["a13.1"]),
    escolha(("A estação vai mandar um aviso para a equipe sair de barco e coletar água. Perder uma mortandade de verdade é bem pior que uma saída à toa. O que deve guiar o limiar?", "The station will send a notice for the team to go out by boat and sample the water. Missing a real die-off is much worse than a wasted trip. What should guide the threshold?"), [
op("Garantir um recall mínimo e, entre os limiares que garantem, ficar com a maior precisão", "Guarantee a minimum recall and, among the thresholds that do, keep the highest precision", "O custo diz qual erro dói mais: primeiro o piso de recall, depois o menor número de saídas à toa.", "The cost says which error hurts more: the recall floor first, then the fewest wasted trips.", True),
        op("Usar 0,5, que é o limiar que o `predict` já usa", "Use 0.5, the threshold `predict` already uses", "0,5 não sabe nada do custo da estação. Com poucas semanas de mortandade, ele perde muitas.", "0.5 knows nothing about the station's costs. With few die-off weeks, it misses many."),
        op("Escolher o limiar com a maior acurácia nos dados de treino", "Choose the threshold with the highest accuracy on the training data", "Acurácia trata os dois erros como iguais, e no treino o modelo parece melhor do que é.", "Accuracy treats both errors as equal, and on training data the model looks better than it is."),
        op("Escolher o limiar com a maior precisão de todas, seja qual for o recall que ele deixar para trás", "Choose the threshold with the highest precision of all, whatever recall it leaves behind on the way", "A maior precisão costuma vir com o recall lá embaixo: quase nenhum aviso, quase nenhuma mortandade pega.", "The highest precision usually comes with recall far down: hardly any notices, hardly any die-off caught.")],
        [("Qual erro custa mais caro para a estação?", "Which error costs the station more?"), ("Se perder mortandade é pior, o recall vira uma exigência, e a precisão o desempate.", "If missing a die-off is worse, recall becomes a requirement, and precision the tie-breaker."), ("Primeiro a regra que não pode quebrar, depois a melhor dentro dela.", "First the rule that cannot break, then the best within it.")],
        ("Piso de recall e, dentro dele, a maior precisão: a próxima etapa escreve exatamente essa regra.", "A recall floor and, within it, the highest precision: the next step writes exactly that rule.")),
    escreva("decidir_limiar", ("**Limiar.** Escreva `decidir_limiar(modelo, X, y, recall_min)`. Pegue as probabilidades **fora da dobra** (`cross_val_predict` com as mesmas 5 dobras da `avaliar`), percorra os limiares de `precision_recall_curve` e, entre os que têm recall ≥ `recall_min`, fique com o de **maior precisão** (empate: o limiar mais alto). Devolva `(limiar, precisao, recall)`.", "**Threshold.** Write `pick_threshold(model, X, y, min_recall)`. Get the **out-of-fold** probabilities (`cross_val_predict` with the same 5 folds as `evaluate`), go through the thresholds from `precision_recall_curve` and, among those with recall ≥ `min_recall`, keep the one with the **highest precision** (tie: the higher threshold). Return `(threshold, precision, recall)`."),
        '''from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.metrics import precision_recall_curve

def decidir_limiar(modelo, X, y, recall_min):
    pass

''' + _DADOS + '''
resposta = decidir_limiar(escolher(), tabela, mortandade, 0.8)
if resposta is not None:
    print("«limiar|threshold» %.2f, «precisão|precision» %.2f, recall %.2f" % resposta)''',
        _LIMIAR + "\n" + _DADOS + '''
resposta = decidir_limiar(escolher(), tabela, mortandade, 0.8)
if resposta is not None:
    print("«limiar|threshold» %.2f, «precisão|precision» %.2f, recall %.2f" % resposta)''',
        [('_confere(lambda r: decidir_limiar(_lr(), _X3, _y3, r), [(0.8,)], _ref, 1e-9)', "Probabilidades de `cross_val_predict(..., method=\"predict_proba\")[:, 1]` com `StratifiedKFold(5, shuffle=True, random_state=0)`; entre os limiares com recall ≥ `recall_min`, a maior precisão.", "Probabilities from `cross_val_predict(..., method=\"predict_proba\")[:, 1]` with `StratifiedKFold(5, shuffle=True, random_state=0)`; among thresholds with recall ≥ `min_recall`, the highest precision."),
         ('_confere(lambda r: decidir_limiar(_lr(), _X3, _y3, r), [(0.5,), (0.95,)], _ref, 1e-9)', "Empate de precisão fica com o limiar **mais alto**. E respeite o `recall_min` recebido.", "A precision tie goes to the **higher** threshold. And respect the `min_recall` you received.")],
        [("Quais limiares passam no piso de recall? Entre eles, qual tem a maior precisão?", "Which thresholds pass the recall floor? Among them, which has the highest precision?"), ("`precision_recall_curve` devolve uma precisão e um recall a mais que limiares: use `precisoes[:-1]` e `recalls[:-1]`.", "`precision_recall_curve` returns one more precision and recall than thresholds: use `precisions[:-1]` and `recalls[:-1]`."), ("`max` em tuplas `(precisao, limiar, recall)` resolve o empate pelo limiar mais alto.", "`max` over `(precision, threshold, recall)` tuples breaks ties by the higher threshold.")],
        ("O limiar saiu de probabilidades que o modelo nunca viu no treino. Por isso a precisão que ele promete é a que a equipe vai encontrar no barco.", "The threshold came from probabilities the model never saw in training. That is why the precision it promises is the one the team will find on the boat."),
        provas=_ESC + '''
from sklearn.metrics import precision_recall_curve as _prc
_X3, _y3 = _dados(6, 300)
_p3 = _cvp(_lr(), _X3, _y3, cv=_SKF(5, shuffle=True, random_state=0), method="predict_proba")[:, 1]
def _ref(r):
    _pp, _rr, _cc = _prc(_y3, _p3)
    _p, _c, _r = max((p, c, q) for p, q, c in zip(_pp[:-1], _rr[:-1], _cc) if q >= r)
    return float(_c), float(_p), float(_r)''',
        erradas=[([('prob = cross_val_predict(modelo, X, y, cv=dobras, method="predict_proba")[:, 1]', 'prob = modelo.fit(X, y).predict_proba(X)[:, 1]')], 1), ([("if r >= recall_min", "if r >= 0.8")], 2)],
        outras=['''import numpy as np
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.metrics import precision_score, recall_score
def decidir_limiar(modelo, X, y, recall_min):
    prob = cross_val_predict(modelo, X, y, cv=StratifiedKFold(5, shuffle=True, random_state=0), method="predict_proba")[:, 1]
    melhor = None
    for c in np.unique(prob):
        r = recall_score(y, prob >= c)
        if r >= recall_min:
            p = precision_score(y, prob >= c)
            if melhor is None or (p, c) >= (melhor[1], melhor[0]):
                melhor = (float(c), float(p), float(r))
    return melhor'''], pacotes=SK, criterio="limiar", junta=["a13.1", "a13.2"]),
    escreva("relatorio_final", ("**Relatório.** Escreva `relatorio_final(X, y)`: um texto com as seções `## Pergunta`, `## Dados`, `## Modelo`, `## Resultado` e `## Limites`, nessa ordem. Diga quantas semanas havia, a AUC (duas casas) e o limiar para recall de 0,8 (duas casas). Os números saem **das suas funções**, rodando nos dados recebidos.", "**Report.** Write `final_report(X, y)`: a text with the sections `## Question`, `## Data`, `## Model`, `## Result` and `## Limits`, in that order. Say how many weeks there were, the AUC (two decimals) and the threshold for a recall of 0.8 (two decimals). The numbers come **from your functions**, running on the data you receive."),
        '''def relatorio_final(X, y):
    return ""

''' + _DADOS + '''
print(relatorio_final(tabela, mortandade))''', _RELATORIO + "\n" + _DADOS + '''
print(relatorio_final(tabela, mortandade))''',
        [('[_t.find(s) for s in _S] == sorted(_t.find(s) for s in _S) and min(_t.find(s) for s in _S) >= 0', "Faltam seções, ou estão fora de ordem: `## Pergunta`, `## Dados`, `## Modelo`, `## Resultado`, `## Limites`.", "Sections are missing or out of order: `## Question`, `## Data`, `## Model`, `## Result`, `## Limits`."),
         ('str(len(_X4)) in _t', "O número de semanas precisa sair de `len(X)`, dos dados recebidos.", "The number of weeks must come from `len(X)`, from the data you received."),
         ('_tem(avaliar(escolher(), _X4, _y4))', "A AUC, com duas casas, precisa sair da sua `avaliar` com o modelo da `escolher`, nos dados recebidos.", "The AUC, with two decimals, must come from your `evaluate` with the model from `choose_model`, on the data you received."),
         ('_tem(decidir_limiar(escolher(), _X4, _y4, 0.8)[0])', "O limiar, com duas casas, precisa sair da sua `decidir_limiar` com recall mínimo de 0,8.", "The threshold, with two decimals, must come from your `pick_threshold` with a minimum recall of 0.8.")],
        [("Que funções você já tem, e qual número sai de cada uma?", "Which functions do you already have, and which number comes out of each?"), ("`f\"{auc:.2f}\"` escreve duas casas; junte as linhas com `\"\\n\".join(...)`.", "`f\"{auc:.2f}\"` writes two decimals; join the lines with `\"\\n\".join(...)`."), ("Na seção de limites, diga o que você não sabe: dados de uma estação só, simulados.", "In the limits section, say what you do not know: data from a single station, simulated.")],
        ("O relatório se escreve sozinho com os números do seu próprio código. Troque os dados e ele continua verdadeiro.", "The report writes itself with the numbers from your own code. Swap the data and it stays true."),
        provas=_ESC + '''
_X4, _y4 = _dados(9, 200)
_t = relatorio_final(_X4, _y4) or ""
_S = ["«## Pergunta|## Question»", "«## Dados|## Data»", "«## Modelo|## Model»", "«## Resultado|## Result»", "«## Limites|## Limits»"]
_tem = lambda v: f"{v:.2f}" in _t or f"{v:.2f}".replace(".", ",") in _t''',
        erradas=[([('"«## Limites|## Limits»", ', "")], 1), ([("{len(X)} «semanas|weeks»", "600 «semanas|weeks»")], 2), ([("AUC {auc:.2f}", "AUC 0.51")], 3)],
        outras=[], pacotes=SK, criterio="relatorio", junta=["a13.1", "a13.2", "a13.4"]),
], ("Projeto fechado: uma **avaliação honesta** que serve de régua, um **modelo escolhido** por ela e conferido em dados escondidos, um **limiar** decidido pelo custo com probabilidades fora da dobra e um **relatório** que se escreve com os seus números.", "Project closed: an **honest evaluation** that works as the ruler, a **model chosen** by it and checked on hidden data, a **threshold** decided by cost with out-of-fold probabilities and a **report** that writes itself with your numbers."),
    projeto=True, rubrica=[{"id": "avaliacao", "peso": 25, "nome": P("Avaliação honesta", "Honest evaluation")}, {"id": "modelo", "peso": 30, "nome": P("Modelo escolhido", "Chosen model")},
                           {"id": "limiar", "peso": 20, "nome": P("Limiar pelo custo", "Threshold by cost")}, {"id": "relatorio", "peso": 25, "nome": P("Relatório", "Report")}])
