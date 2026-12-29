"""a10 · Comparação pareada, bootstrap, RandomizedSearchCV e validação aninhada."""
from .pecas import NP, SK, P, escolha, escreva, ex, glossario, ideia, missao, op

glossario({"comparar_pareado": "paired_compare", "intervalo_bootstrap": "bootstrap_interval", "busca_aleatoria": "random_search", "cv_aninhada": "nested_cv",
           "notas_a": "scores_a", "notas_b": "scores_b", "diferencas": "differences", "vitorias_b": "wins_b", "repeticoes": "reps", "semente": "seed",
           "medias_": "means_", "sorteio": "draw", "espaco": "space", "busca_": "search_", "interna": "inner", "externa": "outer"})

_NOTAS = '''notas_a = np.array([0.80, 0.86, 0.74, 0.83, 0.79, 0.88, 0.77, 0.84, 0.81, 0.78])   # árvore || tree
notas_b = np.array([0.82, 0.87, 0.77, 0.85, 0.80, 0.90, 0.79, 0.85, 0.84, 0.79])   # floresta || forest'''

_DADOS = '''from sklearn.datasets import make_classification
X, y = make_classification(n_samples=400, n_features=12, n_informative=5, flip_y=0.08, random_state=7)'''

_S1 = '''def comparar_pareado(notas_a, notas_b):
    diferencas = np.asarray(notas_b) - np.asarray(notas_a)
    return float(diferencas.mean()), int((diferencas > 0).sum())

''' + _NOTAS + '''
print("«desvio de cada um:|spread of each:»", notas_a.std().round(3), notas_b.std().round(3))
print(comparar_pareado(notas_a, notas_b))'''

_S2 = '''def intervalo_bootstrap(notas_a, notas_b, repeticoes, semente):
    diferencas = np.asarray(notas_b) - np.asarray(notas_a)
    gerador = np.random.default_rng(semente)
    sorteio = gerador.integers(0, len(diferencas), (repeticoes, len(diferencas)))
    medias_ = diferencas[sorteio].mean(axis=1)
    return tuple(float(v) for v in np.percentile(medias_, [2.5, 97.5]))

''' + _NOTAS + '''
print(intervalo_bootstrap(notas_a, notas_b, 5000, 0))'''

_S3 = '''from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import RandomizedSearchCV

def busca_aleatoria(X, y):
    espaco = {"max_depth": list(range(1, 16)), "min_samples_leaf": list(range(1, 40))}
    busca_ = RandomizedSearchCV(DecisionTreeClassifier(random_state=0), espaco, n_iter=20, cv=5, random_state=0)
    return busca_.fit(X, y)

''' + _DADOS + '''
busca_ = busca_aleatoria(X, y)
print(busca_.best_params_, round(busca_.best_score_, 3))'''

_S4 = '''from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import GridSearchCV, cross_val_score

def cv_aninhada(X, y):
    interna = GridSearchCV(DecisionTreeClassifier(random_state=0), {"max_depth": [1, 2, 3, 4, 6, 8]}, cv=3)
    return float(cross_val_score(interna, X, y, cv=5).mean())

''' + _DADOS + '''
interna = GridSearchCV(DecisionTreeClassifier(random_state=0), {"max_depth": [1, 2, 3, 4, 6, 8]}, cv=5).fit(X, y)
print("«nota da própria busca:|the search's own score:»", round(interna.best_score_, 3))
print("«validação aninhada:   |nested validation:    »", round(cv_aninhada(X, y), 3))'''

