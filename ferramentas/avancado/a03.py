"""a03 · LightGBM: categorias nativas, num_leaves e crescimento por folha."""
from .pecas import LGB, P, escolha, escreva, ex, glossario, ideia, missao, numero, op

glossario({"preparar": "prepare", "treinar_lgbm": "train_lgbm", "escolher_folhas": "choose_leaves", "opcoes": "options", "efeito": "effect", "copia": "copy_",
           "texto": "text"})

_DADOS = '''import numpy as np
import pandas as pd
gerador = np.random.default_rng(1)
efeito = np.random.default_rng(99).normal(0, 6, 40)
n = 1400
ponto = gerador.integers(0, 40, n)
temperatura = gerador.uniform(22, 34, n)
salinidade = gerador.uniform(5, 35, n)
tocas = 30 + efeito[ponto] + 1.5 * (temperatura - 28) - 0.4 * np.abs(salinidade - 20) + gerador.normal(0, 3, n)
dados = pd.DataFrame({"ponto": [f"P{p:02d}" for p in ponto], "temperatura": temperatura, "salinidade": salinidade})'''

_S1 = '''def preparar(df):
    df = df.copy()
    for c in df.columns:
        if df[c].dtype == object:
            df[c] = df[c].astype("category")
    return df

''' + _DADOS + '''
pronto = preparar(dados)
print(pronto.dtypes)'''

_S2 = '''from lightgbm import LGBMRegressor

def treinar_lgbm(df, y):
    df = df.copy()
    df["ponto"] = df["ponto"].astype("category")
    return LGBMRegressor(n_estimators=300, learning_rate=0.05, verbose=-1).fit(df, y)

''' + _DADOS + '''
modelo = treinar_lgbm(dados[:1000], tocas[:1000])
teste = dados[1000:].copy()
teste["ponto"] = pd.Categorical(teste["ponto"], categories=modelo.booster_.pandas_categorical[0])
print("«MAE no teste:|test MAE:»", round(np.abs(modelo.predict(teste) - tocas[1000:]).mean(), 2))'''

_S3 = '''from lightgbm import LGBMRegressor
from sklearn.model_selection import cross_val_score

def escolher_folhas(X, y, opcoes):
    erros = {}
    for k in opcoes:
        modelo = LGBMRegressor(num_leaves=k, n_estimators=100, learning_rate=0.1, verbose=-1)
        erros[k] = -cross_val_score(modelo, X, y, cv=5, scoring="neg_mean_absolute_error").mean()
    return min(erros, key=erros.get)

''' + _DADOS + '''
dados["ponto"] = dados["ponto"].astype("category")
print("«com 500 linhas:|with 500 rows:»", escolher_folhas(dados[:500], tocas[:500], [4, 15, 63]))'''

_PROVA = '''import numpy as _np, pandas as _pd
def _dados(s, n):
    g = _np.random.default_rng(s)
    ef = _np.random.default_rng(99).normal(0, 6, 40)
    p, t, sa = g.integers(0, 40, n), g.uniform(22, 34, n), g.uniform(5, 35, n)
    y = 30 + ef[p] + 1.5 * (t - 28) - 0.4 * _np.abs(sa - 20) + g.normal(0, 3, n)
    return _pd.DataFrame({"ponto": [f"P{v:02d}" for v in p], "temperatura": t, "salinidade": sa}), y
'''

