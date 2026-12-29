"""a02 · XGBoost: profundidade, taxa, parada antecipada e a classe rara."""
from .pecas import XGB, P, escolha, escreva, ex, glossario, ideia, missao, numero, op

glossario({"corte": "cut", "treinar_xgb": "train_xgb", "treinar_raro": "train_rare", "proporcao": "ratio", "negativos": "negatives", "positivos": "positives", "parada": "stopping"})

_DADOS = '''import numpy as np
gerador = np.random.default_rng(3)
n = 1200
temperatura = gerador.uniform(22, 34, n)
nitrato = gerador.uniform(0, 3, n)
salinidade = gerador.uniform(5, 35, n)
luz = gerador.uniform(0, 1, n)
risco = 2.2 * ((temperatura > 29) & (nitrato > 1.8)) + 0.6 * luz - 0.03 * (salinidade - 20) + gerador.normal(0, 0.6, n)
X = np.column_stack([temperatura, nitrato, salinidade, luz])'''

_S1 = '''from xgboost import XGBClassifier
from sklearn.metrics import roc_auc_score

def treinar_xgb(x_treino, y_treino, x_val, y_val):
    modelo = XGBClassifier(n_estimators=1000, learning_rate=0.1, max_depth=3, early_stopping_rounds=20, eval_metric="logloss")
    modelo.fit(x_treino, y_treino, eval_set=[(x_val, y_val)], verbose=False)
    return modelo

''' + _DADOS + '''
floracao = (risco > 1.2).astype(int)
modelo = treinar_xgb(X[:700], floracao[:700], X[700:950], floracao[700:950])
print("«melhor rodada:|best round:»", getattr(modelo, "best_iteration", "«nenhuma, sem parada|none, no early stopping»"))
print("«AUC no teste:|test AUC:»", round(roc_auc_score(floracao[950:], modelo.predict_proba(X[950:])[:, 1]), 3))'''

_S2 = '''from xgboost import XGBClassifier
from sklearn.metrics import recall_score

def treinar_raro(X, y):
    proporcao = (y == 0).sum() / (y == 1).sum()
    corte = int(len(y) * 0.8)
    modelo = XGBClassifier(n_estimators=1000, learning_rate=0.1, max_depth=3, scale_pos_weight=proporcao,
                           early_stopping_rounds=20, eval_metric="aucpr")
    modelo.fit(X[:corte], y[:corte], eval_set=[(X[corte:], y[corte:])], verbose=False)
    return modelo

''' + _DADOS + '''
floracao = (risco > 2.45).astype(int)
print("«florações:|blooms:»", floracao.mean().round(3))
modelo = treinar_raro(X[:900], floracao[:900])
print("«recall no teste:|test recall:»", round(recall_score(floracao[900:], modelo.predict(X[900:])), 2))'''

_PROVA = '''import numpy as _np
from sklearn.metrics import roc_auc_score as _auc, recall_score as _rec
def _dados(s, n, corte):
    g = _np.random.default_rng(s)
    t, ni, sa, lu = g.uniform(22, 34, n), g.uniform(0, 3, n), g.uniform(5, 35, n), g.uniform(0, 1, n)
    r = 2.2 * ((t > 29) & (ni > 1.8)) + 0.6 * lu - 0.03 * (sa - 20) + g.normal(0, .6, n)
    return _np.column_stack([t, ni, sa, lu]), (r > corte).astype(int)
'''

