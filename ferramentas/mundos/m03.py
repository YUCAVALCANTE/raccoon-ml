"""Mundo 03 · Features: escala, one-hot e valores faltando, sempre aprendidos só no treino."""
import random

from base import P, arq, banca, codigo, csv, escolha, ideia, licao, numero, op, glossario

glossario({"salinidade": "salinity", "turbidez": "turbidity", "leituras": "readings", "zona": "zone", "escala": "scaler",
           "x_treino_esc": "X_train_sc", "x_teste_esc": "X_test_sc", "codificador": "encoder", "colunas_teste": "test_columns",
           "mangue": "mangrove", "canal": "channel", "barra": "sandbar", "foz": "estuary",
           "numericas": "numeric", "preparo": "prep", "mediana_aprendida": "learned_median"})

# 12 dias, 6 leituras por dia. Os dias 11 e 12 foram de chuva (turbidez alta) e trazem uma zona nova, a foz.
# O sensor de turbidez falha às vezes (célula vazia). Dados inventados.
_r = random.Random(3)
_LEITURAS = []
for _dia in range(1, 13):
    _chuva = _dia >= 11
    for _k in range(6):
        _zona = "foz" if _chuva and _k % 3 == 0 else ["mangue", "canal", "barra"][_k % 3]
        _sal = round(_r.uniform(18, 34) - (6 if _chuva else 0), 1)
        _tur = None if _r.random() < 0.12 else round(_r.uniform(20, 120) + (180 if _chuva else 0))
        _LEITURAS.append([_dia, _zona, _sal, _tur])

MUNDO = {"numero": "03", "nome": "Features", "lugar": "m03", "ato": 1,
         "titulo": P("Colunas que o modelo entende", "Columns a model can read"),
         "abertura": P("Salinidade vai de 0 a 40, turbidez passa de 300, e “zona” nem é número. Antes de treinar, cada coluna precisa falar a língua do modelo, sem espiar o teste.",
                       "Salinity runs from 0 to 40, turbidity goes past 300, and “zone” is not even a number. Before training, every column has to speak the model's language, without peeking at the test set."),
         "competencia": P("Padronizar escalas, codificar categorias e tratar valores faltando, aprendendo tudo só no treino",
                          "Standardise scales, encode categories and handle missing values, learning everything from the training set only")}

