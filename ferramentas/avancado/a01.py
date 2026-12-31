"""a01 · Boosting do zero e HistGradientBoosting: árvores pequenas que corrigem o erro das anteriores."""
from .pecas import SK, P, escolha, escreva, ex, glossario, ideia, missao, numero, op

glossario({"rodada": "round_no", "gerador": "rng", "rodadas": "rounds", "taxa": "rate", "toco": "stump", "residuo": "residual", "residuos": "residuals", "boosting": "boosting",
           "curva_rodadas": "rounds_curve", "treinar_hgb": "train_hgb", "maes": "maes", "soma": "running", "inicio": "start", "arvores": "trees", "prever_agora": "predict_now", "melhor": "best"})

_DADOS = '''import numpy as np
gerador = np.random.default_rng(7)
mare = gerador.uniform(0, 3, 300)
chuva = gerador.uniform(0, 40, 300)
salinidade = 12 + 6 * mare - 0.25 * chuva + 3 * np.sin(2 * mare) + gerador.normal(0, 1, 300)
X = np.column_stack([mare, chuva])'''

_S1 = '''from sklearn.tree import DecisionTreeRegressor

def boosting(X, y, rodadas, taxa):
    previsao = np.full(len(y), y.mean())
    for _ in range(rodadas):
        residuo = y - previsao
        toco = DecisionTreeRegressor(max_depth=1).fit(X, residuo)
        previsao = previsao + taxa * toco.predict(X)
    return previsao

''' + _DADOS + '''
for r in (0, 10, 100):
    p = boosting(X, salinidade, r, 0.1)
    print(r, "rodadas:", round(np.abs(salinidade - p).mean(), 2))'''

_S2 = '''from sklearn.tree import DecisionTreeRegressor

def curva_rodadas(x_treino, y_treino, x_val, y_val, rodadas, taxa):
    previsao = np.full(len(y_treino), y_treino.mean())
    previsao_val = np.full(len(y_val), y_treino.mean())
    maes = []
    for _ in range(rodadas):
        toco = DecisionTreeRegressor(max_depth=1).fit(x_treino, y_treino - previsao)
        previsao = previsao + taxa * toco.predict(x_treino)
        previsao_val = previsao_val + taxa * toco.predict(x_val)
        maes.append(float(np.abs(y_val - previsao_val).mean()))
    return maes

''' + _DADOS + '''
maes = curva_rodadas(X[:200], salinidade[:200], X[200:], salinidade[200:], 300, 0.3)
melhor = int(np.argmin(maes)) + 1
print("«melhor rodada:|best round:»", melhor, "MAE", round(min(maes), 2))
plotar(range(1, 301), maes, tipo="linha", nome="MAE")'''

_S3 = '''from sklearn.ensemble import HistGradientBoostingRegressor

def treinar_hgb(X, y):
    modelo = HistGradientBoostingRegressor(max_iter=1000, early_stopping=True, validation_fraction=0.2, n_iter_no_change=10, random_state=0)
    return modelo.fit(X, y)

''' + _DADOS + '''
X[::9, 1] = np.nan  # o pluviômetro falhou em alguns dias || the rain gauge failed on some days
modelo = treinar_hgb(X, salinidade)
print("«parou em|stopped at»", modelo.n_iter_, "«rodadas|rounds»")'''

_PROVA = '''import numpy as _np
def _dados(semente, n=240):
    g = _np.random.default_rng(semente)
    a, b = g.uniform(0, 3, n), g.uniform(0, 40, n)
    return _np.column_stack([a, b]), 12 + 6 * a - 0.25 * b + 3 * _np.sin(2 * a) + g.normal(0, 1, n)
'''