MISSAO = missao(("XGBoost: profundidade, taxa e parada antecipada", "XGBoost: depth, rate and early stopping"), 40, "13",
    ("Prever a floração de algas com o XGBoost: escolher a profundidade, parar na rodada certa com eval_set e não deixar a classe rara sumir.", "Predict algal blooms with XGBoost: choose the depth, stop at the right round with eval_set and keep the rare class from vanishing."), [
    ideia(("Floração na baía", "A bloom in the bay"), [
        ("Quando a água esquenta e o nitrato sobe **ao mesmo tempo**, as algas explodem e o oxigênio some. A estação quer um alarme de véspera. Os dados têm temperatura, nitrato, salinidade e luz.", "When the water warms up and nitrate rises **at the same time**, algae explode and oxygen vanishes. The station wants a day-ahead alarm. The data has temperature, nitrate, salinity and light."),
        ("O **XGBoost** é o boosting da missão anterior com três reforços: freia cada árvore com **regularização** (`reg_lambda`, `gamma`), usa a curvatura do erro para escolher os cortes e sorteia linhas e colunas (`subsample`, `colsample_bytree`). Ele é uma biblioteca à parte, mas fala a língua do scikit-learn: `fit`, `predict`, `predict_proba`.", "**XGBoost** is the previous mission's boosting with three reinforcements: it brakes each tree with **regularisation** (`reg_lambda`, `gamma`), uses the curvature of the error to choose splits and samples rows and columns (`subsample`, `colsample_bytree`). It is a separate library, but it speaks scikit-learn's language: `fit`, `predict`, `predict_proba`.")]),
    ex(("Parar na rodada certa", "Stopping at the right round"), [
        ("Em vez de escrever a curva de validação à mão, passe a validação em `eval_set` e diga quantas rodadas sem melhora bastam em `early_stopping_rounds`. Depois do `fit`, `best_iteration` diz onde estava o fundo, e o `predict` já usa só as árvores até ali.", "Instead of writing the validation curve by hand, pass the validation set in `eval_set` and say how many rounds without improvement are enough in `early_stopping_rounds`. After `fit`, `best_iteration` tells where the bottom was, and `predict` already uses only the trees up to there."),
        ("O XGBoost baixa uns 6 MB na primeira vez que roda aqui: só nas missões que usam ele.", "XGBoost downloads about 6 MB the first time it runs here: only in the missions that use it.")],
        '''from xgboost import XGBClassifier

modelo = XGBClassifier(n_estimators=1000, learning_rate=0.1, max_depth=3,
                       early_stopping_rounds=20, eval_metric="logloss")
modelo.fit(x_treino, y_treino, eval_set=[(x_val, y_val)], verbose=False)
print(modelo.best_iteration)   # 40: umas 20 a mais foram feitas e descartadas; as outras ~940 nem chegaram a ser feitas || 40: about 20 more were built and dropped; the other ~940 were never built
print(modelo.predict_proba(x_teste)[:5, 1])''', quem="tavares",
        termo=(("Regularização", "Regularisation"), ("Um custo extra para árvores complicadas, somado ao erro. No XGBoost, reg_lambda encolhe o valor das folhas e gamma exige um ganho mínimo para fazer um corte.", "An extra cost for complicated trees, added to the error. In XGBoost, reg_lambda shrinks leaf values and gamma demands a minimum gain to make a split."))),
    ideia(("Os botões que mais importam", "The knobs that matter most"), [
        ("**`max_depth`**: quantas perguntas seguidas cada árvore faz. Com 1, cada árvore olha uma coluna só e o modelo não enxerga **interações** como “quente **e** com nitrato”. Entre 3 e 6 costuma bastar.", "**`max_depth`**: how many questions in a row each tree asks. With 1, each tree looks at a single column and the model cannot see **interactions** like “warm **and** high in nitrate”. Between 3 and 6 is usually enough."),
        ("**`learning_rate`** com **`n_estimators`**: andam juntos, e o early stopping acha o segundo. **`scale_pos_weight`**: quanto vale cada exemplo positivo. Com 5% de florações, o modelo aprende que dizer “nunca” acerta 95% das vezes, a não ser que cada floração pese mais.", "**`learning_rate`** with **`n_estimators`**: they go together, and early stopping finds the second. **`scale_pos_weight`**: how much each positive example is worth. With 5% blooms, the model learns that saying “never” is right 95% of the time, unless each bloom weighs more.")], quem="tavares"),
], [
    escolha(("A floração acontece quando está quente **e** o nitrato está alto. Por que um XGBoost com `max_depth=1` sai pior que um com `max_depth=3`?", "Blooms happen when it is warm **and** nitrate is high. Why does an XGBoost with `max_depth=1` do worse than one with `max_depth=3`?"), [
        op("Cada árvore de um corte olha uma coluna só, e somar efeitos separados não monta bem o “e”", "Each one-split tree looks at a single column, and adding separate effects cannot build the “and” well", "Com profundidade 2 ou mais, uma árvore pergunta a temperatura e depois o nitrato no mesmo ramo.", "With depth 2 or more, one tree asks about temperature and then nitrate in the same branch.", True),
        op("Com profundidade 1 o XGBoost não consegue usar a parada antecipada nem o eval_set", "With depth 1, XGBoost cannot use early stopping or the eval_set at all", "A parada funciona com qualquer profundidade.", "Stopping works with any depth."),
        op("Árvores rasas sempre decoram mais o treino que as fundas, então a validação piora bastante a cada rodada", "Shallow trees always memorise training more than deep ones, so validation gets much worse with every round", "É o contrário: rasas decoram menos. O problema aqui é o que elas não conseguem ver.", "It is the opposite: shallow trees memorise less. The problem here is what they cannot see."),
        op("O XGBoost só aceita profundidade 1 quando todas as colunas estão na mesma escala", "XGBoost only accepts depth 1 when every column is on the same scale", "Árvores não ligam para escala: cortam em qualquer valor.", "Trees do not care about scale: they split at any value.")],
        [("Quantas colunas uma árvore de um corte consegue olhar?", "How many columns can a one-split tree look at?"), ("Um “e” entre duas colunas precisa das duas perguntas no mesmo caminho da árvore.", "An “and” between two columns needs both questions on the same path of the tree."), ("Para achar “quem mora em Belém **e** tem bicicleta”, perguntar só a cidade, ou só a bicicleta, não basta.", "To find “who lives in Belém **and** owns a bike”, asking only the city, or only the bike, is not enough.")],
        ("Profundidade é o tamanho das interações que o modelo enxerga. Nos dados da baía, 3 já dá conta.", "Depth is the size of the interactions the model can see. In the bay data, 3 is already enough.")),
    escreva("treinar_xgb", ("Escreva `treinar_xgb(x_treino, y_treino, x_val, y_val)`, que devolve um **`XGBClassifier` treinado** que **para sozinho** olhando a validação e acerta bem em dados novos.", "Write `train_xgb(X_train, y_train, X_val, y_val)`, which returns a **trained `XGBClassifier`** that **stops on its own** by watching the validation set and does well on new data."),
        '''from xgboost import XGBClassifier
from sklearn.metrics import roc_auc_score

def treinar_xgb(x_treino, y_treino, x_val, y_val):
    # muitas rodadas no máximo; quem decide onde parar é a validação || many rounds at most; validation decides where to stop
    pass

''' + _DADOS + '''
floracao = (risco > 1.2).astype(int)
modelo = treinar_xgb(X[:700], floracao[:700], X[700:950], floracao[700:950])
if modelo is not None:
    print("«melhor rodada:|best round:»", getattr(modelo, "best_iteration", "«nenhuma, sem parada|none, no early stopping»"))
    print("«AUC no teste:|test AUC:»", round(roc_auc_score(floracao[950:], modelo.predict_proba(X[950:])[:, 1]), 3))''', _S1,
        [('type(_m).__name__ == "XGBClassifier"', "Devolva o `XGBClassifier` já treinado, e não as previsões.", "Return the already trained `XGBClassifier`, not the predictions."),
         ('_parou', "O modelo não parou sozinho. Dê `early_stopping_rounds` no construtor, `n_estimators` folgado e passe `eval_set=[(x_val, y_val)]` no `fit`.", "The model did not stop on its own. Give `early_stopping_rounds` in the constructor, a generous `n_estimators` and pass `eval_set=[(X_val, y_val)]` to `fit`."),
         ('_a > 0.875', "Parou, mas a AUC em dados novos ficou baixa. Profundidade 1 não enxerga o “quente e com nitrato”; taxa muito alta para cedo demais.", "It stopped, but the AUC on new data is low. Depth 1 cannot see “warm and high in nitrate”; a very high rate stops too early.")],
        [("Onde entra a validação: no construtor ou no `fit`?", "Where does validation go: in the constructor or in `fit`?"), ("`XGBClassifier(n_estimators=1000, learning_rate=0.1, max_depth=3, early_stopping_rounds=20)` e `fit(..., eval_set=[(x_val, y_val)], verbose=False)`.", "`XGBClassifier(n_estimators=1000, learning_rate=0.1, max_depth=3, early_stopping_rounds=20)` and `fit(..., eval_set=[(X_val, y_val)], verbose=False)`."), ("É a sua `curva_rodadas` da missão anterior, só que o XGBoost para no meio em vez de fazer as 1000.", "It is your `rounds_curve` from the previous mission, except XGBoost stops midway instead of doing all 1000.")],
        ("Uns 50 rodadas bastam com taxa 0,1. O teste ficou de fora de tudo: nem treinou, nem escolheu a rodada.", "About 50 rounds are enough with a rate of 0.1. The test set stayed out of everything: it neither trained nor chose the round."),
        provas=_PROVA + '''_X, _y = _dados(5, 1500, 1.2)
_m = treinar_xgb(_X[:900], _y[:900], _X[900:1150], _y[900:1150])
_parou = getattr(_m, "best_iteration", None) is not None and _m.best_iteration < _m.get_booster().num_boosted_rounds() - 1
_a = _auc(_y[1150:], _m.predict_proba(_X[1150:])[:, 1])''',
        erradas=[([(", early_stopping_rounds=20", "")], 2), ([("max_depth=3", "max_depth=1")], 3), ("from xgboost import XGBClassifier\ndef treinar_xgb(x_treino, y_treino, x_val, y_val):\n    return XGBClassifier(n_estimators=30).fit(x_treino, y_treino).predict(x_val)", 1)],
        outras=['''import xgboost as xgb
def treinar_xgb(x_treino, y_treino, x_val, y_val):
    m = xgb.XGBClassifier(n_estimators=3000, learning_rate=0.05, max_depth=4, subsample=0.8, colsample_bytree=0.8, early_stopping_rounds=50, random_state=0)
    return m.fit(x_treino, y_treino, eval_set=[(x_val, y_val)], verbose=False)'''], pacotes=XGB),
    numero(("Nos dados de treino há **950** dias sem floração e **50** com floração. Quanto vale o `scale_pos_weight` que deixa as duas classes com o mesmo peso total?", "The training data has **950** days without a bloom and **50** with one. What `scale_pos_weight` gives both classes the same total weight?"), 19,
           [("Quantas vezes os negativos são mais numerosos que os positivos?", "How many times more numerous are the negatives than the positives?"), ("A regra da documentação do XGBoost: negativos divididos por positivos.", "The rule from the XGBoost documentation: negatives divided by positives."), ("Com 300 negativos e 100 positivos: 300 / 100 = 3, cada positivo vale por 3.", "With 300 negatives and 100 positives: 300 / 100 = 3, each positive counts as 3.")],
           ("950 / 50 = 19. Cada floração passa a pesar como 19 dias calmos, e o modelo deixa de ganhar dizendo “nunca”.", "950 / 50 = 19. Each bloom now weighs as much as 19 calm days, and the model stops winning by saying “never”."), tol=0.01,
           erros=[(0.0526, "Essa é a conta invertida: positivos sobre negativos.", "That is the ratio upside down: positives over negatives.", 0.01), (0.05, "Essa é a fração de florações. O peso é negativos ÷ positivos.", "That is the share of blooms. The weight is negatives ÷ positives.")]),
    escreva("treinar_raro", ("Sem ajuda. Agora só uns 8% dos dias têm floração, e um alarme que perde floração não serve. Escreva `treinar_raro(X, y)`, que devolve um `XGBClassifier` treinado cujo **`predict`** (o corte 0,5) pegue **pelo menos 3 em cada 4 florações** de dados novos, sem virar um alarme que toca todo dia. Separe você mesmo a validação, se quiser parar cedo.", "No help this time. Now only about 8% of days have a bloom, and an alarm that misses blooms is useless. Write `train_rare(X, y)`, which returns a trained `XGBClassifier` whose **`predict`** (the 0.5 cut) catches **at least 3 in 4 blooms** on new data, without becoming an alarm that goes off every day. Split off your own validation set, if you want to stop early."),
        '''from xgboost import XGBClassifier
from sklearn.metrics import recall_score

def treinar_raro(X, y):
    pass

''' + _DADOS + '''
floracao = (risco > 2.45).astype(int)
print("«florações:|blooms:»", floracao.mean().round(3))
modelo = treinar_raro(X[:900], floracao[:900])
if modelo is not None:
    print("«recall no teste:|test recall:»", round(recall_score(floracao[900:], modelo.predict(X[900:])), 2))''', _S2,
        [('type(_m).__name__ == "XGBClassifier"', "Devolva o `XGBClassifier` já treinado.", "Return the already trained `XGBClassifier`."),
         ('_r >= 0.75', "O modelo perde floração demais no corte 0,5. Dê mais peso a cada floração com `scale_pos_weight` (negativos ÷ positivos, calculado a partir de `y`).", "The model misses too many blooms at the 0.5 cut. Give each bloom more weight with `scale_pos_weight` (negatives ÷ positives, computed from `y`)."),
         ('_alarme <= 0.25 and _a > 0.93', "Pega as florações, mas dá alarme em mais de 1 dia a cada 4: assim ninguém mais acredita nele. Peso grande demais ou árvores pobres demais (poucas rodadas, um corte só) fazem isso.", "It catches the blooms, but raises the alarm on more than 1 day in 4: nobody will believe it any more. A weight that is too big or trees that are too poor (few rounds, a single split) do that.")],
        [("Por que o corte 0,5 quase nunca dispara com 8% de positivos?", "Why does the 0.5 cut almost never fire with 8% positives?"), ("Calcule `(y == 0).sum() / (y == 1).sum()` dentro da função e passe em `scale_pos_weight`.", "Compute `(y == 0).sum() / (y == 1).sum()` inside the function and pass it as `scale_pos_weight`."), ("Separe os últimos 20% de `X` e `y` para o `eval_set`, como na outra função.", "Set aside the last 20% of `X` and `y` for the `eval_set`, as in the other function.")],
        ("Com peso perto de 12, o mesmo modelo pega uns 85% das florações. O custo são mais alarmes falsos: quem decide o equilíbrio é quem paga cada erro, como no Mundo 14.", "With a weight near 12, the same model catches about 85% of the blooms. The cost is more false alarms: the balance is decided by whoever pays for each error, as in World 14."),
        provas=_PROVA + '''_X, _y = _dados(5, 1500, 2.45)
_m = treinar_raro(_X[:1000], _y[:1000])
_r = _rec(_y[1000:], _m.predict(_X[1000:]))
_a = _auc(_y[1000:], _m.predict_proba(_X[1000:])[:, 1])
_alarme = float(_m.predict(_X[1000:]).mean())''',
        erradas=[([(", scale_pos_weight=proporcao", "")], 2), ("from xgboost import XGBClassifier\ndef treinar_raro(X, y):\n    return XGBClassifier(scale_pos_weight=20, n_estimators=3, max_depth=1).fit(X, y)", 3)],
        outras=['''from xgboost import XGBClassifier
def treinar_raro(X, y):
    peso = len(y) / y.sum() - 1
    return XGBClassifier(n_estimators=120, learning_rate=0.1, max_depth=2, scale_pos_weight=peso).fit(X, y)'''], pacotes=XGB),
], ("**XGBoost** = boosting com regularização. `max_depth` decide que interações ele enxerga; `eval_set` + `early_stopping_rounds` acham o `n_estimators`; com classe rara, `scale_pos_weight` = negativos ÷ positivos.", "**XGBoost** = boosting with regularisation. `max_depth` decides which interactions it can see; `eval_set` + `early_stopping_rounds` find `n_estimators`; with a rare class, `scale_pos_weight` = negatives ÷ positives."))