MISSAO = missao(("Comparação pareada, RandomizedSearchCV e validação aninhada", "Paired comparison, RandomizedSearchCV and nested cross-validation"), 40, "12",
    ("Comparar dois modelos dobra a dobra, pôr um intervalo de bootstrap na diferença, buscar hiperparâmetros com RandomizedSearchCV e medir a escolha inteira com validação aninhada.", "Compare two models fold by fold, put a bootstrap interval on the difference, search hyperparameters with RandomizedSearchCV and measure the whole choice with nested cross-validation."), [
    ideia(("A floresta ganhou mesmo?", "Did the forest really win?"), [
        ("Árvore e floresta nas **mesmas 10 dobras**: 0,81 contra 0,83 de média, e cada uma balança uns 0,04 de dobra para dobra. Olhando só média e desvio, parece empate. Mas veja dobra a dobra: a floresta ganha **em todas as dez**.", "Tree and forest on the **same 10 folds**: 0.81 against 0.83 on average, and each wobbles about 0.04 from fold to fold. Looking only at mean and spread, it looks like a tie. But look fold by fold: the forest wins **all ten**."),
        ("O balanço vem das dobras (umas são mais difíceis para os dois). Para comparar, o que importa é a **diferença dentro de cada dobra**. É a comparação **pareada**, a mesma regra do Mundo 12, agora com números.", "The wobble comes from the folds (some are harder for both). To compare, what matters is the **difference within each fold**. That is the **paired** comparison, the same rule as World 12, now with numbers.")], quem="tavares"),
    ex(("Um intervalo para a diferença", "An interval for the difference"), [
        ("O **bootstrap** sorteia as 10 diferenças **com reposição** milhares de vezes e tira a média de cada sorteio. Os percentis 2,5 e 97,5 dessas médias dão um intervalo de 95%. Se ele não encosta no zero, a vantagem é consistente.", "The **bootstrap** draws the 10 differences **with replacement** thousands of times and averages each draw. The 2.5 and 97.5 percentiles of those means give a 95% interval. If it stays clear of zero, the advantage is consistent."),
        ("Cuidado com o otimismo: as dobras dividem dados, então o intervalo fica um pouco estreito demais. Ele serve para comparar, não para prometer.", "Beware of optimism: folds share data, so the interval comes out a little too narrow. It is good for comparing, not for promising.")],
        '''diferencas = notas_b - notas_a
gerador = np.random.default_rng(0)
medias_ = [gerador.choice(diferencas, size=10).mean() for _ in range(5000)]
print(np.percentile(medias_, [2.5, 97.5]))   # perto de [0.014 0.023]: longe do zero || about [0.014 0.023]: far from zero''', quem="tavares",
        termo=(("Comparação pareada", "Paired comparison"), ("Comparar dois modelos pela diferença dentro de cada dobra (as mesmas dobras para os dois), em vez de comparar as médias. Tira do caminho a variação que vem das dobras.", "Comparing two models by the difference within each fold (the same folds for both), instead of comparing means. It removes the variation that comes from the folds."))),
    ideia(("Buscar sem decorar a busca", "Searching without memorising the search"), [
        ("Com dois hiperparâmetros de 15 e 39 valores, a grade tem 585 combinações. O `RandomizedSearchCV` sorteia `n_iter` delas: com 20, quase sempre acha algo perto do melhor, por uma fração do tempo.", "With two hyperparameters of 15 and 39 values, the grid has 585 combinations. `RandomizedSearchCV` draws `n_iter` of them: with 20, it almost always finds something near the best, in a fraction of the time."),
        ("O `best_score_` da busca é **otimista**: ele foi escolhido como o maior entre muitos. Para saber quanto vale **o processo inteiro** (buscar e treinar), ponha a busca **dentro** de outra validação cruzada: a **validação aninhada**.", "The search's `best_score_` is **optimistic**: it was picked as the largest among many. To know what **the whole process** (search and train) is worth, put the search **inside** another cross-validation: **nested cross-validation**.")], quem="tavares"),
], [
    escolha(("Árvore: 0,81 ± 0,04. Floresta: 0,83 ± 0,04. Nas mesmas 10 dobras, a floresta ganha em **todas**, por 0,01 a 0,03. O que o relatório diz?", "Tree: 0.81 ± 0.04. Forest: 0.83 ± 0.04. On the same 10 folds, the forest wins **every one**, by 0.01 to 0.03. What does the report say?"), [
        op("A floresta é consistentemente melhor: a diferença é pequena, mas aparece em toda dobra", "The forest is consistently better: the difference is small, but it shows up in every fold", "O balanço de 0,04 é das dobras; dentro de cada dobra, a floresta sempre fica na frente.", "The 0.04 wobble belongs to the folds; within each fold, the forest is always ahead.", True),
        op("Empate: a diferença das médias, 0,02, é menor que o desvio de cada modelo, 0,04, então não conta", "A tie: the difference in means, 0.02, is smaller than each model's spread, 0.04, so it does not count", "O desvio mede quanto as dobras variam, não a incerteza da diferença.", "The spread measures how much the folds vary, not the uncertainty of the difference."),
        op("Não dá para dizer nada sem testar os dois modelos no conjunto de teste", "Nothing can be said without testing both models on the test set", "Usar o teste para escolher gasta o teste. A comparação pareada responde aqui.", "Using the test set to choose spends it. The paired comparison answers here."),
        op("A árvore, porque o desvio dos dois é igual e a árvore é mais simples", "The tree, because both spreads are equal and the tree is simpler", "Simplicidade desempata empate. Aqui não há empate: há vitória em toda dobra.", "Simplicity breaks ties. There is no tie here: there is a win in every fold.")],
        [("O que o desvio de cada modelo está medindo?", "What is each model's spread measuring?"), ("Olhe a diferença dobra a dobra: muda de sinal alguma vez?", "Look at the difference fold by fold: does it ever change sign?"), ("Dois corredores que treinam nos mesmos dias: um é sempre 2 s mais rápido, embora os tempos dos dois variem 10 s com o vento.", "Two runners training on the same days: one is always 2 s faster, although both times vary by 10 s with the wind.")],
        ("Pequena e consistente é uma vantagem real. Agora, se vale o custo de uma floresta, é outra pergunta.", "Small and consistent is a real advantage. Whether it is worth a forest's cost is another question.")),
    escreva("comparar_pareado", ("Escreva `comparar_pareado(notas_a, notas_b)`: com as notas dos dois modelos nas mesmas dobras, devolva a tupla **`(média de b − a, em quantas dobras b ganhou)`** (empate não conta como vitória).", "Write `paired_compare(scores_a, scores_b)`: given both models' scores on the same folds, return the tuple **`(mean of b − a, in how many folds b won)`** (a tie does not count as a win)."),
        '''import numpy as np

def comparar_pareado(notas_a, notas_b):
    return 0.0, 0

''' + _NOTAS + '''
print("«desvio de cada um:|spread of each:»", notas_a.std().round(3), notas_b.std().round(3))
print(comparar_pareado(notas_a, notas_b))''', "import numpy as np\n\n" + _S1,
        [('_confere(comparar_pareado, [([0.8, 0.9], [0.85, 0.95])], _ref)', "Diferença de cada dobra: b menos a. Aqui as duas são 0,05, e b ganha nas duas.", "Each fold's difference: b minus a. Here both are 0.05, and b wins both."),
         ('_confere(comparar_pareado, [([0.7, 0.8, 0.9], [0.75, 0.78, 0.9]), ([0.5, 0.6], [0.4, 0.5])], _ref)', "Conte só as dobras em que b é **maior**; empate não é vitória, e a média pode ser negativa.", "Count only the folds where b is **greater**; a tie is not a win, and the mean can be negative."),
         ('_confere(comparar_pareado, [(_np.array([0.81, 0.83, 0.79]), _np.array([0.82, 0.83, 0.80]))], _ref, 1e-9)', "Também precisa funcionar com arrays do numpy.", "It must also work with numpy arrays.")],
        [("Que conta se faz dentro de cada dobra?", "What calculation is done within each fold?"), ("`diferencas = np.asarray(notas_b) - np.asarray(notas_a)`, depois `.mean()` e `(diferencas > 0).sum()`.", "`differences = np.asarray(scores_b) - np.asarray(scores_a)`, then `.mean()` and `(differences > 0).sum()`."), ("Sem numpy: `zip(notas_a, notas_b)` e um contador.", "Without numpy: `zip(scores_a, scores_b)` and a counter.")],
        ("Desvio de 0,04 em cada um, e 10 vitórias em 10. As duas coisas são verdade ao mesmo tempo.", "A spread of 0.04 for each, and 10 wins out of 10. Both things are true at once."),
        provas='''import numpy as _np
def _ref(a, b):
    d = _np.asarray(b, dtype=float) - _np.asarray(a, dtype=float)
    return (float(d.mean()), int((d > 0).sum()))''',
        erradas=[([("(diferencas > 0).sum()", "(diferencas >= 0).sum()")], 2), ([("np.asarray(notas_b) - np.asarray(notas_a)", "np.asarray(notas_a) - np.asarray(notas_b)")], 1)],
        outras=['''def comparar_pareado(notas_a, notas_b):
    d = [b - a for a, b in zip(notas_a, notas_b)]
    return sum(d) / len(d), sum(1 for x in d if x > 0)'''], pacotes=NP),
    escreva("intervalo_bootstrap", ("Escreva `intervalo_bootstrap(notas_a, notas_b, repeticoes, semente)`: sorteie as diferenças b − a **com reposição** (o mesmo tanto de dobras) `repeticoes` vezes, usando `np.random.default_rng(semente)`, e devolva a tupla **`(percentil 2,5, percentil 97,5)`** das médias. O sorteio pode ser do seu jeito: os testes aceitam a variação natural do acaso.", "Write `bootstrap_interval(scores_a, scores_b, reps, seed)`: draw the differences b − a **with replacement** (as many as there are folds) `reps` times, using `np.random.default_rng(seed)`, and return the tuple **`(2.5th percentile, 97.5th percentile)`** of the means. You may draw your own way: the tests accept the natural variation of chance."),
        '''import numpy as np

def intervalo_bootstrap(notas_a, notas_b, repeticoes, semente):
    pass

''' + _NOTAS + '''
print(intervalo_bootstrap(notas_a, notas_b, 5000, 0))''', "import numpy as np\n\n" + _S2,
        [('len(_r) == 2 and _r[0] <= _r[1]', "Devolva dois números, o menor primeiro: (percentil 2,5, percentil 97,5).", "Return two numbers, the smaller first: (2.5th percentile, 97.5th percentile)."),
         ('_r[0] <= 0.0195 <= _r[1] and abs(_r[0] - _q[0]) < 0.003 and abs(_r[1] - _q[1]) < 0.003', "O intervalo não bate. Sorteie **com reposição** as diferenças (não as notas de cada modelo separadas) e tire a média de cada sorteio.", "The interval does not match. Draw the differences **with replacement** (not each model's scores separately) and average each draw."),
         ('all(abs(a - b) < 0.006 for a, b in zip(intervalo_bootstrap(*_c2, 5000, 3), _ref(*_c2)))', "Com outras notas a conta errou. Use as notas que a função recebeu.", "With other scores the calculation went wrong. Use the scores the function received.")],
        [("O que se sorteia: notas ou diferenças?", "What gets drawn: scores or differences?"), ("`sorteio = gerador.integers(0, k, (repeticoes, k))`, `diferencas[sorteio].mean(axis=1)` e `np.percentile(..., [2.5, 97.5])`.", "`draw = rng.integers(0, k, (reps, k))`, `differences[draw].mean(axis=1)` and `np.percentile(..., [2.5, 97.5])`."), ("`gerador.choice(diferencas, size=k)` num laço também serve, só é mais lento.", "`rng.choice(differences, size=k)` in a loop works too, it is just slower.")],
        ("De 0,014 a 0,023: longe do zero. Com dobras que dividem dados, leia como “consistente”, e não como “garantido em produção”.", "From 0.014 to 0.023: far from zero. With folds sharing data, read it as “consistent”, not “guaranteed in production”."),
        provas='''import numpy as _np
def _ref(a, b, n=20000, s=123):
    d = _np.asarray(b) - _np.asarray(a)
    m = d[_np.random.default_rng(s).integers(0, len(d), (n, len(d)))].mean(axis=1)
    return tuple(_np.percentile(m, [2.5, 97.5]))
_a = _np.array([0.80, 0.86, 0.74, 0.83, 0.79, 0.88, 0.77, 0.84, 0.81, 0.78])
_b = _np.array([0.82, 0.87, 0.77, 0.85, 0.80, 0.90, 0.79, 0.85, 0.84, 0.79])
_r = intervalo_bootstrap(_a, _b, 5000, 7)
_q = _ref(_a, _b)
_c2 = (_np.array([0.7, 0.72, 0.69, 0.75, 0.71]), _np.array([0.69, 0.74, 0.70, 0.73, 0.75]))''',
        erradas=[("import numpy as np\ndef intervalo_bootstrap(notas_a, notas_b, repeticoes, semente):\n    g = np.random.default_rng(semente)\n    m = [g.choice(notas_b, 10).mean() - g.choice(notas_a, 10).mean() for _ in range(repeticoes)]\n    return tuple(np.percentile(m, [2.5, 97.5]))", 2), ([("np.percentile(medias_, [2.5, 97.5])", "np.percentile(medias_, [97.5, 2.5])")], 1)],
        outras=['''import numpy as np
def intervalo_bootstrap(notas_a, notas_b, repeticoes, semente):
    g = np.random.default_rng(semente)
    d = [b - a for a, b in zip(notas_a, notas_b)]
    medias = sorted(np.mean(g.choice(d, size=len(d))) for _ in range(repeticoes))
    return float(np.quantile(medias, 0.025)), float(np.quantile(medias, 0.975))'''], pacotes=NP),
    escreva("busca_aleatoria", ("Escreva `busca_aleatoria(X, y)`, que devolve um **`RandomizedSearchCV` já treinado** sobre uma `DecisionTreeClassifier`, testando **20 combinações** sorteadas de `max_depth` e `min_samples_leaf`, com validação cruzada de 5 dobras.", "Write `random_search(X, y)`, which returns an **already trained `RandomizedSearchCV`** over a `DecisionTreeClassifier`, trying **20 combinations** drawn from `max_depth` and `min_samples_leaf`, with 5-fold cross-validation."),
        '''from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import RandomizedSearchCV

def busca_aleatoria(X, y):
    pass

''' + _DADOS + '''
busca_ = busca_aleatoria(X, y)
if busca_ is not None:
    print(busca_.best_params_, round(busca_.best_score_, 3))''', _S3,
        [('type(_b).__name__ == "RandomizedSearchCV" and hasattr(_b, "best_params_")', "Devolva o `RandomizedSearchCV` depois do `fit`.", "Return the `RandomizedSearchCV` after `fit`."),
         ('len(_b.cv_results_["params"]) == 20 and _b.n_splits_ == 5', "Precisa testar exatamente 20 combinações (`n_iter=20`) com 5 dobras (`cv=5`).", "It must try exactly 20 combinations (`n_iter=20`) with 5 folds (`cv=5`)."),
         ('set(_b.best_params_) == {"max_depth", "min_samples_leaf"} and _b.best_score_ > 0.8', "Os dois hiperparâmetros precisam estar no espaço de busca, com faixas largas o bastante (profundidade de 1 a uns 15, folhas de 1 a umas 40).", "Both hyperparameters must be in the search space, with wide enough ranges (depth from 1 to about 15, leaves from 1 to about 40).")],
        [("Como dizer quantas combinações sortear?", "How do you say how many combinations to draw?"), ("`RandomizedSearchCV(DecisionTreeClassifier(random_state=0), espaco, n_iter=20, cv=5, random_state=0)` com `espaco = {'max_depth': list(range(1, 16)), ...}`.", "`RandomizedSearchCV(DecisionTreeClassifier(random_state=0), space, n_iter=20, cv=5, random_state=0)` with `space = {'max_depth': list(range(1, 16)), ...}`."), ("Listas viram sorteio sem repetição; distribuições do `scipy.stats` também servem.", "Lists become draws without repetition; `scipy.stats` distributions work too.")],
        ("20 de 585 combinações, e a nota fica a poucos centésimos da grade inteira. Mas esse `best_score_` ainda é otimista: falta a validação aninhada.", "20 out of 585 combinations, and the score lands a few hundredths from the full grid. But that `best_score_` is still optimistic: nested validation is next."),
        provas='''from sklearn.datasets import make_classification as _mc
_X, _y = _mc(n_samples=300, n_features=10, n_informative=4, random_state=5)
_b = busca_aleatoria(_X, _y)''',
        erradas=[([("n_iter=20", "n_iter=5")], 2), ([(', "min_samples_leaf": list(range(1, 40))', "")], 2)],
        outras=['''from scipy.stats import randint
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import RandomizedSearchCV, StratifiedKFold
def busca_aleatoria(X, y):
    r = RandomizedSearchCV(DecisionTreeClassifier(), {"max_depth": randint(1, 20), "min_samples_leaf": randint(1, 50)}, n_iter=20, cv=StratifiedKFold(5), random_state=1)
    r.fit(X, y)
    return r'''], pacotes=SK),
    escreva("cv_aninhada", ("Sem ajuda. Escreva `cv_aninhada(X, y)`: uma validação cruzada de **5 dobras por fora**, em que cada dobra roda um `GridSearchCV` de `DecisionTreeClassifier(random_state=0)` com `max_depth` em `[1, 2, 3, 4, 6, 8]` e **3 dobras por dentro**. Devolva a **média das 5 notas de fora**.", "No help this time. Write `nested_cv(X, y)`: a cross-validation with **5 outer folds**, where each fold runs a `GridSearchCV` of `DecisionTreeClassifier(random_state=0)` with `max_depth` in `[1, 2, 3, 4, 6, 8]` and **3 inner folds**. Return the **mean of the 5 outer scores**."),
        '''from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import GridSearchCV, cross_val_score

def cv_aninhada(X, y):
    pass

''' + _DADOS + '''
interna = GridSearchCV(DecisionTreeClassifier(random_state=0), {"max_depth": [1, 2, 3, 4, 6, 8]}, cv=5).fit(X, y)
print("«nota da própria busca:|the search's own score:»", round(interna.best_score_, 3))
resultado = cv_aninhada(X, y)
if resultado is not None:
    print("«validação aninhada:   |nested validation:    »", round(resultado, 3))''', _S4,
        [('_np.ndim(cv_aninhada(_X, _y)) == 0', "Devolva um número: a média das notas de fora.", "Return a number: the mean of the outer scores."),
         ('_confere(cv_aninhada, [(_X, _y)], _ref)', "Ponha o `GridSearchCV` (com `cv=3`) como modelo dentro de um `cross_val_score` com `cv=5`. Não treine a busca antes nos dados todos.", "Put the `GridSearchCV` (with `cv=3`) as the model inside a `cross_val_score` with `cv=5`. Do not train the search on all the data first."),
         ('_confere(cv_aninhada, [(_X2, _y2)], _ref)', "Em outros dados a conta errou. Use o `X` e o `y` recebidos.", "On other data the calculation went wrong. Use the `X` and `y` you received.")],
        [("Quem fica dentro de quem?", "Who sits inside whom?"), ("`interna = GridSearchCV(..., cv=3)` e `cross_val_score(interna, X, y, cv=5).mean()`.", "`inner = GridSearchCV(..., cv=3)` and `cross_val_score(inner, X, y, cv=5).mean()`."), ("Cada dobra de fora escolhe a profundidade sozinha, sem ver a própria nota.", "Each outer fold picks the depth on its own, without seeing its own score.")],
        ("A nota aninhada costuma ficar um pouco abaixo do `best_score_`: é o preço honesto de ter escolhido. É esse número que vai para o relatório.", "The nested score usually lands a little below `best_score_`: the honest price of having chosen. That is the number that goes into the report."),
        provas='''import numpy as _np
from sklearn.datasets import make_classification as _mc
from sklearn.tree import DecisionTreeClassifier as _DT
from sklearn.model_selection import GridSearchCV as _GS, cross_val_score as _cv
def _ref(X, y):
    return float(_cv(_GS(_DT(random_state=0), {"max_depth": [1, 2, 3, 4, 6, 8]}, cv=3), X, y, cv=5).mean())
_X, _y = _mc(n_samples=300, n_features=10, n_informative=4, random_state=8)
_X2, _y2 = _mc(n_samples=200, n_features=6, n_informative=3, random_state=9)''',
        erradas=[("from sklearn.tree import DecisionTreeClassifier\nfrom sklearn.model_selection import GridSearchCV\ndef cv_aninhada(X, y):\n    return GridSearchCV(DecisionTreeClassifier(random_state=0), {\"max_depth\": [1, 2, 3, 4, 6, 8]}, cv=3).fit(X, y).best_score_", 2), ([("cv=3)", "cv=5)")], 2)],
        outras=['''import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import GridSearchCV, StratifiedKFold
def cv_aninhada(X, y):
    notas = []
    for tr, te in StratifiedKFold(5).split(X, y):
        g = GridSearchCV(DecisionTreeClassifier(random_state=0), {"max_depth": [1, 2, 3, 4, 6, 8]}, cv=3).fit(X[tr], y[tr])
        notas.append(g.score(X[te], y[te]))
    return float(np.mean(notas))'''], pacotes=SK),
], ("Compare modelos **dobra a dobra** (comparação pareada); o desvio de cada um mede as dobras, não a diferença. O **bootstrap** das diferenças dá um intervalo. `RandomizedSearchCV` sorteia combinações; a **validação aninhada** mede o processo de escolher, sem o otimismo do `best_score_`.", "Compare models **fold by fold** (paired comparison); each model's spread measures the folds, not the difference. The **bootstrap** of the differences gives an interval. `RandomizedSearchCV` draws combinations; **nested cross-validation** measures the process of choosing, without `best_score_`'s optimism."))
