"""a08 · O pipeline que vaza: seleção antes da validação, grupos repetidos e a coluna que sabe a resposta."""
from .pecas import SK, P, escolha, escreva, ex, glossario, ideia, missao, numero, op

glossario({"cv_honesta": "honest_cv", "cv_por_grupo": "grouped_cv", "achar_vazamento": "find_leaks", "alvo": "target", "suspeitas": "suspects",
           "selecao": "selection", "ruido_puro": "pure_noise", "tratamento": "treatment", "dias_tratamento": "treatment_days", "concha_id": "shell_id",
           "logistica_": "logistic_", "nota_vazada": "leaky_score", "funil": "pipe"})

_RUIDO = '''import numpy as np
gerador = np.random.default_rng(0)
X = gerador.normal(size=(60, 2000))     # 2.000 colunas de ruído puro || 2,000 columns of pure noise
y = np.array([0, 1] * 30)'''

_S1 = '''from sklearn.pipeline import make_pipeline
from sklearn.feature_selection import SelectKBest
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

def cv_honesta(X, y):
    funil = make_pipeline(SelectKBest(k=20), LogisticRegression(max_iter=1000))
    return cross_val_score(funil, X, y, cv=5).mean()

''' + _RUIDO + '''
print("«acurácia honesta no ruído:|honest accuracy on noise:»", round(cv_honesta(X, y), 2))'''

_S2 = '''from sklearn.model_selection import GroupKFold, cross_val_score

def cv_por_grupo(modelo, X, y, grupos):
    return cross_val_score(modelo, X, y, groups=grupos, cv=GroupKFold(n_splits=5)).mean()

from sklearn.tree import DecisionTreeClassifier
gerador = np.random.default_rng(1)
concha_id = gerador.permutation(np.repeat(np.arange(40), 5))                 # 40 conchas, 5 fotos de cada || 40 shells, 5 photos each
doente = (gerador.random(40) < 0.5).astype(int)[concha_id]
X = gerador.normal(size=(40, 6))[concha_id] + gerador.normal(0, 0.05, (200, 6))
modelo = DecisionTreeClassifier(random_state=0)
print("«misturando fotos:|mixing photos:»", round(cross_val_score(modelo, X, doente, cv=5).mean(), 2))
print("«por concha:|by shell:»", round(cv_por_grupo(modelo, X, doente, concha_id), 2))'''

_S3 = '''from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_val_score

def achar_vazamento(df, alvo):
    suspeitas = []
    for coluna in df.columns:
        arvore = DecisionTreeClassifier(max_depth=3, random_state=0)
        nota = cross_val_score(arvore, df[[coluna]], alvo, cv=5, scoring="roc_auc").mean()
        if nota >= 0.95:
            suspeitas.append(coluna)
    return suspeitas

import pandas as pd
gerador = np.random.default_rng(2)
n = 300
doente = (gerador.random(n) < 0.3).astype(int)
dados = pd.DataFrame({"tamanho": gerador.normal(40, 5, n) - 2 * doente, "manchas": gerador.poisson(2 + 2 * doente),
                      "dias_tratamento": doente * gerador.integers(3, 15, n), "temperatura": gerador.normal(28, 1, n)})
print(achar_vazamento(dados, doente))'''