LICOES = [
    licao(("Escalas diferentes", "Different scales"), 4, [
        ideia(("Gramas contra toneladas", "Grams against tonnes"), [
            ("A salinidade da água vai de 0 a uns 40. A turbidez (quanto a água está turva) vai de 0 a centenas. Para um modelo que mede **distâncias**, uma diferença de 100 em turbidez parece muito maior que 10 em salinidade, mesmo que a salinidade importe mais.",
             "Water salinity runs from 0 to about 40. Turbidity (how cloudy the water is) runs from 0 into the hundreds. For a model that measures **distances**, a difference of 100 in turbidity looks far bigger than 10 in salinity, even if salinity matters more."),
            ("A saída é **padronizar**: de cada valor, tirar a média da coluna e dividir pelo desvio padrão. Toda coluna passa a ter média 0 e desvio 1.",
             "The fix is to **standardise**: from each value, subtract the column mean and divide by the standard deviation. Every column ends up with mean 0 and deviation 1.")],
            termo=(("Padronização", "Standardisation"), ("Transformar cada valor em z = (x − média) / desvio padrão. Em inglês, standardization (ou standard scaling).", "Turning each value into z = (x − mean) / standard deviation."))),
        ideia(("Duas leituras, uma distância", "Two readings, one distance"), [
            ("Calculei a distância entre duas leituras: salinidade 20 e 30, turbidez 100 e 140. Deu uns 41, e quase tudo veio da turbidez!",
             "I computed the distance between two readings: salinity 20 and 30, turbidity 100 and 140. It came out around 41, and almost all of it came from turbidity!"),
            ("Depois de padronizar, as duas colunas passam a contar na mesma moeda.", "After standardising, both columns count in the same currency.")], quem="nina",
            tabela={"colunas": [P("leitura", "reading"), P("salinidade", "salinity"), P("turbidez", "turbidity"), P("salinidade padronizada", "standardised salinity"), P("turbidez padronizada", "standardised turbidity")],
                    "linhas": [["A", 20, 100, -1.0, -0.4], ["B", 30, 140, 1.0, 0.4]],
                    "legenda": P("Antes da escala, a turbidez manda. Depois, as duas pesam parecido.", "Before scaling, turbidity rules. After, both weigh about the same.")}),
    ], [
        numero(("A salinidade no treino tem média 30 e desvio padrão 5. Quanto vale uma leitura de salinidade **40** depois de padronizada?", "Training salinity has mean 30 and standard deviation 5. What is a salinity reading of **40** after standardising?"), 2,
               [("Quantos desvios padrão o 40 está acima da média?", "How many standard deviations above the mean is 40?"), ("z = (x − média) / desvio.", "z = (x − mean) / deviation."), ("Com média 10 e desvio 2, o valor 16 vira (16 − 10) / 2 = 3.", "With mean 10 and deviation 2, the value 16 becomes (16 − 10) / 2 = 3.")],
               ("(40 − 30) / 5 = 2: dois desvios acima da média.", "(40 − 30) / 5 = 2: two deviations above the mean."), tol=0.01,
               erros=[(10, "Você tirou a média, mas esqueceu de dividir pelo desvio.", "You subtracted the mean but forgot to divide by the deviation."), (8, "Faltou tirar a média antes de dividir: (40 − 30) / 5.", "You need to subtract the mean before dividing: (40 − 30) / 5.")]),
        banca(("Para cada caso, a escala das colunas muda o resultado do modelo?", "For each case, does the scale of the columns change the model's result?"),
              {"tipo": "classificar", "categorias": [{"id": "sim", "texto": P("Precisa padronizar", "Needs standardising")}, {"id": "nao", "texto": P("A escala não muda o resultado", "Scale does not change the result")}], "itens": [
                  {"texto": P("kNN com salinidade e turbidez", "kNN with salinity and turbidity"), "certa": "sim", "fb": P("O kNN mede distâncias: a coluna de números maiores domina.", "kNN measures distances: the column with bigger numbers dominates.")},
                  {"texto": P("Árvore de decisão com as mesmas colunas", "A decision tree with the same columns"), "certa": "nao", "fb": P("A árvore corta uma coluna por vez num limiar. Mudar a escala só muda o número do limiar.", "A tree cuts one column at a time at a threshold. Rescaling only changes the threshold's number.")},
                  {"texto": P("Regressão com regularização (Ridge), que pune coeficientes grandes", "Regression with regularisation (Ridge), which penalises large coefficients"), "certa": "sim", "fb": P("A punição compara coeficientes entre colunas, e o tamanho deles depende da escala.", "The penalty compares coefficients across columns, and their size depends on the scale.")},
                  {"texto": P("Regressão linear comum, sem regularização", "Plain linear regression, without regularisation"), "certa": "nao", "fb": P("Os coeficientes mudam para compensar, mas as previsões ficam iguais.", "The coefficients change to compensate, but the predictions stay the same.")}]},
              [("O modelo compara números de colunas diferentes entre si?", "Does the model compare numbers from different columns with each other?"), ("Distância e punição de coeficientes misturam colunas; cortes de árvore olham uma coluna por vez.", "Distances and coefficient penalties mix columns; tree cuts look at one column at a time."),
               ("Comparar alturas em metros e pesos em gramas numa mesma soma é injusto; ordenar só por altura não depende da unidade.", "Adding heights in metres and weights in grams in one sum is unfair; sorting by height alone does not depend on the unit.")],
              ("Distâncias e regularização sentem a escala. Árvores e a regressão comum, não. Na dúvida, padronizar não atrapalha.", "Distances and regularisation feel the scale. Trees and plain regression do not. When in doubt, standardising does no harm."),
              previsao=(("Antes de separar: num kNN com salinidade (0 a 40) e turbidez (0 a 500), qual coluna manda na distância?", "Before sorting: in a kNN with salinity (0 to 40) and turbidity (0 to 500), which column rules the distance?"),
                        [("A turbidez", "Turbidity"), ("A salinidade", "Salinity"), ("As duas pesam igual", "Both weigh the same")], 0,
                        ("A turbidez: suas diferenças são de centenas, as da salinidade, de dezenas.", "Turbidity: its differences are in the hundreds, salinity's in the tens."))),
        escolha(("Sem padronizar, por que o kNN da Nina quase ignora a salinidade?", "Without standardising, why does Nina's kNN almost ignore salinity?"), [
            op("A turbidez varia em centenas e domina a distância", "Turbidity varies by hundreds and dominates the distance", "Isso. Na conta da distância, diferenças grandes engolem as pequenas.", "Yes. In the distance sum, big differences swallow small ones.", True),
            op("A salinidade tem pouca relação com o alvo da estação", "Salinity has little to do with the station's target", "Pode até ter muita relação. O kNN a ignora por causa da escala, não da utilidade.", "It may be very related. kNN ignores it because of scale, not usefulness."),
            op("O kNN só usa a primeira coluna da tabela para medir", "kNN only uses the first column of the table to measure", "O kNN usa todas as colunas. O problema é o peso de cada uma.", "kNN uses every column. The problem is how much each one weighs."),
            op("Números pequenos são arredondados para zero na conta", "Small numbers get rounded to zero in the calculation", "Ninguém arredonda nada. Eles só contam pouco perto das diferenças grandes.", "Nothing gets rounded. They just count little next to the big differences.")],
            [("Qual das duas colunas tem diferenças maiores entre leituras?", "Which of the two columns has bigger differences between readings?"), ("A distância soma diferenças ao quadrado: a maior manda.", "Distance adds up squared differences: the biggest one rules."),
             ("Comparando casas por “quartos” (1 a 5) e “preço” (em milhares), o preço decide quem é vizinho de quem.", "Comparing houses by “bedrooms” (1 to 5) and “price” (in thousands), price decides who neighbours whom.")],
            ("Para modelos de distância, padronize: cada coluna passa a contar pelo que informa, não pelo tamanho dos números.", "For distance models, standardise: each column then counts for what it tells, not for the size of its numbers.")),
    ], ("**Padronizar**: z = (x − média) / desvio. Modelos de distância (kNN) e com regularização precisam; árvores, não.", "**Standardise**: z = (x − mean) / deviation. Distance models (kNN) and regularised ones need it; trees do not.")),

    licao(("Categorias e buracos", "Categories and gaps"), 4, [
        ideia(("Zona não é número", "Zone is not a number"), [
            ("As leituras vêm de três zonas: mangue, canal e barra. Trocar por 1, 2 e 3 inventa uma ordem (a barra seria “mais” que o mangue) e distâncias que não existem.",
             "The readings come from three zones: mangrove, channel and sandbar. Swapping them for 1, 2 and 3 invents an order (sandbar would be “more” than mangrove) and distances that do not exist."),
            ("O **one-hot** cria uma coluna de 0 e 1 para cada categoria: `zona_mangue`, `zona_canal`, `zona_barra`. Cada leitura tem um 1 só, na sua zona.",
             "**One-hot** creates a column of 0s and 1s for each category: `zone_mangrove`, `zone_channel`, `zone_sandbar`. Each reading has a single 1, in its own zone.")],
            termo=(("One-hot encoding", "One-hot encoding"), ("Transformar uma coluna de categorias em várias colunas 0/1, uma por categoria.", "Turning a column of categories into several 0/1 columns, one per category."))),
        ideia(("O sensor que falhou", "The sensor that failed"), [
            ("O sensor de turbidez falhou em 20 leituras. Vou apagar essas linhas e pronto!", "The turbidity sensor failed on 20 readings. I'll just delete those rows!"),
            ("Apagar joga fora a salinidade e a zona, que estavam boas. Melhor **preencher** o buraco com a mediana da coluna, calculada **só no treino**.",
             "Deleting throws away the salinity and the zone, which were fine. Better to **fill** the gap with the column median, computed **on the training set only**.")], quem="nina",
            termo=(("Imputação", "Imputation"), ("Preencher valores faltando com uma estimativa, como a média ou a mediana da coluna no treino.", "Filling in missing values with an estimate, such as the training column's mean or median."))),
    ], [
        escolha(("Por que não trocar as zonas mangue, canal e barra por 1, 2 e 3?", "Why not swap the zones mangrove, channel and sandbar for 1, 2 and 3?"), [
            op("Inventa uma ordem e distâncias que as zonas não têm", "It invents an order and distances the zones do not have", "Isso. Para o modelo, a barra ficaria “duas vezes mais longe” do mangue que o canal.", "Yes. To the model, sandbar would be “twice as far” from mangrove as channel is.", True),
            op("Porque números inteiros ocupam memória demais na tabela", "Because whole numbers take up too much memory in the table", "Ocupam menos memória que o one-hot. O problema é o significado, não o espaço.", "They take less memory than one-hot. The problem is meaning, not space."),
            op("Porque o scikit-learn não aceita números inteiros nas colunas", "Because scikit-learn does not accept whole numbers in columns", "Aceita sem problema. Por isso o erro passa despercebido.", "It accepts them fine. That is why the mistake goes unnoticed."),
            op("Porque o modelo passaria a ignorar a coluna de zona", "Because the model would start ignoring the zone column", "Ele não ignora: pior, usa uma ordem falsa como se fosse verdade.", "It does not ignore it: worse, it uses a false order as if it were true.")],
            [("Faz sentido dizer que barra − mangue = 2?", "Does it make sense to say sandbar − mangrove = 2?"), ("Categorias sem ordem natural viram colunas 0/1, uma por categoria.", "Categories with no natural order become 0/1 columns, one per category."),
             ("Cores “vermelho, verde, azul” como 1, 2, 3 diriam que verde é a média de vermelho e azul. Não faz sentido.", "Colours “red, green, blue” as 1, 2, 3 would say green is the average of red and blue. That makes no sense.")],
            ("Categoria sem ordem vira **one-hot**. Número inventado cria uma ordem falsa que o modelo leva a sério.", "A category without order becomes **one-hot**. An invented number creates a false order the model takes seriously.")),
        numero(("A coluna “maré” tem 4 valores: enchente, cheia, vazante e seca. Quantas colunas o `OneHotEncoder` cria para ela, no padrão?", "The “tide” column has 4 values: rising, high, falling and low. How many columns does `OneHotEncoder` create for it, by default?"), 4,
               [("Quantas categorias diferentes existem?", "How many different categories are there?"), ("No padrão, o one-hot cria uma coluna por categoria.", "By default, one-hot creates one column per category."), ("Uma coluna “tamanho” com P, M e G vira 3 colunas.", "A “size” column with S, M and L becomes 3 columns.")],
               ("Quatro colunas, uma por fase da maré. Cada leitura tem 1 em uma delas e 0 nas outras.", "Four columns, one per tide phase. Each reading has a 1 in one of them and 0 in the others."),
               unidade=("colunas", "columns"),
               erros=[(1, "Uma coluna só seria trocar por números, o que cria ordem falsa. O one-hot abre em várias.", "A single column would mean swapping for numbers, which creates a false order. One-hot opens it into several."),
                      (3, "Com `drop=\"first\"` seriam 3. No padrão, o `OneHotEncoder` cria uma por categoria.", "With `drop=\"first\"` it would be 3. By default, `OneHotEncoder` makes one per category.")]),
        escolha(("O sensor de turbidez falhou em 20 das 200 leituras. Qual é o melhor primeiro passo?", "The turbidity sensor failed on 20 of the 200 readings. What is the best first step?"), [
            op("Preencher com a mediana calculada só no treino", "Fill in with the median computed on training only", "Isso. Mantém as linhas e não usa nada do teste.", "Yes. It keeps the rows and uses nothing from the test set.", True),
            op("Preencher com zero, porque zero é um valor neutro", "Fill in with zero, because zero is a neutral value", "Turbidez zero quer dizer água cristalina: é uma informação falsa, não neutra.", "Zero turbidity means crystal-clear water: that is false information, not neutral."),
            op("Preencher com a mediana de todas as leituras, teste incluso", "Fill in with the median of all readings, test set included", "Usar o teste para calcular a mediana vaza um pouco dele para o treino.", "Using the test set to compute the median leaks a bit of it into training."),
            op("Apagar a coluna de turbidez da tabela inteira", "Delete the turbidity column from the whole table", "Joga fora 180 leituras boas por causa de 20 buracos.", "It throws away 180 good readings because of 20 gaps.")],
            [("Qual opção não inventa informação falsa nem usa o teste?", "Which option neither invents false information nor uses the test set?"), ("Preencha com uma estimativa típica (a mediana) aprendida só nos dados de treino.", "Fill in with a typical estimate (the median) learned from training data only."),
             ("Se falta a idade de alguns alunos, use a mediana das idades da turma de treino, não zero anos.", "If some students' ages are missing, use the median age of the training class, not zero years.")],
            ("Buraco se preenche com estatística do **treino**. Zero inventa dado; usar o teste vaza.", "Gaps are filled with a **training** statistic. Zero invents data; using the test set leaks.")),
    ], ("Categoria sem ordem vira **one-hot**. Valor faltando se preenche (imputação) com a mediana **do treino**.", "A category without order becomes **one-hot**. A missing value is filled (imputation) with the **training** median.")),

    licao(("Transformar em Python", "Transforming in Python"), 6, [
        ideia(("Fit no treino, transform nos dois", "Fit on train, transform on both"), [
            ("Todo transformador do scikit-learn segue o ritual dos modelos: `fit` aprende (a média, o desvio, as categorias) e `transform` aplica.",
             "Every scikit-learn transformer follows the models' ritual: `fit` learns (the mean, the deviation, the categories) and `transform` applies."),
            ("A régua é aprendida **só no treino** e aplicada igual no teste. O teste nunca ensina nada.", "The ruler is learned **on the training set only** and applied the same way to the test set. The test teaches nothing.")],
            trecho=P('from sklearn.preprocessing import StandardScaler\n\nescala = StandardScaler()\nescala.fit(x_treino)\nx_teste_esc = escala.transform(x_teste)',
                     'from sklearn.preprocessing import StandardScaler\n\nscaler = StandardScaler()\nscaler.fit(X_train)\nX_test_sc = scaler.transform(X_test)')),
        ideia(("A categoria que ninguém viu", "The category nobody saw"), [
            ("Num dia de chuva, apareceu uma leitura da **foz**, zona que não existia no treino. Por padrão, o `OneHotEncoder` dá erro.",
             "On a rainy day, a reading came in from the **estuary**, a zone that did not exist in training. By default, `OneHotEncoder` raises an error."),
            ("Com `handle_unknown=\"ignore\"`, a categoria nova vira zeros em todas as colunas: o modelo segue funcionando, sem fingir que sabe.",
             "With `handle_unknown=\"ignore\"`, the new category becomes zeros in every column: the model keeps working, without pretending to know.")], quem="tavares"),
    ], [
        codigo(("Padronize salinidade e turbidez: aprenda a régua **só no treino** e aplique a mesma régua no teste.", "Standardise salinity and turbidity: learn the ruler **on the training set only** and apply the same ruler to the test set."),
               '''import numpy as np
from sklearn.preprocessing import StandardScaler

# colunas: salinidade, turbidez || columns: salinity, turbidity
x_treino = np.array([[22.0, 120], [30.5, 340], [27.1, 80], [33.0, 410], [25.4, 150], [29.8, 260]])
x_teste = np.array([[35.2, 500], [21.0, 90]])

escala = StandardScaler()
escala.___(x_treino)  # aprende média e desvio || learns mean and deviation
x_treino_esc = escala.transform(x_treino)
x_teste_esc = escala.___(x_teste)  # aplica a mesma régua || applies the same ruler

print("«médias aprendidas|learned means»:", escala.mean_.round(1))
print("«teste padronizado|standardised test»:", x_teste_esc.round(2))
plotar(x_treino_esc, nome="treino")
plotar(x_teste_esc, tinta="vermelho", nome="teste")''',
               '''import numpy as np
from sklearn.preprocessing import StandardScaler

# colunas: salinidade, turbidez || columns: salinity, turbidity
x_treino = np.array([[22.0, 120], [30.5, 340], [27.1, 80], [33.0, 410], [25.4, 150], [29.8, 260]])
x_teste = np.array([[35.2, 500], [21.0, 90]])

escala = StandardScaler()
escala.fit(x_treino)  # aprende média e desvio || learns mean and deviation
x_treino_esc = escala.transform(x_treino)
x_teste_esc = escala.transform(x_teste)  # aplica a mesma régua || applies the same ruler

print("«médias aprendidas|learned means»:", escala.mean_.round(1))
print("«teste padronizado|standardised test»:", x_teste_esc.round(2))
plotar(x_treino_esc, nome="treino")
plotar(x_teste_esc, tinta="vermelho", nome="teste")''',
               [('_perto(escala.mean_[1], x_treino[:, 1].mean())', "A régua deve vir do treino. Use `fit` no treino e, no teste, só `transform` (sem `fit` de novo).", "The ruler must come from the training set. Use `fit` on train and, on the test set, only `transform` (no new `fit`)."),
                ('abs(x_treino_esc.mean()) < 1e-6', "Depois de padronizado, o treino deveria ter média 0.", "After standardising, the training set should have mean 0."),
                ('np.allclose(x_teste_esc, (x_teste - escala.mean_) / escala.scale_)', "O teste deve usar a mesma régua do treino: `escala.transform(x_teste)`.", "The test set must use the same ruler as training: `scaler.transform(X_test)`."),
                ('len(_camadas) == 2', "Deixe as duas camadas na prancha: treino e teste.", "Keep both layers on the board: train and test.")],
               [("Qual método aprende e qual só aplica?", "Which method learns and which only applies?"), ("`fit` aprende a média e o desvio; `transform` usa o que foi aprendido. No teste, nada de aprender.", "`fit` learns the mean and deviation; `transform` uses what was learned. On the test set, no learning."),
                ("Com um `OneHotEncoder`: `cod.fit(zonas_treino)` e depois `cod.transform(zonas_teste)`.", "With a `OneHotEncoder`: `enc.fit(train_zones)` and then `enc.transform(test_zones)`.")],
               ("O treino ficou em volta do zero; o teste caiu fora porque tem uma leitura mais salgada e turva que todas do treino. É assim mesmo: o teste é medido com a régua do treino.", "Training sits around zero; the test points fall outside because one reading is saltier and cloudier than any in training. That is how it should be: the test is measured with the training ruler."),
               pacotes=["sklearn"], pecas=["fit", "transform", "fit_transform", "predict"],
               painel={"eixos": {"x": P("salinidade padronizada", "standardised salinity"), "y": P("turbidez padronizada", "standardised turbidity")}}),
        codigo(("Codifique a zona com one-hot. No teste aparece a **foz**, que o treino nunca viu: faça o codificador ignorar categorias novas.", "One-hot encode the zone. The **estuary** shows up in the test set, and training never saw it: make the encoder ignore new categories."),
               '''from sklearn.preprocessing import OneHotEncoder

zona_treino = [["mangue"], ["canal"], ["barra"], ["mangue"], ["canal"]]
zona_teste = [["barra"], ["foz"]]  # foz nunca apareceu no treino || the estuary never showed up in training

codificador = OneHotEncoder(handle_unknown="___", sparse_output=False)
codificador.fit(zona_treino)
colunas_teste = codificador.transform(zona_teste)

print("«categorias aprendidas|learned categories»:", list(codificador.categories_[0]))
print(colunas_teste)''',
               '''from sklearn.preprocessing import OneHotEncoder

zona_treino = [["mangue"], ["canal"], ["barra"], ["mangue"], ["canal"]]
zona_teste = [["barra"], ["foz"]]  # foz nunca apareceu no treino || the estuary never showed up in training

codificador = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
codificador.fit(zona_treino)
colunas_teste = codificador.transform(zona_teste)

print("«categorias aprendidas|learned categories»:", list(codificador.categories_[0]))
print(colunas_teste)''',
               [('codificador.handle_unknown == "ignore"', "Para não quebrar com categoria nova, use `handle_unknown=\"ignore\"`.", "To avoid breaking on a new category, use `handle_unknown=\"ignore\"`."),
                ('"foz" not in list(codificador.categories_[0])', "As categorias devem vir só do treino: o `fit` é com `zona_treino`.", "The categories must come from training only: `fit` with `zone_train`."),
                ('colunas_teste.shape == (2, 3)', "Deveriam sair 3 colunas, uma por zona do treino.", "There should be 3 columns, one per training zone."),
                ('colunas_teste[1].sum() == 0', "A foz deveria virar uma linha só de zeros.", "The estuary should become a row of zeros only.")],
               [("O que o codificador deve fazer quando encontra algo que nunca viu?", "What should the encoder do when it meets something it never saw?"), ("As opções de `handle_unknown` incluem `\"error\"` (o padrão) e `\"ignore\"`.", "`handle_unknown` options include `\"error\"` (the default) and `\"ignore\"`."),
                ("Com `OneHotEncoder(handle_unknown=\"ignore\")`, um tamanho “GG” que não estava no treino vira `[0, 0, 0]`.", "With `OneHotEncoder(handle_unknown=\"ignore\")`, a size “XXL” that was not in training becomes `[0, 0, 0]`.")],
               ("A barra virou um 1 na coluna dela, e a foz virou zeros: o modelo não quebra e não finge que conhece a zona nova.", "The sandbar became a 1 in its column, and the estuary became zeros: the model does not break and does not pretend to know the new zone."),
               pacotes=["sklearn"], pecas=['"ignore"', '"error"', "zona_treino", "zona_teste"], semPrancha=True),
        escolha(("A Nina rodou `StandardScaler().fit(X)` com **todas** as leituras e só depois dividiu treino e teste. Qual é o problema?", "Nina ran `StandardScaler().fit(X)` on **all** the readings and only then split train and test. What is the problem?"), [
            op("A média e o desvio usaram o teste: um pouco dele vazou", "The mean and deviation used the test set: a bit of it leaked", "Isso. O treino passou a carregar informação do teste, e a avaliação fica otimista.", "Yes. Training now carries information from the test set, and the evaluation becomes optimistic.", True),
            op("Nenhum, porque a média quase não muda com 20% a mais de leituras", "None, because the mean barely changes with 20% more readings", "Às vezes muda pouco, às vezes muito (dias de chuva!). E o hábito errado volta em casos piores.", "Sometimes it changes little, sometimes a lot (rainy days!). And the bad habit comes back in worse cases."),
            op("O StandardScaler deveria ter sido ajustado só nas leituras do teste", "The StandardScaler should have been fitted on the test readings only", "Ao contrário: a régua vem do treino. O teste só recebe a transformação.", "The opposite: the ruler comes from training. The test set only receives the transform."),
            op("Padronizar antes de dividir apaga a ordem dos dias de coleta", "Standardising before splitting erases the order of collection days", "A ordem das linhas continua igual. O problema é o que a régua aprendeu.", "The row order stays the same. The problem is what the ruler learned.")],
            [("De onde vieram a média e o desvio que a régua aprendeu?", "Where did the mean and deviation the ruler learned come from?"), ("Qualquer `fit` que veja o teste vaza informação, mesmo um transformador.", "Any `fit` that sees the test set leaks information, even a transformer."),
             ("Calcular a nota de corte de um concurso olhando as provas dos próprios candidatos que você vai avaliar já é espiar.", "Setting an exam's pass mark by looking at the papers of the very candidates you will grade is already peeking.")],
            ("Divida primeiro; depois `fit` no treino e `transform` no resto. Vale para escala, imputação e encoding.", "Split first; then `fit` on train and `transform` on the rest. It holds for scaling, imputation and encoding.")),
    ], ("`fit` no **treino**, `transform` no treino e no teste. `OneHotEncoder(handle_unknown=\"ignore\")` aguenta categorias novas.", "`fit` on **train**, `transform` on train and test. `OneHotEncoder(handle_unknown=\"ignore\")` copes with new categories.")),
]