MISSAO = missao(("LightGBM: categorias nativas e num_leaves", "LightGBM: native categories and num_leaves"), 40, "13",
    ("Contar tocas de caranguejo em 40 pontos de coleta com o LightGBM: deixar a categoria como categoria, entender o num_leaves e escolhê-lo por validação cruzada.", "Count crab burrows at 40 sampling points with LightGBM: keep the category as a category, understand num_leaves and choose it by cross-validation."), [
    ideia(("Quarenta pontos, quarenta histórias", "Forty points, forty stories"), [
        ("A Nina conta tocas de caranguejo-uçá em **40 pontos** do mangue. Cada ponto tem seu jeito (sombra, lama, maré), e esse jeito pesa mais que a temperatura. O ponto é uma **categoria**: `P07` não é maior nem menor que `P12`.", "Nina counts mangrove crab burrows at **40 points** in the mangrove. Each point has its own character (shade, mud, tide), and that character weighs more than temperature. The point is a **category**: `P07` is neither bigger nor smaller than `P12`."),
        ("No Mundo 03 você transformou categorias em colunas de 0 e 1 (one-hot). Com 40 categorias são 40 colunas quase vazias. O **LightGBM** aceita a categoria direto: em cada corte, ele separa os pontos em dois **grupos de pontos** que mais diferem.", "In World 03 you turned categories into 0-and-1 columns (one-hot). With 40 categories that is 40 almost empty columns. **LightGBM** takes the category directly: at each split, it separates the points into the two **groups of points** that differ most.")], quem="nina"),
    ex(("Categoria do jeito do pandas", "Categories the pandas way"), [
        ("Basta o tipo `category` do pandas: o LightGBM reconhece sozinho. Ele guarda a lista de categorias do treino; nos dados novos, use as mesmas categorias, na mesma ordem.", "The pandas `category` type is enough: LightGBM recognises it on its own. It keeps the list of training categories; for new data, use the same categories, in the same order."),
        ("Nos dados da Nina, o erro médio fica em 2,7 tocas com a categoria nativa, perto de 3 com one-hot ou com o número do ponto, e 5 sem o ponto.", "In Nina's data, the average error is 2.7 burrows with the native category, about 3 with one-hot or with the point number, and 5 without the point.")],
        '''from lightgbm import LGBMRegressor

dados["ponto"] = dados["ponto"].astype("category")
modelo = LGBMRegressor(n_estimators=300, learning_rate=0.05, verbose=-1)
modelo.fit(dados[:1000], tocas[:1000])

novos = dados[1000:].copy()
novos["ponto"] = pd.Categorical(novos["ponto"], categories=modelo.booster_.pandas_categorical[0])
print(modelo.predict(novos)[:3])''', quem="tavares"),
    ideia(("Folha por folha", "Leaf by leaf"), [
        ("O XGBoost cresce cada árvore **por nível**: corta todas as folhas de um andar antes de descer. O LightGBM cresce **por folha**: abre sempre a folha que mais reduz o erro, mesmo que a árvore fique torta. Por isso o botão principal dele é **`num_leaves`** (padrão 31), e não a profundidade.", "XGBoost grows each tree **level by level**: it splits every leaf on one floor before going down. LightGBM grows **leaf by leaf**: it always opens the leaf that most reduces the error, even if the tree ends up lopsided. That is why its main knob is **`num_leaves`** (default 31), not depth."),
        ("Árvore por folha aprende rápido e também decora rápido. Com poucos dados, menos folhas e um **`min_child_samples`** maior (mínimo de exemplos por folha) seguram o modelo.", "A leaf-wise tree learns fast and also memorises fast. With little data, fewer leaves and a larger **`min_child_samples`** (minimum examples per leaf) hold the model back.")], quem="tavares",
        termo=(("num_leaves", "num_leaves"), ("Número máximo de folhas de cada árvore do LightGBM. Uma árvore de profundidade d tem no máximo 2^d folhas; num_leaves limita o tamanho sem forçar a árvore a ser equilibrada.", "Maximum number of leaves in each LightGBM tree. A tree of depth d has at most 2^d leaves; num_leaves limits the size without forcing the tree to be balanced."))),
], [
    numero(("Uma árvore equilibrada de **profundidade 5** tem no máximo quantas folhas?", "A balanced tree of **depth 5** has at most how many leaves?"), 32,
           [("Cada pergunta divide uma folha em duas.", "Each question splits one leaf into two."), ("Com profundidade d, são no máximo 2 elevado a d folhas.", "With depth d, there are at most 2 to the power d leaves."), ("Profundidade 3: 2 × 2 × 2 = 8 folhas.", "Depth 3: 2 × 2 × 2 = 8 leaves.")],
           ("2⁵ = 32. Por isso o `num_leaves=31` padrão do LightGBM é parecido com uma árvore de profundidade 5, só que livre para crescer torta.", "2⁵ = 32. That is why LightGBM's default `num_leaves=31` is similar to a depth-5 tree, only free to grow lopsided."),
           erros=[(10, "Isso seria 2 × 5. Cada andar dobra o número de folhas.", "That would be 2 × 5. Each floor doubles the number of leaves."), (25, "Isso é 5². O certo é 2⁵.", "That is 5². The right one is 2⁵.")]),
    escreva("preparar", ("Escreva `preparar(df)`: devolva uma **cópia** da tabela em que toda coluna de texto (tipo `object`) virou `category`. As outras ficam como estão, e a tabela original não muda.", "Write `prepare(df)`: return a **copy** of the table where every text column (type `object`) has become `category`. The others stay as they are, and the original table does not change."),
        '''def preparar(df):
    # percorra as colunas e troque o tipo das que guardam texto || go through the columns and change the type of those holding text
    return df

''' + _DADOS + '''
pronto = preparar(dados)
print(pronto.dtypes)''', _S1,
        [('str(_r1["ponto"].dtype) == "category"', "A coluna `ponto` ainda não é `category`. Use `.astype('category')`.", "The `point` column is not `category` yet. Use `.astype('category')`."),
         ('str(_r2["zona"].dtype) == "category" and str(_r2["ponto"].dtype) == "category"', "Funcionou só para `ponto`. Descubra as colunas de texto pelo tipo, sem escrever o nome delas.", "It only worked for `point`. Find the text columns by their type, without writing their names."),
         ('str(_r1["temperatura"].dtype) == "float64" and list(_r1.columns) == list(_d1.columns) and len(_r1) == len(_d1)', "As colunas de número precisam continuar como estavam, com as mesmas linhas e colunas.", "Number columns must stay as they were, with the same rows and columns."),
         ('_d1["ponto"].dtype == object', "A tabela que você recebeu mudou. Trabalhe numa cópia (`df.copy()`).", "The table you received changed. Work on a copy (`df.copy()`).")],
        [("Como saber o tipo de uma coluna?", "How do you find a column's type?"), ("`for c in df.columns:` e `if df[c].dtype == object:`; antes de tudo, `df = df.copy()`.", "`for c in df.columns:` and `if df[c].dtype == object:`; before anything, `df = df.copy()`."), ("`df.select_dtypes('object').columns` também dá a lista das colunas de texto.", "`df.select_dtypes('object').columns` also gives the list of text columns.")],
        ("Uma função que serve para qualquer tabela, e não só para esta.", "A function that works for any table, not just this one."),
        provas=_PROVA + '''_d1, _ = _dados(2, 30)
_r1 = preparar(_d1)
_d2 = _d1.assign(zona=["norte", "sul", "foz"] * 10)
_r2 = preparar(_d2)''',
        erradas=[("def preparar(df):\n    df = df.copy()\n    df[\"ponto\"] = df[\"ponto\"].astype(\"category\")\n    return df", 2), ([("    df = df.copy()\n", "")], 4)],
        outras=['''def preparar(df):
    texto = df.select_dtypes("object").columns
    return df.astype({c: "category" for c in texto})'''], pacotes=LGB),
    escreva("treinar_lgbm", ("Escreva `treinar_lgbm(df, y)`: devolva um **`LGBMRegressor` treinado** que use o ponto **como categoria**. Nos testes escondidos, dados novos chegam com o ponto como texto e passam pela mesma conversão, com as categorias do treino.", "Write `train_lgbm(df, y)`: return a **trained `LGBMRegressor`** that uses the point **as a category**. In the hidden tests, new data arrives with the point as text and goes through the same conversion, with the training categories."),
        '''from lightgbm import LGBMRegressor

def treinar_lgbm(df, y):
    pass

''' + _DADOS + '''
modelo = treinar_lgbm(dados[:1000], tocas[:1000])
if modelo is not None:
    teste = dados[1000:].copy()
    teste["ponto"] = pd.Categorical(teste["ponto"], categories=modelo.booster_.pandas_categorical[0])
    print("«MAE no teste:|test MAE:»", round(np.abs(modelo.predict(teste) - tocas[1000:]).mean(), 2))''', _S2,
        [('type(_m).__name__ == "LGBMRegressor"', "Devolva o `LGBMRegressor` já treinado.", "Return the already trained `LGBMRegressor`."),
         ('bool(_m.booster_.pandas_categorical)', "O modelo não recebeu nenhuma categoria. Converta `ponto` para `category` numa cópia da tabela antes do `fit`.", "The model received no category. Convert `point` to `category` in a copy of the table before `fit`."),
         ('_mae < 2.9', "Usou a categoria, mas o erro em dados novos ficou alto. Com 300 árvores e taxa 0,05 ele chega perto de 2,7.", "It used the category, but the error on new data is high. With 300 trees and a 0.05 rate it gets close to 2.7.")],
        [("O que o LightGBM precisa ver para tratar uma coluna como categoria?", "What does LightGBM need to see to treat a column as a category?"), ("Numa cópia: `df['ponto'] = df['ponto'].astype('category')`, depois `LGBMRegressor(...).fit(df, y)`.", "On a copy: `df['point'] = df['point'].astype('category')`, then `LGBMRegressor(...).fit(df, y)`."), ("A sua `preparar` da tarefa anterior faz exatamente a conversão.", "Your `prepare` from the previous task does exactly the conversion.")],
        ("Sem one-hot e sem inventar ordem entre os pontos. Ponto que só aparece no teste cai no grupo “outros” da árvore.", "No one-hot and no made-up order between points. A point that only shows up in the test set falls into the tree's “others” group."),
        provas=_PROVA + '''_d, _y = _dados(1, 1600)
_m = treinar_lgbm(_d[:1000].copy(), _y[:1000])
_t = _d[1000:].copy()
if _m.booster_.pandas_categorical:
    _t["ponto"] = _pd.Categorical(_t["ponto"], categories=_m.booster_.pandas_categorical[0])
else:
    _t["ponto"] = _t["ponto"].str[1:].astype(int)
_mae = float(_np.abs(_m.predict(_t) - _y[1000:]).mean())''',
        erradas=[("from lightgbm import LGBMRegressor\ndef treinar_lgbm(df, y):\n    df = df.copy()\n    df[\"ponto\"] = df[\"ponto\"].str[1:].astype(int)\n    return LGBMRegressor(verbose=-1).fit(df, y)", 2), ([("n_estimators=300, learning_rate=0.05", "n_estimators=5, learning_rate=0.05")], 3)],
        outras=['''import lightgbm as lgb
def treinar_lgbm(df, y):
    df = df.astype({"ponto": "category"})
    return lgb.LGBMRegressor(n_estimators=500, learning_rate=0.03, num_leaves=15, verbose=-1).fit(df, y)'''], pacotes=LGB),
    escolha(("Com só 500 linhas, o `num_leaves=63` erra mais que o `num_leaves=4` na validação cruzada. Por quê?", "With only 500 rows, `num_leaves=63` errs more than `num_leaves=4` in cross-validation. Why?"), [
        op("Com 63 folhas permitidas, as árvores crescem até o limite do min_child_samples e pegam o ruído", "With 63 leaves allowed, trees grow to the min_child_samples limit and pick up the noise", "Com 63 permitidas, cada árvore cresce até o limite do `min_child_samples` (umas 13 folhas de 20 linhas) e pega ruído; aqui 4 folhas bastam.", "With 63 allowed, each tree grows to the limit set by `min_child_samples` (about 13 leaves of 20 rows) and picks up noise; 4 leaves are enough here.", True),
        op("O LightGBM só aceita até 31 folhas e corta o resto sem avisar ninguém", "LightGBM only accepts up to 31 leaves and silently cuts the rest", "Ele aceita milhares de folhas; 31 é só o padrão.", "It accepts thousands of leaves; 31 is only the default."),
        op("Com mais folhas a categoria do ponto deixa de ser usada pelo modelo nos cortes, e só os números contam", "With more leaves the point category stops being used by the model in splits, and only the numbers count", "A categoria continua lá. O problema é o tamanho das folhas.", "The category is still there. The problem is the size of the leaves."),
        op("Quatro folhas por árvore sempre ganham, em qualquer conjunto de dados", "Four leaves per tree always win, on any dataset at all", "Com 50 mil linhas e interações fortes, mais folhas costumam ganhar.", "With 50 thousand rows and strong interactions, more leaves usually win.")],
        [("Quantos exemplos sobram em cada folha?", "How many examples are left in each leaf?"), ("Folha com 5 exemplos dá uma média muito instável. `min_child_samples` (padrão 20) limita isso.", "A leaf with 5 examples gives a very unstable mean. `min_child_samples` (default 20) limits that."), ("Uma pesquisa com 3 pessoas por bairro diz mais sobre as 3 pessoas que sobre o bairro.", "A survey of 3 people per neighbourhood says more about those 3 people than about the neighbourhood.")],
        ("Folhas demais para poucos dados é decorar. Quem decide é a validação, não o padrão da biblioteca.", "Too many leaves for little data is memorising. Validation decides, not the library default.")),
    escreva("escolher_folhas", ("Sem ajuda. Escreva `escolher_folhas(X, y, opcoes)`: para cada `num_leaves` da lista, meça o **MAE médio numa validação cruzada de 5 dobras** de um `LGBMRegressor(num_leaves=k, n_estimators=100, learning_rate=0.1, verbose=-1)` e devolva o **`num_leaves` de menor erro**.", "No help this time. Write `choose_leaves(X, y, options)`: for each `num_leaves` in the list, measure the **mean MAE over a 5-fold cross-validation** of an `LGBMRegressor(num_leaves=k, n_estimators=100, learning_rate=0.1, verbose=-1)` and return the **`num_leaves` with the lowest error**."),
        '''from lightgbm import LGBMRegressor
from sklearn.model_selection import cross_val_score

def escolher_folhas(X, y, opcoes):
    pass

''' + _DADOS + '''
dados["ponto"] = dados["ponto"].astype("category")
print("«com 500 linhas:|with 500 rows:»", escolher_folhas(dados[:500], tocas[:500], [4, 15, 63]))''', _S3,
        [('escolher_folhas(_a, _b, [7]) == 7', "Com uma opção só, a resposta é ela mesma. Devolva o número de folhas, e não o erro.", "With a single option, the answer is that option. Return the number of leaves, not the error."),
         ('_confere(escolher_folhas, [(_a, _b, [4, 15, 63])], _ref)', "Escolheu o número errado. `cross_val_score` devolve o MAE **negativo** (`neg_mean_absolute_error`): o menor erro é o maior valor, ou troque o sinal.", "It chose the wrong number. `cross_val_score` returns the MAE as **negative** (`neg_mean_absolute_error`): the lowest error is the highest value, or flip the sign."),
         ('_confere(escolher_folhas, [(_c, _e, [15, 31, 63])], _ref)', "Com outras opções e outras linhas, a resposta errou. Confira se a função usa o `X`, o `y` e as `opcoes` que recebeu, e não os da tela.", "With other options and other rows, the answer was wrong. Check that the function uses the `X`, `y` and `options` it was given, not the ones on screen.")],
        [("Que pontuação do `cross_val_score` mede o MAE?", "Which `cross_val_score` scoring measures MAE?"), ("Guarde `{k: erro}` num dicionário e devolva `min(erros, key=erros.get)`.", "Store `{k: error}` in a dictionary and return `min(errors, key=errors.get)`."), ("É a mesma busca do Mundo 13, com o LightGBM no lugar da árvore.", "It is the same search as World 13, with LightGBM instead of the tree.")],
        ("Ganham 4 folhas: aqui cada coluna age quase sozinha, e árvores pequenas bastam. Com interações fortes e muitos dados, mais folhas passam a valer a pena. O padrão 31 não é uma resposta, é um ponto de partida.", "4 leaves win: here each column acts almost on its own, and small trees are enough. With strong interactions and lots of data, more leaves become worth it. The default 31 is not an answer, it is a starting point."),
        provas=_PROVA + '''from lightgbm import LGBMRegressor as _L
from sklearn.model_selection import cross_val_score as _cv
def _ref(X, y, opcoes):
    e = {k: -_cv(_L(num_leaves=k, n_estimators=100, learning_rate=0.1, verbose=-1), X, y, cv=5, scoring="neg_mean_absolute_error").mean() for k in opcoes}
    return min(e, key=e.get)
_d, _y = _dados(4, 1400)
_d["ponto"] = _d["ponto"].astype("category")
_a, _b, _c, _e = _d[:500], _y[:500], _d[500:1400], _y[500:1400]''',
        erradas=[([("return min(erros, key=erros.get)", "return max(erros, key=erros.get)")], 2), ([("-cross_val_score", "cross_val_score")], 2), ([("return min(erros, key=erros.get)", "return min(erros.values())")], 1)],
        outras=['''import numpy as np
from lightgbm import LGBMRegressor
from sklearn.model_selection import cross_val_score
def escolher_folhas(X, y, opcoes):
    notas = [cross_val_score(LGBMRegressor(num_leaves=k, n_estimators=100, learning_rate=0.1, verbose=-1), X, y, cv=5, scoring="neg_mean_absolute_error").mean() for k in opcoes]
    return opcoes[int(np.argmax(notas))]'''], pacotes=LGB),
], ("**LightGBM** cresce cada árvore folha por folha: o botão é **`num_leaves`**, com `min_child_samples` de freio. Coluna `category` do pandas vira categoria nativa, sem one-hot. Folhas certas saem da validação cruzada.", "**LightGBM** grows each tree leaf by leaf: the knob is **`num_leaves`**, with `min_child_samples` as a brake. A pandas `category` column becomes a native category, no one-hot. The right leaves come from cross-validation."), quem="nina")