MISSAO = missao(("O pipeline que vaza: seleção, grupos e a coluna que sabe a resposta", "The leaking pipeline: selection, groups and the column that knows the answer"), 40, "12",
    ("Achar três vazamentos que fazem um modelo parecer ótimo e falhar no campo: escolher colunas antes da validação, fotos da mesma concha em dobras diferentes e uma coluna que só existe depois da resposta.", "Find three leaks that make a model look great and fail in the field: picking columns before validation, photos of the same shell in different folds and a column that only exists after the answer."), [
    ideia(("99% no relatório, 50% no campo", "99% in the report, 50% in the field"), [
        ("Um estagiário trouxe um modelo de concha doente com **99% de acurácia** na validação cruzada. No campo ele acerta metade. Ninguém mexeu no teste de propósito: a resposta **vazou** para dentro do treino por um caminho escondido.", "An intern brought a sick-shell model with **99% accuracy** in cross-validation. In the field it gets half right. Nobody touched the test set on purpose: the answer **leaked** into training through a hidden path."),
        ("No Mundo 12 você viu a regra: tudo o que aprende com os dados (escala, imputação, **escolha de colunas**) fica **dentro** do pipeline, para ser refeito em cada dobra. Aqui são três vazamentos que passam nessa regra sem ninguém ver.", "In World 12 you saw the rule: everything that learns from the data (scaling, imputation, **column selection**) stays **inside** the pipeline, to be redone in each fold. Here are three leaks that slip past that rule unnoticed.")], quem="tavares"),
    ex(("Ruído puro com 90% de acerto", "Pure noise scoring 90%"), [
        ("Com 2.000 colunas de **ruído** e 60 conchas, escolha as 20 colunas mais ligadas à resposta **olhando todas as conchas**, e só depois faça a validação cruzada. A acurácia chega a 90%. Em ruído, o honesto é 50%.", "With 2,000 columns of **noise** and 60 shells, pick the 20 columns most tied to the answer **looking at every shell**, and only then cross-validate. Accuracy reaches 90%. On noise, the honest figure is 50%."),
        ("A escolha viu as conchas das dobras de teste. Dentro do pipeline, cada dobra escolhe as suas colunas só com o próprio treino.", "The selection saw the shells in the test folds. Inside the pipeline, each fold picks its own columns from its own training data only.")],
        '''from sklearn.feature_selection import SelectKBest
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

x_escolhido = SelectKBest(k=20).fit_transform(X, y)   # viu todas as conchas || saw every shell
nota_vazada = cross_val_score(LogisticRegression(max_iter=1000), x_escolhido, y, cv=5).mean()
print(round(nota_vazada, 2))   # 0.9 em ruído puro || 0.9 on pure noise''', quem="tavares",
        termo=(("Vazamento (leakage)", "Leakage"), ("Quando informação que não estaria disponível na hora de prever entra no treino ou na escolha do modelo. Deixa a validação otimista e o modelo inútil no campo.", "When information that would not be available at prediction time gets into training or into choosing the model. It makes validation optimistic and the model useless in the field."))),
    ideia(("Mais dois caminhos", "Two more paths"), [
        ("**Grupos**: cada concha tem 5 fotos. Se as fotos da mesma concha caem no treino e no teste, o modelo só precisa **reconhecer a concha**, não a doença. O `GroupKFold` põe todas as fotos de uma concha na mesma dobra.", "**Groups**: each shell has 5 photos. If photos of the same shell fall into both training and test, the model only needs to **recognise the shell**, not the disease. `GroupKFold` puts every photo of a shell in the same fold."),
        ("**O futuro na tabela**: `dias_tratamento` só é preenchida **depois** do diagnóstico. Ela prevê a doença quase perfeitamente porque é consequência dela. Uma coluna sozinha que acerta quase tudo é a primeira suspeita.", "**The future in the table**: `treatment_days` is only filled in **after** diagnosis. It predicts the disease almost perfectly because it is a consequence of it. A single column that gets almost everything right is the first suspect.")], quem="tavares"),
], [
    escolha(("Qual destas linhas, rodada **antes** do `cross_val_score`, vaza informação das dobras de teste?", "Which of these lines, run **before** `cross_val_score`, leaks information from the test folds?"), [
        op("x = SelectKBest(k=20).fit_transform(X, y)", "x = SelectKBest(k=20).fit_transform(X, y)", "Ela usa o `y` de todas as conchas para escolher as colunas, inclusive o das que vão ser teste.", "It uses `y` from every shell to choose columns, including the ones that will be test.", True),
        op("x = X[:, :20]  # as 20 primeiras colunas", "x = X[:, :20]  # the first 20 columns", "Escolher colunas por posição não olha a resposta: não vaza.", "Picking columns by position does not look at the answer: no leak."),
        op("x = np.log1p(np.abs(X))  # conta valor a valor", "x = np.log1p(np.abs(X))  # element-wise calculation", "Uma conta feita em cada valor, sem aprender nada dos dados, não vaza.", "A calculation done on each value, without learning anything from the data, does not leak."),
        op("modelo = LogisticRegression(max_iter=1000, C=0.1)", "model = LogisticRegression(max_iter=1000, C=0.1)", "Criar o modelo não toca nos dados.", "Creating the model does not touch the data.")],
        [("Quais linhas aprendem alguma coisa dos dados?", "Which lines learn something from the data?"), ("Procure a que usa o `y`.", "Look for the one that uses `y`."), ("Escolher as perguntas da prova depois de ver as respostas dos alunos não mede nada.", "Choosing exam questions after seeing the students' answers measures nothing.")],
        ("Tudo o que usa `fit` nos dados (e principalmente no `y`) vai para dentro do pipeline.", "Anything that calls `fit` on the data (especially on `y`) goes inside the pipeline.")),
    numero(("Os dados são **ruído puro**, com metade das conchas doentes e metade saudáveis. Que acurácia (de 0 a 1) uma validação **honesta** deve mostrar, mais ou menos?", "The data is **pure noise**, with half the shells sick and half healthy. Roughly what accuracy (from 0 to 1) should an **honest** validation show?"), 0.5,
           [("O que dá para aprender de ruído?", "What can be learned from noise?"), ("Sem sinal, o modelo acerta como quem chuta, e as classes estão meio a meio.", "With no signal, the model scores like someone guessing, and the classes are half and half."), ("Uma moeda honesta acerta cara ou coroa metade das vezes.", "A fair coin gets heads or tails right half the time.")],
           ("0,5, com alguma folga para mais ou para menos. Qualquer coisa muito acima disso em ruído é sinal de vazamento.", "0.5, give or take. Anything far above that on noise is a sign of leakage."), tol=0.08,
           erros=[(0.9, "Esse é o número do pipeline que vaza.", "That is the leaking pipeline's number."), (1, "Em ruído, ninguém acerta tudo de forma honesta.", "On noise, nobody gets everything right honestly.")]),
    escreva("cv_honesta", ("Escreva `cv_honesta(X, y)`, que devolve a **acurácia média de uma validação cruzada de 5 dobras** de um pipeline que escolhe as 20 melhores colunas (`SelectKBest(k=20)`) e depois treina uma `LogisticRegression(max_iter=1000)`, com a escolha refeita **dentro de cada dobra**.", "Write `honest_cv(X, y)`, which returns the **mean accuracy of a 5-fold cross-validation** of a pipeline that picks the 20 best columns (`SelectKBest(k=20)`) and then trains a `LogisticRegression(max_iter=1000)`, with the selection redone **inside each fold**."),
        '''from sklearn.pipeline import make_pipeline
from sklearn.feature_selection import SelectKBest
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

def cv_honesta(X, y):
    pass

''' + _RUIDO + '''
resultado = cv_honesta(X, y)
if resultado is not None:
    print("«acurácia honesta no ruído:|honest accuracy on noise:»", round(resultado, 2))''', _S1,
        [('isinstance(cv_honesta(_X1, _y1), float)', "Devolva um número: a média das notas das 5 dobras.", "Return a number: the mean of the 5 folds' scores."),
         ('cv_honesta(_X1, _y1) < 0.7', "No ruído puro ainda deu acima de 70%: a escolha de colunas está vendo as dobras de teste. Ponha o `SelectKBest` dentro do `make_pipeline`.", "On pure noise it still came out above 70%: column selection is seeing the test folds. Put `SelectKBest` inside `make_pipeline`."),
         ('_confere(cv_honesta, [(_X1, _y1), (_X2, _y2)], _ref)', "Está honesto, mas não bate com o pedido: 5 dobras, `k=20` e `LogisticRegression(max_iter=1000)`, nessa ordem no pipeline.", "It is honest, but does not match the task: 5 folds, `k=20` and `LogisticRegression(max_iter=1000)`, in that order in the pipeline.")],
        [("Onde o `SelectKBest` precisa morar para ser refeito em cada dobra?", "Where must `SelectKBest` live to be redone in each fold?"), ("`funil = make_pipeline(SelectKBest(k=20), LogisticRegression(max_iter=1000))` e `cross_val_score(funil, X, y, cv=5).mean()`.", "`pipe = make_pipeline(SelectKBest(k=20), LogisticRegression(max_iter=1000))` and `cross_val_score(pipe, X, y, cv=5).mean()`."), ("É a mesma regra da escala do Mundo 12, agora para a escolha de colunas.", "It is the same rule as World 12's scaling, now for column selection.")],
        ("De 0,9 para perto de 0,5: o número honesto. Em dados de verdade, a diferença entre os dois é quanto do seu resultado era ilusão.", "From 0.9 to about 0.5: the honest number. On real data, the gap between the two is how much of your result was an illusion."),
        provas='''import numpy as _np
from sklearn.pipeline import make_pipeline as _mp
from sklearn.feature_selection import SelectKBest as _K
from sklearn.linear_model import LogisticRegression as _LR
from sklearn.model_selection import cross_val_score as _cv
def _ref(X, y):
    return float(_cv(_mp(_K(k=20), _LR(max_iter=1000)), X, y, cv=5).mean())
_g = _np.random.default_rng(7)
_X1, _y1 = _g.normal(size=(60, 1500)), _np.array([0, 1] * 30)
_X2 = _g.normal(size=(80, 40))
_y2 = (_X2[:, 0] + _X2[:, 1] + _g.normal(0, 1, 80) > 0).astype(int)''',
        erradas=[("from sklearn.feature_selection import SelectKBest\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.model_selection import cross_val_score\ndef cv_honesta(X, y):\n    x = SelectKBest(k=20).fit_transform(X, y)\n    return cross_val_score(LogisticRegression(max_iter=1000), x, y, cv=5).mean()", 2), ([("SelectKBest(k=20)", "SelectKBest(k=5)")], 3)],
        outras=['''from sklearn.pipeline import Pipeline
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_validate, StratifiedKFold
def cv_honesta(X, y):
    p = Pipeline([("sel", SelectKBest(f_classif, k=20)), ("lr", LogisticRegression(max_iter=1000))])
    return float(cross_validate(p, X, y, cv=StratifiedKFold(5))["test_score"].mean())'''], pacotes=SK),
    escreva("cv_por_grupo", ("Cada concha aparece em várias fotos. Escreva `cv_por_grupo(modelo, X, y, grupos)`, que devolve a **nota média de uma validação cruzada de 5 dobras em que as fotos de uma mesma concha nunca se separam** (`grupos` diz de que concha é cada foto).", "Each shell appears in several photos. Write `grouped_cv(model, X, y, groups)`, which returns the **mean score of a 5-fold cross-validation in which photos of the same shell never get separated** (`groups` says which shell each photo belongs to)."),
        '''import numpy as np
from sklearn.model_selection import GroupKFold, cross_val_score

def cv_por_grupo(modelo, X, y, grupos):
    pass

from sklearn.tree import DecisionTreeClassifier
gerador = np.random.default_rng(1)
concha_id = gerador.permutation(np.repeat(np.arange(40), 5))                 # 40 conchas, 5 fotos de cada || 40 shells, 5 photos each
doente = (gerador.random(40) < 0.5).astype(int)[concha_id]
X = gerador.normal(size=(40, 6))[concha_id] + gerador.normal(0, 0.05, (200, 6))
modelo = DecisionTreeClassifier(random_state=0)
print("«misturando fotos:|mixing photos:»", round(cross_val_score(modelo, X, doente, cv=5).mean(), 2))
resultado = cv_por_grupo(modelo, X, doente, concha_id)
if resultado is not None:
    print("«por concha:|by shell:»", round(resultado, 2))''', "import numpy as np\n" + _S2,
        [('_np.ndim(cv_por_grupo(_m, _X, _y, _gr)) == 0', "Devolva um número: a média das 5 dobras.", "Return a number: the mean of the 5 folds."),
         ('cv_por_grupo(_m, _X, _y, _gr) < 0.75', "Ainda deu alto demais em dados sem sinal: as fotos da mesma concha estão caindo no treino e no teste. Use `GroupKFold` e passe `groups=grupos`.", "Still too high on data with no signal: photos of the same shell are landing in both training and test. Use `GroupKFold` and pass `groups=groups`."),
         ('_confere(lambda *a: cv_por_grupo(*a), [(_m, _X, _y, _gr), (_m2, _X2, _y2, _gr2)], _ref)', "Separou por concha, mas a conta não bate: 5 dobras, o `modelo` que você recebeu e a média das notas.", "It split by shell, but the calculation does not match: 5 folds, the `model` you were given and the mean of the scores.")],
        [("Que divisor de dobras conhece grupos?", "Which fold splitter knows about groups?"), ("`cross_val_score(modelo, X, y, groups=grupos, cv=GroupKFold(n_splits=5)).mean()`.", "`cross_val_score(model, X, y, groups=groups, cv=GroupKFold(n_splits=5)).mean()`."), ("Provas de gêmeos: se um irmão está na turma da manhã e o outro na da tarde, a cola fica fácil.", "Twins' exams: if one twin sits the morning paper and the other the afternoon one, copying gets easy.")],
        ("Misturando fotos, a árvore acerta perto de 100% em dados sem sinal nenhum; por concha, cai para perto de 50%. A pergunta certa é: o modelo vai ver conchas novas?", "Mixing photos, the tree scores near 100% on data with no signal at all; by shell, it drops to about 50%. The right question is: will the model see new shells?"),
        provas='''import numpy as _np
from sklearn.model_selection import GroupKFold as _GK, cross_val_score as _cv
from sklearn.tree import DecisionTreeClassifier as _DT
from sklearn.linear_model import LogisticRegression as _LR
def _ref(m, X, y, g):
    return float(_cv(m, X, y, groups=g, cv=_GK(n_splits=5)).mean())
_g = _np.random.default_rng(3)
_gr = _g.permutation(_np.repeat(_np.arange(30), 4))
_y = (_g.random(30) < 0.5).astype(int)[_gr]
_X = _g.normal(size=(30, 5))[_gr] + _g.normal(0, 0.05, (120, 5))
_m = _DT(random_state=0)
_gr2 = _g.permutation(_np.repeat(_np.arange(25), 3))
_X2 = _g.normal(size=(25, 3))[_gr2]
_y2 = (_X2[:, 0] > 0).astype(int)
_m2 = _LR()''',
        erradas=[([("groups=grupos, cv=GroupKFold(n_splits=5)", "cv=5")], 2), ([("GroupKFold(n_splits=5)", "GroupKFold(n_splits=3)")], 3)],
        outras=['''import numpy as np
from sklearn.model_selection import GroupKFold
from sklearn import clone
def cv_por_grupo(modelo, X, y, grupos):
    notas = []
    for tr, te in GroupKFold(5).split(X, y, grupos):
        m = clone(modelo).fit(X[tr], y[tr])
        notas.append(m.score(X[te], y[te]))
    return float(np.mean(notas))'''], pacotes=SK),
    escreva("achar_vazamento", ("Sem ajuda. Escreva `achar_vazamento(df, alvo)`: para cada coluna, sozinha, meça a **AUC média de 5 dobras** de uma `DecisionTreeClassifier(max_depth=3, random_state=0)` e devolva a **lista das colunas com AUC de 0,95 ou mais**, na ordem da tabela. São elas que você vai investigar primeiro.", "No help this time. Write `find_leaks(df, target)`: for each column, on its own, measure the **mean 5-fold AUC** of a `DecisionTreeClassifier(max_depth=3, random_state=0)` and return the **list of columns with an AUC of 0.95 or more**, in table order. Those are the ones you will investigate first."),
        '''import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_val_score

def achar_vazamento(df, alvo):
    pass

import pandas as pd
gerador = np.random.default_rng(2)
n = 300
doente = (gerador.random(n) < 0.3).astype(int)
dados = pd.DataFrame({"tamanho": gerador.normal(40, 5, n) - 2 * doente, "manchas": gerador.poisson(2 + 2 * doente),
                      "dias_tratamento": doente * gerador.integers(3, 15, n), "temperatura": gerador.normal(28, 1, n)})
print(achar_vazamento(dados, doente))''', "import numpy as np\n" + _S3,
        [('isinstance(achar_vazamento(_d1, _y1), list)', "Devolva uma lista com os nomes das colunas suspeitas (pode ser vazia).", "Return a list with the names of the suspect columns (it can be empty)."),
         ('_confere(achar_vazamento, [(_d1, _y1)], _ref)', "Uma coluna por vez (`df[[coluna]]`, com dois colchetes), `scoring='roc_auc'` e o corte em 0,95.", "One column at a time (`df[[column]]`, with double brackets), `scoring='roc_auc'` and the cut at 0.95."),
         ('_confere(achar_vazamento, [(_d2, _y2), (_d3, _y3)], _ref)', "Em outras tabelas a lista errou. Mantenha a ordem das colunas e não deixe nome de coluna fixo no código.", "On other tables the list was wrong. Keep the column order and do not hard-code column names.")],
        [("Uma coluna sozinha: quanto ela acerta?", "One column on its own: how much does it get right?"), ("Laço em `df.columns`, `cross_val_score(arvore, df[[coluna]], alvo, cv=5, scoring='roc_auc').mean()` e `append` quando passar de 0,95.", "Loop over `df.columns`, `cross_val_score(tree, df[[column]], target, cv=5, scoring='roc_auc').mean()` and `append` when it reaches 0.95."), ("Uma coluna que sozinha acerta 99% não é sorte: ou é vazamento, ou é o problema mais fácil do mundo. Nos dois casos, vale a pergunta: quando ela é preenchida?", "A column that alone gets 99% right is not luck: it is either a leak or the easiest problem in the world. Either way, ask: when does it get filled in?")],
        ("`dias_tratamento` aparece sozinha. A ferramenta só levanta a suspeita; quem decide é a pergunta “essa coluna existe na hora de prever?”.", "`treatment_days` shows up alone. The tool only raises the suspicion; what decides is the question “does this column exist at prediction time?”."),
        provas='''import numpy as _np, pandas as _pd
from sklearn.tree import DecisionTreeClassifier as _DT
from sklearn.model_selection import cross_val_score as _cv
def _ref(df, y):
    return [c for c in df.columns if _cv(_DT(max_depth=3, random_state=0), df[[c]], y, cv=5, scoring="roc_auc").mean() >= 0.95]
def _tab(s, n, vaza):
    g = _np.random.default_rng(s)
    y = (g.random(n) < 0.35).astype(int)
    d = {"a": g.normal(0, 1, n) + y, "b": g.normal(5, 2, n)}
    if vaza:
        d["laudo"] = y * 3 + g.normal(0, 0.1, n)
        d["c"] = g.poisson(3, n) + 4 * y
    return _pd.DataFrame(d), y
_d1, _y1 = _tab(1, 200, True)
_d2, _y2 = _tab(2, 150, False)
_d3, _y3 = _tab(3, 250, True)
_d3 = _d3[["laudo", "b", "c", "a"]]''',
        erradas=[([("df[[coluna]]", "df")], 2), ([("nota >= 0.95", "nota >= 0.6")], 2), ([("suspeitas.append(coluna)", "suspeitas.append(nota)")], 2)],
        outras=['''from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_validate
def achar_vazamento(df, alvo):
    notas = {c: cross_validate(DecisionTreeClassifier(max_depth=3, random_state=0), df[[c]].values, alvo, cv=5, scoring="roc_auc")["test_score"].mean() for c in df}
    return [c for c, v in notas.items() if v >= 0.95]'''], pacotes=SK),
], ("Três vazamentos: **escolher colunas** (ou escalar, ou imputar) antes da validação; fotos ou medições do **mesmo indivíduo** em dobras diferentes (use `GroupKFold`); e a **coluna do futuro**, preenchida depois da resposta. Em ruído puro, o honesto é o acaso.", "Three leaks: **picking columns** (or scaling, or imputing) before validation; photos or measurements of the **same individual** in different folds (use `GroupKFold`); and the **column from the future**, filled in after the answer. On pure noise, the honest score is chance."))