MISSAO = missao(("Boosting do zero e HistGradientBoosting", "Boosting from scratch and HistGradientBoosting"), 40, "06",
    ("Montar o gradient boosting com árvores de um corte só, achar a rodada certa de parar e passar para o HistGradientBoosting do scikit-learn.", "Build gradient boosting from one-split trees, find the right round to stop and move on to scikit-learn's HistGradientBoosting."), [
    ideia(("A salinidade da foz", "The salinity at the estuary"), [
        ("A estação quer prever a **salinidade** da foz a partir da maré e da chuva, para saber quando o caranguejo-uçá sai da toca. Uma árvore funda decora; uma rasa erra demais. No Mundo 06 a floresta resolveu fazendo **muitas árvores votarem juntas**.", "The station wants to predict **salinity** at the estuary from tide and rain, to know when the mangrove crabs leave their burrows. A deep tree memorises; a shallow one misses too much. In World 06 the forest solved it by having **many trees vote together**."),
        ("O **boosting** faz o contrário: as árvores entram **uma depois da outra**, e cada nova aprende só o que as anteriores ainda erram. É a ideia por trás do XGBoost e do LightGBM, que vêm nas próximas missões.", "**Boosting** does the opposite: trees come in **one after another**, and each new one learns only what the previous ones still get wrong. It is the idea behind XGBoost and LightGBM, coming in the next missions.")]),
    ex(("Duas rodadas à mão", "Two rounds by hand"), [
        ("Comece com o palpite mais simples: a **média**. O que sobra, `y - previsão`, é o **resíduo**. Uma árvore de um corte só (um **toco**) aprende o resíduo, e a previsão anda um pouco na direção dele.", "Start with the simplest guess: the **mean**. What is left, `y - prediction`, is the **residual**. A one-split tree (a **stump**) learns the residual, and the prediction moves a little towards it."),
        ("O passo é multiplicado pela **taxa de aprendizado** (`learning_rate`). Com taxa 0,1, cada árvore corrige só 10% do que viu: precisa de mais rodadas, mas decora menos.", "The step is multiplied by the **learning rate**. With a rate of 0.1, each tree fixes only 10% of what it saw: it needs more rounds, but memorises less.")],
        '''import numpy as np
from sklearn.tree import DecisionTreeRegressor

y = np.array([18.0, 24.0, 23.0, 15.0])
X = np.array([[0.5], [2.5], [2.0], [0.2]])   # maré em metros || tide in metres
previsao = np.full(4, y.mean())               # [20, 20, 20, 20]
for rodada in (1, 2):
    residuo = y - previsao
    toco = DecisionTreeRegressor(max_depth=1).fit(X, residuo)
    previsao = previsao + 0.5 * toco.predict(X)
    print(rodada, previsao)
# 1 [18.25 21.75 21.75 18.25]
# 2 [18.79 22.29 22.29 16.63]''', quem="tavares",
        termo=(("Resíduo", "Residual"), ("O que o modelo ainda erra em cada exemplo: valor real menos previsão. No boosting, cada árvore nova é treinada para prever o resíduo das anteriores.", "What the model still gets wrong on each example: true value minus prediction. In boosting, each new tree is trained to predict the residual of the previous ones."))),
    ideia(("Quando parar", "When to stop"), [
        ("No treino, o erro do boosting só cai: com rodadas suficientes ele decora tudo. Na **validação** o erro cai, chega a um fundo e volta a subir. A rodada do fundo é onde parar: isso é **early stopping** (parada antecipada).", "On training data, boosting error only goes down: with enough rounds it memorises everything. On **validation** the error falls, reaches a bottom and rises again. The bottom round is where to stop: that is **early stopping**."),
        ("O `HistGradientBoostingRegressor` faz tudo isso sozinho e rápido: agrupa cada coluna em até 255 faixas, aceita **valores faltando** (`NaN`) sem imputar e, com `early_stopping=True`, para quando a validação interna não melhora por `n_iter_no_change` rodadas (o padrão só liga isso acima de 10 mil linhas).", "`HistGradientBoostingRegressor` does all this on its own and fast: it groups each column into at most 255 bins, accepts **missing values** (`NaN`) without imputing and, with `early_stopping=True`, stops when the internal validation does not improve for `n_iter_no_change` rounds (by default this only switches on above 10,000 rows).")], quem="tavares",
        termo=(("Early stopping", "Early stopping"), ("Parar de acrescentar árvores quando o erro numa validação separada para de cair. Evita que o boosting decore o treino.", "Stop adding trees when the error on a separate validation set stops falling. It keeps boosting from memorising the training data."))),
], [
    numero(("A previsão inicial é a média, **20**. Para uma amostra com salinidade real 26, o toco da primeira rodada prevê resíduo **+6**. Com taxa de aprendizado **0,1**, qual é a nova previsão para ela?", "The starting prediction is the mean, **20**. For a sample with true salinity 26, the first round's stump predicts a residual of **+6**. With a learning rate of **0.1**, what is its new prediction?"), 20.6,
           [("A previsão anda na direção do resíduo, mas quanto?", "The prediction moves towards the residual, but by how much?"), ("Nova previsão = previsão antiga + taxa × o que o toco previu.", "New prediction = old prediction + rate × what the stump predicted."), ("Com previsão 10, resíduo previsto −4 e taxa 0,5: 10 + 0,5 × (−4) = 8.", "With prediction 10, predicted residual −4 and rate 0.5: 10 + 0.5 × (−4) = 8.")],
           ("20 + 0,1 × 6 = 20,6. Ela anda só um décimo do caminho: as próximas árvores continuam o trabalho.", "20 + 0.1 × 6 = 20.6. It moves only a tenth of the way: the next trees carry on the work."), tol=0.001,
           erros=[(26, "Isso seria taxa 1: a árvore corrigiria tudo de uma vez e decoraria o ruído.", "That would be a rate of 1: the tree would fix everything at once and memorise the noise."), (0.6, "Esse é só o passo. Some à previsão antiga.", "That is just the step. Add it to the old prediction.")]),
    escreva("boosting", ("Escreva `boosting(X, y, rodadas, taxa)`. Comece com a média de `y` e, a cada rodada, treine um `DecisionTreeRegressor(max_depth=1)` no resíduo e ande `taxa` vezes o que ele prevê. Devolva as previsões finais para o próprio `X`.", "Write `boosting(X, y, rounds, rate)`. Start with the mean of `y` and, each round, train a `DecisionTreeRegressor(max_depth=1)` on the residual and move `rate` times what it predicts. Return the final predictions for `X` itself."),
        '''from sklearn.tree import DecisionTreeRegressor

def boosting(X, y, rodadas, taxa):
    # 1. previsão inicial: a média de y || 1. starting prediction: the mean of y
    # 2. em cada rodada: resíduo, toco, passo || 2. each round: residual, stump, step
    pass

''' + _DADOS + '''
for r in (0, 10, 100):
    p = boosting(X, salinidade, r, 0.1)
    if p is not None:
        print(r, "rodadas:", round(np.abs(salinidade - p).mean(), 2))''', _S1,
        [('_confere(boosting, [_c(1, 0, .1)], _ref)', "Com zero rodadas, a função devolve a média de `y` repetida, uma por exemplo.", "With zero rounds, the function returns the mean of `y` repeated, one per example."),
         ('_confere(boosting, [_c(2, 1, 1.0), _c(3, 1, .3)], _ref, 1e-4)', "Uma rodada: o toco aprende `y - previsão` (o resíduo), não `y`. A previsão anda `taxa` vezes o que ele prevê.", "One round: the stump learns `y - prediction` (the residual), not `y`. The prediction moves `rate` times what it predicts."),
         ('_confere(boosting, [_c(4, 25, .1), _c(5, 60, .3)], _ref, 1e-4)', "Com várias rodadas, o resíduo precisa ser recalculado a cada volta, com a previsão já atualizada.", "Over many rounds, the residual must be recomputed each time, with the prediction already updated.")],
        [("O que a próxima árvore deveria aprender: `y` ou o que ainda falta?", "What should the next tree learn: `y`, or what is still missing?"), ("`previsao = np.full(len(y), y.mean())` e, no laço, `toco = DecisionTreeRegressor(max_depth=1).fit(X, y - previsao)`.", "`prediction = np.full(len(y), y.mean())` and, in the loop, `stump = DecisionTreeRegressor(max_depth=1).fit(X, y - prediction)`."), ("Como corrigir uma redação em várias passadas: cada revisor lê a versão já corrigida e mexe só no que ainda está errado.", "Like editing an essay over several passes: each reviewer reads the already-corrected version and changes only what is still wrong.")],
        ("Você escreveu um gradient boosting de verdade. Com 100 rodadas o MAE de treino cai de uns 3,7 para perto de 0,7: falta saber se isso vale fora do treino.", "You wrote a real gradient boosting. With 100 rounds the training MAE falls from about 3.7 to near 0.7: what is left is knowing whether that holds outside training."),
        provas=_PROVA + '''from sklearn.tree import DecisionTreeRegressor as _A
def _ref(X, y, rodadas, taxa):
    p = _np.full(len(y), y.mean())
    for _ in range(rodadas):
        p = p + taxa * _A(max_depth=1).fit(X, y - p).predict(X)
    return p
def _c(s, r, t):
    X, y = _dados(s)
    return (X, y, r, t)''',
        erradas=[([("fit(X, residuo)", "fit(X, y)")], 2), ([("previsao = previsao + taxa * toco.predict(X)", "previsao = y.mean() + taxa * toco.predict(X)")], 3), ([("np.full(len(y), y.mean())", "np.zeros(len(y))")], 1)],
        outras=['''import numpy as np
from sklearn.tree import DecisionTreeRegressor
def boosting(X, y, rodadas, taxa):
    arvores = []
    inicio = float(np.mean(y))
    def prever_agora():
        return inicio + taxa * sum((a.predict(X) for a in arvores), np.zeros(len(y)))
    for _ in range(rodadas):
        arvores.append(DecisionTreeRegressor(max_depth=1, random_state=0).fit(X, y - prever_agora()))
    return prever_agora()'''], pacotes=SK),
    escreva("curva_rodadas", ("Agora com validação. Escreva `curva_rodadas(x_treino, y_treino, x_val, y_val, rodadas, taxa)`: o mesmo boosting, treinado só no treino, devolvendo a **lista do MAE na validação depois de cada rodada** (o primeiro item é depois da rodada 1).", "Now with validation. Write `rounds_curve(X_train, y_train, X_val, y_val, rounds, rate)`: the same boosting, trained on training data only, returning the **list of validation MAE after each round** (the first item is after round 1)."),
        '''from sklearn.tree import DecisionTreeRegressor

def curva_rodadas(x_treino, y_treino, x_val, y_val, rodadas, taxa):
    maes = []
    # a validação começa da média do TREINO e anda com os mesmos tocos || validation starts from the TRAINING mean and moves with the same stumps
    return maes

''' + _DADOS + '''
maes = curva_rodadas(X[:200], salinidade[:200], X[200:], salinidade[200:], 300, 0.3)
if maes:
    melhor = int(np.argmin(maes)) + 1
    print("«melhor rodada:|best round:»", melhor, "MAE", round(min(maes), 2))
    plotar(range(1, 301), maes, tipo="linha", nome="MAE")''', _S2,
        [('isinstance(curva_rodadas(*_c(1, 5)), list) and len(curva_rodadas(*_c(1, 5))) == 5', "Devolva uma lista com um MAE por rodada: 5 rodadas, 5 números.", "Return a list with one MAE per round: 5 rounds, 5 numbers."),
         ('_confere(curva_rodadas, [_c(2, 3)], _ref, 1e-4)', "A validação começa da média do **treino** (a validação não pode ensinar nada) e recebe `taxa × toco.predict(x_val)` dos mesmos tocos.", "Validation starts from the **training** mean (validation cannot teach anything) and receives `rate × stump.predict(X_val)` from the same stumps."),
         ('_confere(curva_rodadas, [_c(3, 40), _c(4, 80)], _ref, 1e-4)', "O MAE é a média de `|y_val - previsão_val|`, medido depois de cada rodada.", "MAE is the mean of `|y_val - val_prediction|`, measured after each round.")],
        [("Quem treina os tocos, e quem só é medido?", "Who trains the stumps, and who is only measured?"), ("Guarde duas previsões: uma do treino (para o resíduo) e outra da validação (para o MAE). As duas começam em `y_treino.mean()`.", "Keep two predictions: one for training (for the residual) and one for validation (for the MAE). Both start at `y_train.mean()`."), ("Treino de corrida: você treina numa pista e cronometra em outra, sem mudar o treino por causa do cronômetro.", "Running practice: you train on one track and time yourself on another, without changing your training because of the stopwatch.")],
        ("Com taxa 0,3 a curva de validação desce rápido e depois fica quase plana: o ganho das últimas centenas de rodadas é pequeno. A rodada do menor erro é o `n_estimators` honesto, achado sem olhar o teste; numa curva plana, ficar com menos rodadas custa quase nada.", "With a rate of 0.3 the validation curve drops fast and then goes almost flat: the last few hundred rounds gain little. The round with the lowest error is the honest `n_estimators`, found without looking at the test set; on a flat curve, keeping fewer rounds costs almost nothing."),
        provas=_PROVA + '''from sklearn.tree import DecisionTreeRegressor as _A
def _ref(a, b, c, d, rodadas, taxa):
    p, q, m = _np.full(len(b), b.mean()), _np.full(len(d), b.mean()), []
    for _ in range(rodadas):
        t = _A(max_depth=1).fit(a, b - p)
        p, q = p + taxa * t.predict(a), q + taxa * t.predict(c)
        m.append(float(_np.abs(d - q).mean()))
    return m
def _c(s, r):
    X, y = _dados(s)
    return (X[:160], y[:160], X[160:], y[160:], r, .3)''',
        erradas=[([("np.full(len(y_val), y_treino.mean())", "np.full(len(y_val), y_val.mean())")], 2), ([("float(np.abs(y_val - previsao_val).mean())", "float(np.abs(y_treino - previsao).mean())")], 2)],
        pacotes=SK, semPrancha=False, painel={"eixo_x": P("rodada", "round"), "eixo_y": P("MAE na validação", "validation MAE")}),
    escreva("treinar_hgb", ("Sem ajuda. O pluviômetro falha em alguns dias (`NaN`). Escreva `treinar_hgb(X, y)`, que devolve um **`HistGradientBoostingRegressor` já treinado** que **para sozinho** antes de 1000 rodadas e erra pouco em dados novos. Não impute nada.", "No help this time. The rain gauge fails on some days (`NaN`). Write `train_hgb(X, y)`, which returns an **already trained `HistGradientBoostingRegressor`** that **stops on its own** before 1000 rounds and errs little on new data. Do not impute anything."),
        '''from sklearn.ensemble import HistGradientBoostingRegressor

def treinar_hgb(X, y):
    pass

''' + _DADOS + '''
X[::9, 1] = np.nan  # o pluviômetro falhou em alguns dias || the rain gauge failed on some days
modelo = treinar_hgb(X, salinidade)
if modelo is not None:
    print("«parou em|stopped at»", modelo.n_iter_, "«rodadas|rounds»")''', _S3,
        [('type(_m).__name__ == "HistGradientBoostingRegressor"', "Devolva um `HistGradientBoostingRegressor` treinado (com `.fit(X, y)`), e não as previsões.", "Return a trained `HistGradientBoostingRegressor` (with `.fit(X, y)`), not the predictions."),
         ('_m.n_iter_ < _m.max_iter', "O modelo usou todas as rodadas que tinha. Ligue `early_stopping=True` e dê `max_iter` folgado (uns 1000) para ele ter onde parar.", "The model used every round it had. Turn on `early_stopping=True` and give a generous `max_iter` (around 1000) so it has room to stop."),
         ('_mae < 1.18', "Parou, mas erra demais nos dados novos. Uma taxa muito alta ou `n_iter_no_change` muito pequeno param cedo demais.", "It stopped, but errs too much on new data. A rate that is too high or a tiny `n_iter_no_change` stop too early.")],
        [("Que dois parâmetros controlam a parada?", "Which two parameters control stopping?"), ("`early_stopping=True`, `validation_fraction=0.2` e `n_iter_no_change=10`, com `max_iter=1000`.", "`early_stopping=True`, `validation_fraction=0.2` and `n_iter_no_change=10`, with `max_iter=1000`."), ("Você mesmo fez isso na curva de validação: ele separa um pedaço do treino, mede a cada rodada e para quando não melhora.", "You did this yourself in the validation curve: it sets aside part of the training data, measures every round and stops when there is no improvement.")],
        ("O mesmo algoritmo que você escreveu, com faixas no lugar dos valores, `NaN` tratado como um ramo próprio da árvore e a parada embutida.", "The same algorithm you wrote, with bins instead of raw values, `NaN` treated as its own branch of the tree and stopping built in."),
        provas=_PROVA + '''_X, _y = _dados(11, 1000)
_X[::15, 1] = _np.nan
_m = treinar_hgb(_X[:600], _y[:600])
_mae = float(_np.abs(_m.predict(_X[600:]) - _y[600:]).mean())''',
        erradas=[([("early_stopping=True", "early_stopping=False")], 2), ("from sklearn.ensemble import HistGradientBoostingRegressor\ndef treinar_hgb(X, y):\n    return HistGradientBoostingRegressor(max_iter=1000, early_stopping=True, n_iter_no_change=1, learning_rate=1.0, random_state=1).fit(X, y)", 3), ("from sklearn.ensemble import GradientBoostingRegressor\ndef treinar_hgb(X, y):\n    return GradientBoostingRegressor().fit(np.nan_to_num(X), y)", 1)],
        outras=['''from sklearn.ensemble import HistGradientBoostingRegressor
def treinar_hgb(X, y):
    return HistGradientBoostingRegressor(max_iter=800, learning_rate=0.05, early_stopping=True, random_state=1).fit(X, y)'''], pacotes=SK),
    escolha(("Você baixou a taxa de aprendizado de 0,3 para 0,03, sem mexer em mais nada. O que esperar?", "You lowered the learning rate from 0.3 to 0.03, changing nothing else. What should you expect?"), [
        op("O fundo da curva de validação chega bem mais tarde, perto de dez vezes mais rodadas", "The bottom of the validation curve comes much later, around ten times as many rounds", "Cada árvore corrige um décimo do que corrigia: a mesma descida pede mais passos, e costuma chegar um pouco mais baixo.", "Each tree fixes a tenth of what it did: the same descent takes more steps, and usually ends a little lower.", True),
        op("O modelo decora mais o treino, porque cada árvore passa a corrigir menos erros", "The model memorises training more, since each tree now fixes fewer errors", "É o contrário: passos menores decoram menos. A taxa baixa funciona como freio.", "It is the opposite: smaller steps memorise less. A low rate works as a brake."),
        op("Nada muda: a taxa de aprendizado só deixa o treino mais rápido ou mais lento", "Nothing changes: the learning rate only makes training faster or slower", "Ela muda quantas rodadas são boas e onde fica o fundo da curva.", "It changes how many rounds are good and where the bottom of the curve is."),
        op("O erro de validação sobe, porque o modelo final passa a ter menos árvores", "Validation error rises, because the final model now has fewer trees", "Com taxa menor ele precisa de mais árvores, não de menos.", "With a lower rate it needs more trees, not fewer.")],
        [("Se cada passo é menor, o que acontece com o número de passos?", "If each step is smaller, what happens to the number of steps?"), ("Taxa e número de rodadas andam juntos: dividir uma por 10 pede umas 10 vezes mais da outra.", "Rate and number of rounds go together: dividing one by 10 asks for about 10 times more of the other."), ("Descer uma escada de degraus baixos: mais degraus, mesma altura, menos tropeço.", "Walking down stairs with low steps: more steps, same height, fewer stumbles.")],
        ("Taxa baixa + early stopping é a receita padrão: ele acha sozinho quantas rodadas a taxa pede.", "Low rate + early stopping is the standard recipe: it finds on its own how many rounds the rate needs.")),
], ("**Boosting**: cada árvore aprende o **resíduo** das anteriores e anda só `learning_rate` do caminho. O número certo de rodadas sai da **validação** (early stopping). O `HistGradientBoosting` faz isso rápido e aceita `NaN`.", "**Boosting**: each tree learns the **residual** of the previous ones and moves only `learning_rate` of the way. The right number of rounds comes from **validation** (early stopping). `HistGradientBoosting` does it fast and accepts `NaN`."))