DESAFIO = licao(("Sem espiar o teste", "No peeking at the test"), 8, [
    ideia(("A preparação completa", "The full preparation"), [
        ("As leituras da estação têm salinidade, turbidez com buracos do sensor e a zona de coleta. Os dias 11 e 12, de chuva, são o teste: água mais turva e uma zona nova, a foz.",
         "The station readings have salinity, turbidity with sensor gaps and the collection zone. Days 11 and 12, which were rainy, are the test set: cloudier water and a new zone, the estuary."),
        ("Quero tudo num `ColumnTransformer`: preencher, padronizar e codificar, aprendendo **só com o treino**. Depois quero ver que a mediana usada veio do treino, não de tudo. Os dados são inventados.",
         "I want it all in a `ColumnTransformer`: fill, standardise and encode, learning **from training only**. Then I want to see that the median used came from training, not from everything. The data is made up.")], quem="tavares",
        termo=(("ColumnTransformer", "ColumnTransformer"), ("Aplica uma transformação a cada grupo de colunas (números de um jeito, categorias de outro) e junta tudo, com um único fit.", "Applies one transformation to each group of columns (numbers one way, categories another) and joins it all, with a single fit."))),
], [
    banca(("Quais destes passos vazam informação do teste?", "Which of these steps leak information from the test set?"),
          {"tipo": "classificar", "categorias": [{"id": "vaza", "texto": P("Vaza", "Leaks")}, {"id": "ok", "texto": P("Não vaza", "No leak")}], "itens": [
              {"texto": P("Ajustar o StandardScaler em todas as leituras e só depois dividir", "Fit the StandardScaler on all readings and only then split"), "certa": "vaza", "fb": P("A média e o desvio carregam o teste para dentro do treino.", "The mean and deviation carry the test set into training.")},
              {"texto": P("Calcular a mediana para preencher buracos só com o treino", "Compute the median for filling gaps from training only"), "certa": "ok", "fb": P("A estatística vem do treino e é aplicada no teste.", "The statistic comes from training and is applied to the test set.")},
              {"texto": P("Preencher a turbidez que falta no teste com a média do próprio teste", "Fill missing test turbidity with the test set's own mean"), "certa": "vaza", "fb": P("O teste está ensinando algo a ele mesmo. A régua deveria vir do treino.", "The test set is teaching itself something. The ruler should come from training.")},
              {"texto": P("Aprender as zonas no treino e ignorar zona nova no teste", "Learn the zones on training and ignore a new zone in the test set"), "certa": "ok", "fb": P("Categorias do treino, e a novidade vira zeros. Nada do teste entra.", "Training categories, and the newcomer becomes zeros. Nothing from the test gets in.")},
              {"texto": P("Escolher as colunas olhando a correlação com o alvo no teste", "Pick the columns by looking at their correlation with the target in the test set"), "certa": "vaza", "fb": P("A escolha das colunas usou o teste. Ele deixou de ser prova.", "The column choice used the test set. It is no longer an exam.")}]},
          [("Em cada passo, quem está ensinando: o treino ou o teste?", "In each step, who is doing the teaching: the training set or the test set?"), ("Qualquer número aprendido (média, mediana, categorias, escolha de colunas) deve vir só do treino.", "Any learned number (mean, median, categories, column choice) must come from training only."),
           ("Um professor que prepara a aula olhando as questões da prova final já entregou a prova.", "A teacher who plans the lesson by looking at the final exam questions has already given the exam away.")],
          ("Tudo o que é **aprendido** vem do treino. O teste só recebe o que já foi decidido.", "Everything that is **learned** comes from training. The test set only receives what was already decided.")),
    codigo(("Monte o preparo: mediana e padronização nos números, one-hot na zona. Ajuste **só no treino** e transforme o teste.", "Build the preparation: median and standardisation for the numbers, one-hot for the zone. Fit **on training only** and transform the test set."),
           '''import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

dados = pd.read_csv("leituras.csv")
treino = dados[dados["dia"] <= 8]
teste = dados[dados["dia"] >= 11]  # dias de chuva || rainy days

numericas = ["salinidade", "turbidez"]
preparo = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="___"), StandardScaler()), numericas),
    ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), ["zona"]),
])
preparo.fit(___)
x_treino = preparo.transform(treino)
x_teste = preparo.transform(teste)

mediana_aprendida = preparo.named_transformers_["num"][0].statistics_[1]
print("«mediana de turbidez usada|turbidity median used»:", mediana_aprendida)
print("«mediana do treino|training median»:", treino["turbidez"].median(), "| «mediana de tudo|median of everything»:", dados["turbidez"].median())
print("«colunas depois do preparo|columns after preparation»:", x_treino.shape[1])

plotar(x_treino[:, 0], x_treino[:, 1], nome="treino")
plotar(x_teste[:, 0], x_teste[:, 1], tinta="vermelho", nome="teste")''',
           '''import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

dados = pd.read_csv("leituras.csv")
treino = dados[dados["dia"] <= 8]
teste = dados[dados["dia"] >= 11]  # dias de chuva || rainy days

numericas = ["salinidade", "turbidez"]
preparo = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), numericas),
    ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), ["zona"]),
])
preparo.fit(treino)
x_treino = preparo.transform(treino)
x_teste = preparo.transform(teste)

mediana_aprendida = preparo.named_transformers_["num"][0].statistics_[1]
print("«mediana de turbidez usada|turbidity median used»:", mediana_aprendida)
print("«mediana do treino|training median»:", treino["turbidez"].median(), "| «mediana de tudo|median of everything»:", dados["turbidez"].median())
print("«colunas depois do preparo|columns after preparation»:", x_treino.shape[1])

plotar(x_treino[:, 0], x_treino[:, 1], nome="treino")
plotar(x_teste[:, 0], x_teste[:, 1], tinta="vermelho", nome="teste")''',
           [('preparo.named_transformers_["num"][0].strategy == "median"', "Os buracos se preenchem com a mediana: `strategy=\"median\"`.", "The gaps are filled with the median: `strategy=\"median\"`."),
            ('_perto(mediana_aprendida, treino["turbidez"].median())', "A mediana usada não é a do treino. O `fit` deve receber só `treino`.", "The median used is not the training one. `fit` must receive only `train`."),
            ('x_teste.shape[1] == 5', "Deveriam sair 5 colunas: 2 números e 3 zonas do treino.", "There should be 5 columns: 2 numbers and 3 training zones."),
            ('not pd.isna(x_teste).any()', "Ainda há buracos no teste transformado.", "There are still gaps in the transformed test set."),
            ('len(_camadas) == 2', "Deixe as duas camadas na prancha: treino e teste.", "Keep both layers on the board: train and test.")],
           [("Com qual pilha o preparo pode aprender?", "Which pile is the preparation allowed to learn from?"), ("A estratégia da mediana no `SimpleImputer` chama `\"median\"`; o `fit` recebe só o treino.", "The median strategy in `SimpleImputer` is called `\"median\"`; `fit` receives training only."),
            ("Para preencher com a média e aprender com as leituras de janeiro: `SimpleImputer(strategy=\"mean\").fit(janeiro)`.", "To fill with the mean and learn from January's readings: `SimpleImputer(strategy=\"mean\").fit(january)`.")],
           ("A mediana usada é a do treino (80), não a de tudo (85), que os dias de chuva puxavam para cima. Na prancha, o teste aparece mais turvo e menos salgado: medido com a régua do treino, sem ter ensinado nada.", "The median used is the training one (80), not the median of everything (85), which the rainy days pulled up. On the board, the test set shows up cloudier and less salty: measured with the training ruler, having taught nothing."),
           pacotes=["sklearn"], pecas=['"median"', '"mean"', "treino", "dados", "teste"], arquivos=arq(leituras=csv(["dia", "zona", "salinidade", "turbidez"], _LEITURAS)),
           painel={"eixos": {"x": P("salinidade padronizada", "standardised salinity"), "y": P("turbidez padronizada", "standardised turbidity")}}),
    escolha(("Por que juntar as transformações num `ColumnTransformer` ajuda a não vazar?", "Why does putting the transformations in a `ColumnTransformer` help avoid leakage?"), [
        op("Cada `fit` aprende médias e categorias só dos dados que recebe", "Each `fit` learns means and categories only from the data it gets", "Isso. Um `fit` no treino, e o resto só recebe `transform`. Sem passo esquecido no caminho.", "Yes. One `fit` on training, and everything else only gets `transform`. No step forgotten along the way.", True),
        op("Ele padroniza o teste com a média calculada no próprio teste", "It standardises the test set with a mean computed on the test set itself", "Isso seria vazamento. Ele usa a régua aprendida no treino.", "That would be leakage. It uses the ruler learned on training."),
        op("Ele apaga do teste as linhas que têm algum valor faltando", "It deletes the test rows that have any missing value", "Ele preenche os buracos com a mediana do treino, não apaga linhas.", "It fills the gaps with the training median, it does not delete rows."),
        op("Ele dispensa separar treino e teste antes de fazer o ajuste", "It makes splitting train and test before fitting unnecessary", "Ao contrário: ele só protege se o `fit` receber apenas o treino.", "The opposite: it only protects you if `fit` receives training alone.")],
        [("Quantos `fit` existem no código, e com que dados?", "How many `fit` calls are in the code, and on what data?"), ("Juntar tudo num objeto só garante que tudo aprende do mesmo lugar, o treino.", "Putting it all in one object guarantees everything learns from the same place, training."),
         ("Uma receita escrita num cartão só evita esquecer um ingrediente; mas quem escolhe os ingredientes ainda é você.", "A recipe written on a single card avoids forgetting an ingredient; but you still choose the ingredients.")],
        ("Transformações num objeto só, `fit` no treino, `transform` no resto: é assim que nada do teste escapa para dentro do modelo.", "Transformations in one object, `fit` on training, `transform` on the rest: that is how nothing from the test set slips into the model.")),
], ("Imputação, escala e encoding são **aprendidos**: `fit` só no treino, dentro de um `ColumnTransformer`, e `transform` no teste.", "Imputation, scaling and encoding are **learned**: `fit` on training only, inside a `ColumnTransformer`, and `transform` on the test set."))
DESAFIO["entrega"] = P("As colunas da estação agora chegam ao modelo padronizadas, codificadas e sem buracos, com tudo aprendido no treino. Hora de prever números de verdade: o consumo de energia.",
                       "The station's columns now reach the model standardised, encoded and gap-free, with everything learned on training. Time to predict real numbers: energy use.")
