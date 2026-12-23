"""Mundo 13 · Tuning: hiperparâmetros, GridSearchCV e pipelines (com ColumnTransformer) para validar sem vazamento."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario, arq, csv
import random

glossario({"escala": "scaler", "grade": "grid", "busca": "search", "alga": "algae", "luz": "light", "nitrato": "nitrate",
           "zona": "zone", "estressado": "stressed", "preparo": "prep", "preencher": "fill", "numericas": "numeric",
           "salinidade": "salinity", "turbidez": "turbidity", "oxigenio": "oxygen", "floresta": "forest", "notas": "scores",
           "nota": "score", "nota_teste": "test_score", "parcelas": "plots", "risco": "risk", "rio": "river", "mar": "ocean", "canal": "channel"})

MUNDO = {"numero": "13", "nome": "Tuning", "lugar": "m13", "ato": 3,
         "titulo": P("Os botões do modelo", "The model's knobs"),
         "abertura": P("Profundidade, número de vizinhos, folhas mínimas: quem gira esses botões é você. E a escolha também precisa de validação, com o preparo dos dados dentro dela.", "Depth, number of neighbours, minimum leaf size: you turn those knobs. And that choice needs validation too, with the data preparation inside it."),
         "competencia": P("Buscar hiperparâmetros com GridSearchCV, com o pré-processamento dentro do pipeline", "Search hyperparameters with GridSearchCV, with preprocessing inside the pipeline")}


def _parcelas():
    """180 parcelas de mangue inventadas; ~8% sem medida de oxigênio."""
    r = random.Random(1314)
    zonas = {"rio": P("rio", "river"), "mar": P("mar", "ocean"), "canal": P("canal", "channel")}
    linhas = []
    for _ in range(180):
        z = r.choice(["rio", "mar", "canal"])
        sal = {"rio": r.gauss(12, 4), "mar": r.gauss(32, 3), "canal": r.gauss(22, 4)}[z]
        tem, oxi, tur = r.gauss(27, 2), r.gauss(6, 1.2), r.gammavariate(2, 10)
        s = 0.12 * (sal - 22) + (1.0 if z == "canal" else 0) - 0.8 * (oxi - 6) + 0.03 * (tur - 20) + 0.2 * (tem - 27) + (0.9 if (oxi < 5 and tur > 25) else 0) + r.gauss(0, 0.9)
        linhas.append([round(sal, 1), round(tem, 1), None if r.random() < 0.08 else round(oxi, 2), round(tur, 1), zonas[z], int(s > 0.6)])
    return linhas


PARCELAS = arq(parcelas=csv(["salinidade", "temperatura", "oxigenio", "turbidez", "zona", "estressado"], _parcelas()))

LICOES = [
    licao(("Parâmetro ou hiperparâmetro?", "Parameter or hyperparameter?"), 4, [
        ideia(("Quem escolhe o quê", "Who chooses what"), [
            ("**Parâmetros** o modelo aprende sozinho no `fit`: os coeficientes da regressão, os cortes da árvore. **Hiperparâmetros** são escolhidos por você antes do `fit`: a profundidade máxima, o número de árvores, o k do kNN.",
             "The model learns **parameters** by itself during `fit`: the regression coefficients, the tree's splits. **Hyperparameters** are chosen by you before `fit`: the maximum depth, the number of trees, the k in kNN."),
            ("Hiperparâmetro errado dá underfitting (árvore rasa demais) ou overfitting (funda demais). Não dá para saber no chute.",
             "A wrong hyperparameter gives underfitting (a tree too shallow) or overfitting (too deep). You cannot know by guessing.")],
            termo=(("Hiperparâmetro", "Hyperparameter"), ("Configuração escolhida antes do treino, que o fit não aprende. Ex.: max_depth, n_estimators, n_neighbors.", "A setting chosen before training, which fit does not learn. E.g. max_depth, n_estimators, n_neighbors."))),
        ideia(("A busca em grade", "Grid search"), [
            ("A **busca em grade** experimenta todas as combinações de uma lista de valores e avalia cada uma com validação cruzada. Fica com a de maior média e retreina no treino todo.",
             "**Grid search** tries every combination from a list of values and scores each one with cross-validation. It keeps the one with the highest mean and retrains on all the training data."),
            ("O tamanho da grade é o produto das listas, vezes as dobras. Uma grade pequena e bem pensada vale mais que uma enorme: o Python do navegador agradece.",
             "The grid size is the product of the lists, times the folds. A small, well-thought-out grid beats a huge one: the browser's Python will thank you.")], quem="tavares"),
    ], [
        banca(("Separe o que o modelo aprende sozinho do que você escolhe antes.", "Separate what the model learns by itself from what you choose beforehand."),
              {"tipo": "classificar", "categorias": [{"id": "par", "texto": P("Parâmetro (aprendido)", "Parameter (learned)")}, {"id": "hip", "texto": P("Hiperparâmetro (escolhido)", "Hyperparameter (chosen)")}], "itens": [
                  {"texto": P("Os coeficientes de uma regressão linear", "The coefficients of a linear regression"), "certa": "par", "fb": P("O fit calcula os coeficientes a partir dos dados.", "fit calculates the coefficients from the data.")},
                  {"texto": P("O `max_depth` de uma árvore de decisão", "The `max_depth` of a decision tree"), "certa": "hip", "fb": P("Você define antes do fit. A árvore só obedece.", "You set it before fit. The tree just obeys.")},
                  {"texto": P("Os limiares de corte que a árvore escolheu em cada nó", "The split thresholds the tree chose at each node"), "certa": "par", "fb": P("A árvore escolhe os cortes olhando os dados: parâmetros.", "The tree picks the splits by looking at the data: parameters.")},
                  {"texto": P("O `n_neighbors` do kNN", "The `n_neighbors` of kNN"), "certa": "hip", "fb": P("O k é escolhido por você, de preferência com validação.", "k is chosen by you, ideally with validation.")},
                  {"texto": P("O `n_estimators` (número de árvores) de uma floresta", "The `n_estimators` (number of trees) of a forest"), "certa": "hip", "fb": P("Quantas árvores plantar é decisão sua.", "How many trees to plant is your decision.")},
                  {"texto": P("A posição final dos centros depois de rodar o k-means", "The final position of the centres after running k-means"), "certa": "par", "fb": P("Os centros saem do fit. O número de centros, esse sim, é hiperparâmetro.", "The centres come out of fit. The number of centres, that one is a hyperparameter.")}]},
              [("Quem decidiu esse valor: você ou o fit?", "Who decided that value: you or fit?"), ("Se muda quando os dados mudam, é parâmetro. Se você escreve no construtor, é hiperparâmetro.", "If it changes when the data changes, it is a parameter. If you write it in the constructor, it is a hyperparameter."), ("Numa receita, o tempo de forno é escolha sua; o quanto o bolo cresce é resultado.", "In a recipe, the oven time is your choice; how much the cake rises is the result.")],
              ("Parâmetro sai do fit. Hiperparâmetro entra no construtor, e a validação ajuda a escolhê-lo.", "A parameter comes out of fit. A hyperparameter goes into the constructor, and validation helps choose it.")),
        numero(("A grade tem `max_depth` em [2, 4, 6, None], `n_estimators` em [10, 30] e `max_features` em [\"sqrt\", 0.5], com `cv=5`. Quantos treinos a busca faz na validação (sem contar o retreino final)?", "The grid has `max_depth` in [2, 4, 6, None], `n_estimators` in [10, 30] and `max_features` in [\"sqrt\", 0.5], with `cv=5`. How many fits does the search run in validation (not counting the final refit)?"), 80,
               [("Quantas combinações a grade tem?", "How many combinations does the grid have?"), ("Combinações = produto dos tamanhos das listas. Cada combinação treina uma vez por dobra.", "Combinations = product of the list sizes. Each combination trains once per fold."), ("Listas de 3 e 2 valores com cv=4 dão 3 × 2 × 4 = 24 treinos.", "Lists of 3 and 2 values with cv=4 give 3 × 2 × 4 = 24 fits.")],
               ("4 × 2 × 2 = 16 combinações, vezes 5 dobras = 80 treinos de floresta. Uma grade cresce rápido.", "4 × 2 × 2 = 16 combinations, times 5 folds = 80 forest fits. A grid grows fast."), tol=0,
               erros=[(16, "Essas são as combinações. Cada uma treina 5 vezes, uma por dobra.", "Those are the combinations. Each one trains 5 times, once per fold."), (40, "Você somou as listas (4 + 2 + 2). As combinações são o produto.", "You added the lists (4 + 2 + 2). The combinations are the product."), (81, "Isso conta o retreino final. A pergunta pede só os treinos da validação.", "That counts the final refit. The question asks only for the validation fits.")]),
        escolha(("A Nina testou 50 combinações e ficou com a que deu a maior nota **no conjunto de teste**: 0,93. Qual é o problema?", "Nina tried 50 combinations and kept the one with the highest score **on the test set**: 0.93. What is the problem?"), [
            op("O teste virou validação: 0,93 é a melhor de 50 sortes e engana", "The test set became validation: 0.93 is the best of 50 lucky draws and misleads", "Isso. Quem escolhe pelo teste não tem mais estimativa honesta. A busca usa validação cruzada no treino.", "Yes. Choosing by the test set leaves no honest estimate. The search uses cross-validation on the training data.", True),
            op("Nenhum: o teste é o dado mais confiável, então escolher por ele dá o modelo mais garantido", "None: the test set is the most reliable data, so choosing by it gives the safest model", "Ele é confiável justamente por não participar das escolhas. Usado 50 vezes, deixa de ser.", "It is reliable precisely because it takes no part in choices. Used 50 times, it no longer is."),
            op("50 combinações são poucas; com 500 o efeito do acaso some e o teste volta a ser válido", "50 combinations are too few; with 500 the effect of chance disappears and the test becomes valid again", "É o contrário: quanto mais combinações escolhidas pelo teste, mais otimista fica a melhor nota.", "It is the opposite: the more combinations chosen by the test set, the more optimistic the best score."),
            op("O erro foi não usar acurácia balanceada; com outra métrica, escolher pelo teste não teria problema", "The mistake was not using balanced accuracy; with another metric, choosing by the test set would be fine", "A métrica não muda nada aqui. O problema é quem escolhe, não o que se mede.", "The metric changes nothing here. The problem is who chooses, not what is measured.")],
            [("Se o teste ajudou a escolher, quem sobra para avaliar sem viés?", "If the test set helped choose, who is left to evaluate without bias?"), ("Escolha hiperparâmetros com validação cruzada no treino. O teste entra uma vez, no fim.", "Choose hyperparameters with cross-validation on the training data. The test set comes in once, at the end."), ("Jogar 50 dados e mostrar o maior número não diz quanto o dado costuma dar.", "Rolling 50 dice and showing the highest number says nothing about what a die usually gives.")],
            ("A busca de hiperparâmetros é feita na validação. O teste mede o escolhido, uma vez.", "The hyperparameter search happens on validation. The test set measures the chosen one, once.")),
    ], ("**Parâmetro**: o fit aprende. **Hiperparâmetro**: você escolhe, com validação cruzada. Grade = produto das listas × dobras.", "**Parameter**: fit learns it. **Hyperparameter**: you choose it, with cross-validation. Grid = product of the lists × folds.")),

    licao(("O pipeline fecha a porta do vazamento", "The pipeline shuts the leak"), 5, [
        ideia(("Preparo e modelo numa peça só", "Preparation and model in one piece"), [
            ("Um **Pipeline** encadeia passos: primeiro a escala, depois o modelo. Ele se comporta como um modelo só, com `fit` e `predict`.",
             "A **Pipeline** chains steps: first the scaler, then the model. It behaves like a single model, with `fit` and `predict`."),
            ("A vantagem: dentro da validação cruzada, a escala é ajustada **só no treino de cada dobra**. O vazamento do mundo anterior some sem você pensar nele.",
             "The upside: inside cross-validation, the scaler is fitted **only on each fold's training part**. The leak from the previous world disappears without you thinking about it.")],
            trecho=P('from sklearn.pipeline import Pipeline\n\npipe = Pipeline([("escala", StandardScaler()),\n                 ("knn", KNeighborsClassifier())])', 'from sklearn.pipeline import Pipeline\n\npipe = Pipeline([("scaler", StandardScaler()),\n                 ("knn", KNeighborsClassifier())])'),
            termo=(("Pipeline", "Pipeline"), ("Sequência de passos (preparo e modelo) tratada como um modelo só.", "A sequence of steps (preparation and model) treated as a single model."))),
        ideia(("Colunas diferentes, preparos diferentes", "Different columns, different preparation"), [
            ("Números pedem escala; categorias como “rio”, “mar” e “canal” pedem **one-hot** (uma coluna 0/1 para cada valor). O **ColumnTransformer** aplica cada preparo às suas colunas.",
             "Numbers need scaling; categories like “river”, “ocean” and “channel” need **one-hot** (a 0/1 column for each value). The **ColumnTransformer** applies each preparation to its own columns."),
            ("Na grade, o hiperparâmetro leva o nome do passo e **dois** sublinhados: `knn__n_neighbors`. E lembre: a melhor nota da busca é a melhor de várias, então é um pouco otimista. Para estimar de verdade, use o teste uma vez, ou outra validação cruzada por fora da busca (validação aninhada).",
             "In the grid, the hyperparameter takes the step's name and **two** underscores: `knn__n_neighbors`. And remember: the search's best score is the best of several, so it is a bit optimistic. To estimate for real, use the test set once, or another cross-validation outside the search (nested validation).")], quem="nina"),
    ], [
        banca(("Em cada caso, o preparo vazou informação da validação ou não?", "In each case, did the preparation leak information from validation or not?"),
              {"tipo": "classificar", "categorias": [{"id": "vazou", "texto": P("Vazou", "Leaked")}, {"id": "ok", "texto": P("Não vazou", "No leak")}], "itens": [
                  {"texto": P("Preencher os oxigênios faltantes com a média de **todas** as linhas e depois rodar a validação cruzada", "Fill the missing oxygen values with the mean of **all** rows and then run cross-validation"), "certa": "vazou", "fb": P("A média incluiu as dobras de validação.", "The mean included the validation folds.")},
                  {"texto": P("Colocar `SimpleImputer` e o modelo num Pipeline e passar o Pipeline para o `GridSearchCV`", "Put `SimpleImputer` and the model in a Pipeline and pass the Pipeline to `GridSearchCV`"), "certa": "ok", "fb": P("Em cada dobra, o preenchimento aprende só com o treino dela.", "In each fold, the filling learns only from its training part.")},
                  {"texto": P("Escolher as 5 colunas mais correlacionadas com o alvo usando todos os dados, e depois validar", "Pick the 5 columns most correlated with the target using all the data, then validate"), "certa": "vazou", "fb": P("A seleção olhou o alvo da validação. Esse vazamento costuma ser grande.", "The selection looked at the validation target. This leak is often large.")},
                  {"texto": P("Separar o teste primeiro e ajustar o `StandardScaler` só no treino", "Split off the test set first and fit `StandardScaler` on the training data only"), "certa": "ok", "fb": P("O teste nunca viu a escala ser ajustada.", "The test set never saw the scaler being fitted.")},
                  {"texto": P("Ajustar o `OneHotEncoder` e o `StandardScaler` dentro de um ColumnTransformer, no Pipeline", "Fit `OneHotEncoder` and `StandardScaler` inside a ColumnTransformer, in the Pipeline"), "certa": "ok", "fb": P("Tudo dentro do pipeline: cada dobra ajusta o próprio preparo.", "Everything inside the pipeline: each fold fits its own preparation.")}]},
              [("O passo que aprende com os dados viu as linhas de validação?", "Did the step that learns from the data see the validation rows?"), ("Dentro do pipeline: ajustado por dobra. Fora, antes da divisão: vazou.", "Inside the pipeline: fitted per fold. Outside, before splitting: leaked."), ("Calcular a nota de corte de um concurso usando as provas que ainda vão ser corrigidas é vazamento.", "Setting an exam's pass mark using papers that have not been graded yet is leakage.")],
              ("Todo passo que aprende com os dados vai para dentro do pipeline. Assim a validação cruzada fica honesta.", "Every step that learns from the data goes inside the pipeline. That keeps cross-validation honest."),
              previsao=(("Selecionar colunas pela correlação com o alvo, antes de validar, vaza?", "Does picking columns by their correlation with the target, before validating, leak?"), [("Não, porque não muda nenhuma linha", "No, because it changes no rows"), ("Sim, porque olhou o alvo da validação", "Yes, because it looked at the validation target"), ("Só se o modelo for uma floresta", "Only if the model is a forest")], 1,
                        ("Olhar o alvo para escolher colunas é decidir com a resposta da validação na mão.", "Looking at the target to pick columns means deciding with the validation answers in hand."))),
        escolha(("No pipeline, o passo da floresta se chama `\"floresta\"`. Como escrever `max_depth` na grade do `GridSearchCV`?", "In the pipeline, the forest step is named `\"forest\"`. How do you write `max_depth` in the `GridSearchCV` grid?"), [
            op("`\"floresta__max_depth\"`", "`\"forest__max_depth\"`", "Isso: nome do passo, dois sublinhados, nome do hiperparâmetro.", "Yes: step name, two underscores, hyperparameter name.", True),
            op("`\"max_depth\"`, igual a uma árvore solta", "`\"max_depth\"`, like a standalone tree", "O pipeline não sabe de qual passo é esse `max_depth`. Dá erro.", "The pipeline does not know which step that `max_depth` belongs to. It raises an error."),
            op("`\"floresta.max_depth\"`, como num atributo", "`\"forest.max_depth\"`, like an attribute", "O separador é `__`, dois sublinhados, não ponto.", "The separator is `__`, two underscores, not a dot."),
            op("`\"RandomForestClassifier__max_depth\"`", "`\"RandomForestClassifier__max_depth\"`", "Vale o nome que você deu ao passo, não o nome da classe.", "It is the name you gave the step that counts, not the class name.")],
            [("Como o pipeline sabe de qual passo é o hiperparâmetro?", "How does the pipeline know which step a hyperparameter belongs to?"), ("Formato: `passo__hiperparametro`, com dois sublinhados.", "Format: `step__hyperparameter`, with two underscores."), ("Com o passo `(\"svm\", SVC())`, o C fica `\"svm__C\"`.", "With the step `(\"svm\", SVC())`, C becomes `\"svm__C\"`.")],
            ("Na grade de um pipeline: nome do passo + `__` + hiperparâmetro.", "In a pipeline grid: step name + `__` + hyperparameter.")),
        escolha(("A busca testou 12 combinações e o `best_score_` deu 0,91. Esse número é uma estimativa honesta para parcelas novas?", "The search tried 12 combinations and `best_score_` came out at 0.91. Is that number an honest estimate for new plots?"), [
            op("É um pouco otimista: é a melhor de 12 notas. O teste, usado uma vez, estima melhor", "It is a bit optimistic: it is the best of 12 scores. The test set, used once, estimates better", "Isso. A melhor de várias tende a ter sorte a favor. Por isso existe o teste, ou a validação aninhada.", "Yes. The best of several tends to have luck on its side. That is why there is a test set, or nested validation.", True),
            op("É honesta, porque veio de validação cruzada e nenhuma dobra viu os próprios dados no treino", "It is honest, because it came from cross-validation and no fold saw its own data in training", "Cada nota é honesta, mas escolher a maior delas cria otimismo.", "Each score is honest, but picking the largest one creates optimism."),
            op("É pessimista, porque cada dobra treinou com menos dados do que o modelo final vai ter", "It is pessimistic, because each fold trained on less data than the final model will have", "Esse efeito existe, mas é pequeno. O otimismo de escolher a melhor de 12 pesa mais.", "That effect exists, but it is small. The optimism of picking the best of 12 weighs more."),
            op("Só seria honesta com uma grade maior, porque 12 combinações não cobrem o espaço", "It would only be honest with a bigger grid, because 12 combinations do not cover the space", "Grade maior aumenta o otimismo: mais chances de uma nota alta por acaso.", "A bigger grid increases optimism: more chances of a high score by luck.")],
            [("O que acontece quando você escolhe a maior de várias notas com ruído?", "What happens when you pick the largest of several noisy scores?"), ("A nota usada para escolher não serve para estimar. Estime com dados que não escolheram nada.", "The score used to choose is not good for estimating. Estimate with data that chose nothing."), ("O time que venceu o campeonato por pouco tende a ir pior no ano seguinte: parte da vitória foi sorte.", "The team that narrowly won the league tends to do worse next year: part of the win was luck.")],
            ("O `best_score_` escolhe; o teste (ou uma validação aninhada) estima.", "`best_score_` chooses; the test set (or nested validation) estimates.")),
    ], ("Escala, preenchimento e one-hot vão **dentro do Pipeline**. Na grade: `passo__hiperparametro`. O `best_score_` é otimista; quem estima é o teste.", "Scaling, filling and one-hot go **inside the Pipeline**. In the grid: `step__hyperparameter`. `best_score_` is optimistic; the test set is what estimates.")),

    licao(("GridSearchCV na prática", "GridSearchCV in practice"), 7, [
        ideia(("A busca em código", "The search in code"), [
            ("O `GridSearchCV` recebe o pipeline, a grade (um dicionário) e as dobras. Depois do `fit`, ele guarda `best_params_`, `best_score_` e todas as notas em `cv_results_`.",
             "`GridSearchCV` takes the pipeline, the grid (a dictionary) and the folds. After `fit`, it stores `best_params_`, `best_score_` and every score in `cv_results_`."),
            ("Ele mesmo retreina a melhor combinação no treino todo: `busca.predict(...)` já usa o modelo final.", "It retrains the best combination on all the training data itself: `search.predict(...)` already uses the final model.")],
            trecho=P('from sklearn.model_selection import GridSearchCV\n\ngrade = {"knn__n_neighbors": [1, 3, 5]}\nbusca = GridSearchCV(pipe, grade, cv=5)\nbusca.fit(X, y)\nbusca.best_params_', 'from sklearn.model_selection import GridSearchCV\n\ngrid = {"knn__n_neighbors": [1, 3, 5]}\nsearch = GridSearchCV(pipe, grid, cv=5)\nsearch.fit(X, y)\nsearch.best_params_')),
        ideia(("O ColumnTransformer em código", "The ColumnTransformer in code"), [
            ("Cada item é `(nome, preparo, colunas)`. As colunas são nomes de uma tabela do pandas.", "Each item is `(name, preparation, columns)`. The columns are names in a pandas table."),
            ("`OneHotEncoder(handle_unknown=\"ignore\")` não quebra se aparecer, na validação, uma categoria que o treino não viu.", "`OneHotEncoder(handle_unknown=\"ignore\")` does not break if a category the training data never saw shows up in validation.")], quem="tavares",
            trecho=P('preparo = ColumnTransformer([\n    ("num", StandardScaler(), ["salinidade"]),\n    ("cat", OneHotEncoder(handle_unknown="ignore"), ["zona"]),\n])', 'prep = ColumnTransformer([\n    ("num", StandardScaler(), ["salinity"]),\n    ("cat", OneHotEncoder(handle_unknown="ignore"), ["zone"]),\n])')),
    ], [
        codigo(("Busque o melhor k de um kNN com escala, dentro de um pipeline. Complete o nome do hiperparâmetro na grade e o `fit` da busca.", "Search for the best k of a kNN with scaling, inside a pipeline. Fill in the hyperparameter name in the grid and the search's `fit`."),
               '''import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import GridSearchCV

rng = np.random.default_rng(20)
# 150 amostras de água: temperatura (°C), luz (lux) e nitrato (mg/L); alga = 1 se houve proliferação || 150 water samples: temperature (°C), light (lux) and nitrate (mg/L); algae = 1 if there was a bloom
temperatura = rng.normal(27, 2, 150)
luz = rng.normal(20000, 6000, 150)
nitrato = rng.normal(1.0, 0.4, 150)
alga = ((temperatura - 27) / 2 + (nitrato - 1) / 0.4 + rng.normal(0, 0.8, 150) > 0.3).astype(int)
X = np.column_stack([temperatura, luz, nitrato])

pipe = Pipeline([("escala", StandardScaler()), ("knn", KNeighborsClassifier())])
grade = {"___": [1, 3, 5, 9, 15]}
busca = GridSearchCV(pipe, grade, cv=5)
busca.___(X, alga)
print("«melhor|best»:", busca.best_params_, "| «nota|score»:", round(busca.best_score_, 3))

plotar([1, 3, 5, 9, 15], busca.cv_results_["mean_test_score"], tipo="linha", tinta="indigo", nome="«validação cruzada|cross-validation»")''',
               '''import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import GridSearchCV

rng = np.random.default_rng(20)
# 150 amostras de água: temperatura (°C), luz (lux) e nitrato (mg/L); alga = 1 se houve proliferação || 150 water samples: temperature (°C), light (lux) and nitrate (mg/L); algae = 1 if there was a bloom
temperatura = rng.normal(27, 2, 150)
luz = rng.normal(20000, 6000, 150)
nitrato = rng.normal(1.0, 0.4, 150)
alga = ((temperatura - 27) / 2 + (nitrato - 1) / 0.4 + rng.normal(0, 0.8, 150) > 0.3).astype(int)
X = np.column_stack([temperatura, luz, nitrato])

pipe = Pipeline([("escala", StandardScaler()), ("knn", KNeighborsClassifier())])
grade = {"knn__n_neighbors": [1, 3, 5, 9, 15]}
busca = GridSearchCV(pipe, grade, cv=5)
busca.fit(X, alga)
print("«melhor|best»:", busca.best_params_, "| «nota|score»:", round(busca.best_score_, 3))

plotar([1, 3, 5, 9, 15], busca.cv_results_["mean_test_score"], tipo="linha", tinta="indigo", nome="«validação cruzada|cross-validation»")''',
               [('"knn__n_neighbors" in grade', "Na grade, o nome é o passo + dois sublinhados + o hiperparâmetro: `\"knn__n_neighbors\"`.", "In the grid, the name is step + two underscores + hyperparameter: `\"knn__n_neighbors\"`."),
                ('hasattr(busca, "best_params_")', "A busca só tem resultado depois do `busca.fit(X, alga)`.", "The search only has results after `search.fit(X, algae)`."),
                ('busca.best_params_ == {"knn__n_neighbors": 9}', "O melhor k deveria ser 9. Não mude os dados nem a lista de valores.", "The best k should be 9. Do not change the data or the list of values."),
                ('len(_camadas) == 1', "Mantenha o `plotar` do fim.", "Keep the `plot` at the end.")],
               [("Como o pipeline chamou o passo do kNN?", "What did the pipeline call the kNN step?"), ("O nome na grade é `passo__hiperparametro`. O ritual da busca é o mesmo de um modelo: `fit`.", "The grid name is `step__hyperparameter`. The search ritual is the same as for a model: `fit`."), ("Com o passo `(\"arvore\", DecisionTreeClassifier())`, a grade seria `{\"arvore__max_depth\": [2, 4]}` e depois `busca.fit(X, y)`.", "With the step `(\"tree\", DecisionTreeClassifier())`, the grid would be `{\"tree__max_depth\": [2, 4]}` and then `search.fit(X, y)`.")],
               ("k = 9 com 0,87 de acurácia na validação cruzada. Sem a escala, a luz (na casa dos milhares) dominaria a distância, e o melhor kNN ficaria em 0,70, igual à baseline.", "k = 9 with 0.87 cross-validated accuracy. Without the scaler, light (in the thousands) would dominate the distance, and the best kNN would sit at 0.70, the same as the baseline."),
               pacotes=["sklearn"], pecas=['"knn__n_neighbors"', '"n_neighbors"', "fit", "predict"], painel={"eixos": {"x": P("k (vizinhos)", "k (neighbours)"), "y": P("acurácia média", "mean accuracy")}}),
        codigo(("A tabela tem números e uma coluna de categoria, a zona. Complete o ColumnTransformer: one-hot para a zona.", "The table has numbers and a category column, the zone. Complete the ColumnTransformer: one-hot for the zone."),
               '''import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

rng = np.random.default_rng(31)
zona = rng.choice(["rio", "mar", "canal"], 160)
salinidade = np.where(zona == "rio", rng.normal(12, 4, 160), np.where(zona == "mar", rng.normal(32, 3, 160), rng.normal(22, 4, 160)))
temperatura = rng.normal(27, 2, 160)
risco = 0.25 * (salinidade - 22) + 1.2 * (zona == "canal") + 0.4 * (temperatura - 27) + rng.normal(0, 1, 160)
dados = pd.DataFrame({"salinidade": salinidade, "temperatura": temperatura, "zona": zona, "estressado": (risco > 0.5).astype(int)})

X = dados[["salinidade", "temperatura", "zona"]]
y = dados["estressado"]
preparo = ColumnTransformer([
    ("num", StandardScaler(), ["salinidade", "temperatura"]),
    ("cat", ___(handle_unknown="ignore"), [___]),
])
pipe = Pipeline([("preparo", preparo), ("modelo", LogisticRegression(max_iter=1000))])
notas = cross_val_score(pipe, X, y, cv=5)
print("«acurácia média|mean accuracy»:", round(notas.mean(), 3))''',
               '''import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

rng = np.random.default_rng(31)
zona = rng.choice(["rio", "mar", "canal"], 160)
salinidade = np.where(zona == "rio", rng.normal(12, 4, 160), np.where(zona == "mar", rng.normal(32, 3, 160), rng.normal(22, 4, 160)))
temperatura = rng.normal(27, 2, 160)
risco = 0.25 * (salinidade - 22) + 1.2 * (zona == "canal") + 0.4 * (temperatura - 27) + rng.normal(0, 1, 160)
dados = pd.DataFrame({"salinidade": salinidade, "temperatura": temperatura, "zona": zona, "estressado": (risco > 0.5).astype(int)})

X = dados[["salinidade", "temperatura", "zona"]]
y = dados["estressado"]
preparo = ColumnTransformer([
    ("num", StandardScaler(), ["salinidade", "temperatura"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["zona"]),
])
pipe = Pipeline([("preparo", preparo), ("modelo", LogisticRegression(max_iter=1000))])
notas = cross_val_score(pipe, X, y, cv=5)
print("«acurácia média|mean accuracy»:", round(notas.mean(), 3))''',
               [('_usa(_codigo, "OneHotEncoder") and "OneHotEncoder(" in _codigo.split("cat")[1]', "A zona é categoria: use `OneHotEncoder(handle_unknown=\"ignore\")` no passo \"cat\".", "The zone is a category: use `OneHotEncoder(handle_unknown=\"ignore\")` in the \"cat\" step."),
                ('_perto(notas.mean(), 0.9062)', "A coluna do one-hot é a `\"zona\"`, entre colchetes: `[\"zona\"]`.", "The one-hot column is `\"zone\"`, in brackets: `[\"zone\"]`."),
                ('"0.906" in _saida', "Mantenha o `print` do fim.", "Keep the `print` at the end.")],
               [("Qual preparo transforma “rio”, “mar” e “canal” em colunas 0/1?", "Which preparation turns “river”, “ocean” and “channel” into 0/1 columns?"), ("O item do ColumnTransformer é `(nome, preparo, lista_de_colunas)`.", "A ColumnTransformer item is `(name, preparation, list_of_columns)`."), ("Para uma coluna de cor: `(\"cat\", OneHotEncoder(handle_unknown=\"ignore\"), [\"cor\"])`.", "For a colour column: `(\"cat\", OneHotEncoder(handle_unknown=\"ignore\"), [\"colour\"])`.")],
               ("0,91 de acurácia média, com a escala e o one-hot ajustados dentro de cada dobra. Sem a zona, o mesmo modelo fica em 0,89: o canal pesa no estresse do mangue.", "0.91 mean accuracy, with scaling and one-hot fitted inside each fold. Without the zone, the same model gets 0.89: the channel weighs on mangrove stress."),
               pacotes=["sklearn"], pecas=["OneHotEncoder", '"zona"', "StandardScaler", '"salinidade"'], semPrancha=True),
        escolha(("Por que usar `handle_unknown=\"ignore\"` no `OneHotEncoder`, dentro da validação cruzada?", "Why use `handle_unknown=\"ignore\"` in `OneHotEncoder`, inside cross-validation?"), [
            op("Uma zona rara pode faltar no treino de uma dobra e aparecer na validação", "A rare zone may be missing from a fold's training part and show up in validation", "Isso. Sem o ignore, o encoder dá erro ao ver uma categoria nova. Com ele, a linha ganha zeros nas colunas de zona.", "Yes. Without ignore, the encoder raises an error on a new category. With it, the row gets zeros in the zone columns.", True),
            op("Para o encoder ignorar a coluna de zona quando ela atrapalha a acurácia do modelo", "So the encoder skips the zone column whenever it hurts the model's accuracy", "O encoder não olha a acurácia. Ele só decide o que fazer com categorias desconhecidas.", "The encoder does not look at accuracy. It only decides what to do with unknown categories."),
            op("Para evitar vazamento, já que sem ele o encoder aprende as categorias do teste também", "To avoid leakage, since without it the encoder also learns the test set's categories", "Dentro do pipeline, o encoder já aprende só com o treino. O ignore trata do que ele não viu.", "Inside the pipeline, the encoder already learns from training only. Ignore handles what it never saw."),
            op("Porque sem ele o one-hot cria colunas demais e a regressão logística não converge", "Because without it one-hot creates too many columns and logistic regression does not converge", "O número de colunas é o mesmo. A opção só muda o que acontece com valores novos.", "The number of columns is the same. The option only changes what happens with new values.")],
            [("O que o encoder viu no treino de uma dobra pode não ser tudo o que existe.", "What the encoder saw in one fold's training part may not be everything that exists."), ("`handle_unknown` trata categorias que não estavam no `fit`.", "`handle_unknown` deals with categories that were not in `fit`."), ("Um formulário com lista de cidades: se chega uma cidade nova, ou ele trava, ou marca “outra”.", "A form with a list of cities: if a new city arrives, it either crashes or marks “other”.")],
            ("O pipeline ajusta o encoder por dobra; `handle_unknown=\"ignore\"` evita erro com categorias que o treino da dobra não viu.", "The pipeline fits the encoder per fold; `handle_unknown=\"ignore\"` avoids errors with categories the fold's training part never saw.")),
    ], ("`GridSearchCV(pipe, grade, cv=...)` + `fit` + `best_params_`. `ColumnTransformer` aplica escala aos números e one-hot às categorias, dentro do pipeline.", "`GridSearchCV(pipe, grid, cv=...)` + `fit` + `best_params_`. `ColumnTransformer` scales the numbers and one-hot encodes the categories, inside the pipeline.")),
]

DESAFIO = licao(("A floresta no pipeline", "The forest in the pipeline"), 9, [
    ideia(("Parcelas estressadas", "Stressed plots"), [
        ("Quero saber quais parcelas do mangue estão **estressadas**, pela salinidade, temperatura, oxigênio, turbidez e zona. O arquivo tem 180 parcelas (inventadas) e alguns oxigênios faltando: o sensor falhou.",
         "I want to know which mangrove plots are **stressed**, from salinity, temperature, oxygen, turbidity and zone. The file has 180 plots (made up) and some missing oxygen readings: the sensor failed."),
        ("Monte tudo num pipeline só: preencher faltantes, escalar, one-hot e uma floresta de 30 árvores. Ajuste a floresta com uma grade pequena no treino, e use o teste uma vez, no fim.",
         "Build it all into one pipeline: fill missing values, scale, one-hot and a 30-tree forest. Tune the forest with a small grid on the training data, and use the test set once, at the end.")], quem="tavares"),
], [
    codigo(("Complete a grade (o `max_depth` da floresta) e o `fit` da busca com os dados de treino. O teste aparece só na última conta.", "Complete the grid (the forest's `max_depth`) and the search's `fit` with the training data. The test set only shows up in the last calculation."),
           '''import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.ensemble import RandomForestClassifier

dados = pd.read_csv("parcelas.csv")
X = dados.drop(columns="estressado")
y = dados["estressado"]
x_treino, x_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)

numericas = ["salinidade", "temperatura", "oxigenio", "turbidez"]
preparo = ColumnTransformer([
    ("num", Pipeline([("preencher", SimpleImputer(strategy="median")), ("escala", StandardScaler())]), numericas),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["zona"]),
])
pipe = Pipeline([("preparo", preparo), ("floresta", RandomForestClassifier(n_estimators=30, random_state=0))])

grade = {___: [3, 6, None], "floresta__min_samples_leaf": [1, 5]}
busca = GridSearchCV(pipe, grade, cv=4)
busca.fit(___, ___)
print("«melhor combinação|best combination»:", busca.best_params_)
print("«validação cruzada|cross-validation»:", round(busca.best_score_, 3))

# o teste, uma vez só || the test set, once only
nota_teste = busca.score(x_teste, y_teste)
print("«teste|test»:", round(nota_teste, 3))

rotulos = [f"{p['floresta__max_depth']}/{p['floresta__min_samples_leaf']}" for p in busca.cv_results_["params"]]
plotar(rotulos, busca.cv_results_["mean_test_score"], tipo="barras", tinta="kraft")''',
           '''import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.ensemble import RandomForestClassifier

dados = pd.read_csv("parcelas.csv")
X = dados.drop(columns="estressado")
y = dados["estressado"]
x_treino, x_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)

numericas = ["salinidade", "temperatura", "oxigenio", "turbidez"]
preparo = ColumnTransformer([
    ("num", Pipeline([("preencher", SimpleImputer(strategy="median")), ("escala", StandardScaler())]), numericas),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["zona"]),
])
pipe = Pipeline([("preparo", preparo), ("floresta", RandomForestClassifier(n_estimators=30, random_state=0))])

grade = {"floresta__max_depth": [3, 6, None], "floresta__min_samples_leaf": [1, 5]}
busca = GridSearchCV(pipe, grade, cv=4)
busca.fit(x_treino, y_treino)
print("«melhor combinação|best combination»:", busca.best_params_)
print("«validação cruzada|cross-validation»:", round(busca.best_score_, 3))

# o teste, uma vez só || the test set, once only
nota_teste = busca.score(x_teste, y_teste)
print("«teste|test»:", round(nota_teste, 3))

rotulos = [f"{p['floresta__max_depth']}/{p['floresta__min_samples_leaf']}" for p in busca.cv_results_["params"]]
plotar(rotulos, busca.cv_results_["mean_test_score"], tipo="barras", tinta="kraft")''',
           [('"floresta__max_depth" in grade', "Na grade, o `max_depth` da floresta se escreve `\"floresta__max_depth\"`.", "In the grid, the forest's `max_depth` is written `\"forest__max_depth\"`."),
            ('_codigo.count("x_teste") == 2', "O teste aparece só no `train_test_split` e no `busca.score` do fim. A busca usa `x_treino` e `y_treino`.", "The test set appears only in `train_test_split` and in the final `search.score`. The search uses `X_train` and `y_train`."),
            ('_perto(busca.best_score_, 0.844)', "A busca deveria ser ajustada com `busca.fit(x_treino, y_treino)`.", "The search should be fitted with `search.fit(X_train, y_train)`."),
            ('busca.best_params_ == {"floresta__max_depth": 3, "floresta__min_samples_leaf": 1}', "A melhor combinação deveria ser profundidade 3 e folha mínima 1. Não mude a grade.", "The best combination should be depth 3 and minimum leaf 1. Do not change the grid."),
            ('_perto(nota_teste, 0.8)', "Mantenha a conta do teste no fim, com `busca.score(x_teste, y_teste)`.", "Keep the test calculation at the end, with `search.score(X_test, y_test)`.")],
           [("Qual é o nome do passo da floresta no pipeline?", "What is the forest step called in the pipeline?"), ("Grade: `\"passo__hiperparametro\"`. A busca aprende só com o treino.", "Grid: `\"step__hyperparameter\"`. The search learns from the training data only."), ("Num pipeline com o passo `\"svm\"`: `{\"svm__C\": [0.1, 1]}` e `busca.fit(x_treino, y_treino)`.", "In a pipeline with the step `\"svm\"`: `{\"svm__C\": [0.1, 1]}` and `search.fit(X_train, y_train)`.")],
           ("A floresta rasa (profundidade 3) ganhou, com 0,84 na validação cruzada. No teste, usado uma vez, deu 0,80. A baseline fica em 0,53.", "The shallow forest (depth 3) won, with 0.84 in cross-validation. On the test set, used once, it scored 0.80. The baseline is 0.53."),
           pacotes=["sklearn"], arquivos=PARCELAS, pecas=['"floresta__max_depth"', '"max_depth"', "x_treino", "y_treino", "x_teste"], painel={"eixos": {"x": P("profundidade / folha mínima", "depth / min leaf"), "y": P("acurácia média nas dobras", "mean fold accuracy")}}),
    escolha(("A busca deu 0,84 na validação cruzada e o teste deu 0,80. Que número vai para o relatório como desempenho esperado?", "The search scored 0.84 in cross-validation and the test set gave 0.80. Which number goes in the report as the expected performance?"), [
        op("0,80, do teste: o 0,84 foi o melhor de 6 e ajudou a escolher", "0.80, from the test set: 0.84 was the best of 6 and helped choose", "Isso. A nota que escolheu é otimista; o teste, intocado até agora, é a estimativa honesta.", "Yes. The score that chose is optimistic; the test set, untouched until now, is the honest estimate.", True),
        op("0,84, da validação cruzada, porque veio de 4 dobras e o teste é uma divisão só", "0.84, from cross-validation, because it came from 4 folds and the test set is a single split", "As dobras dão estabilidade, mas a nota foi a maior de 6, escolhida por ser a maior.", "The folds give stability, but the score was the largest of 6, picked for being the largest."),
        op("A média dos dois, 0,82, que equilibra a validação cruzada com o teste final", "The average of both, 0.82, which balances cross-validation with the final test", "Misturar uma nota otimista com a honesta só esconde o otimismo.", "Mixing an optimistic score with the honest one only hides the optimism."),
        op("Nenhum: refaço a busca com mais combinações até o teste também chegar a 0,84", "Neither: I redo the search with more combinations until the test set also reaches 0.84", "Isso é escolher pelo teste. Depois disso, nenhum número sobra honesto.", "That is choosing by the test set. After that, no honest number is left.")],
        [("Qual das duas notas participou da escolha?", "Which of the two scores took part in the choice?"), ("Quem escolhe não estima. O teste, usado uma vez, estima.", "Whatever chooses does not estimate. The test set, used once, estimates."), ("Num concurso de fotos, a nota do júri que escolheu a vencedora não diz como o público vai reagir.", "In a photo contest, the score from the jury that picked the winner does not say how the public will react.")],
        ("Relate o teste como desempenho esperado, com a baseline ao lado. O `best_score_` fica como nota da escolha.", "Report the test score as the expected performance, with the baseline beside it. `best_score_` stays as the score of the choice.")),
    escolha(("Por que o `SimpleImputer` está **dentro** do pipeline, e não aplicado antes no arquivo inteiro?", "Why is `SimpleImputer` **inside** the pipeline, rather than applied to the whole file beforehand?"), [
        op("Assim a mediana vem só do treino de cada dobra, sem espiar a validação", "That way the median comes only from each fold's training part, without peeking at validation", "Isso. Fora do pipeline, a mediana teria visto as dobras de validação e o teste.", "Yes. Outside the pipeline, the median would have seen the validation folds and the test set.", True),
        op("Porque a floresta não aceita valores faltantes, e só dentro do pipeline o preenchimento funciona", "Because the forest does not accept missing values, and filling only works inside the pipeline", "Preencher funciona fora também. O motivo de colocar dentro é não vazar.", "Filling works outside too. The reason to put it inside is to avoid leakage."),
        op("Para o GridSearchCV poder testar a mediana e a média como se fossem hiperparâmetros da floresta", "So GridSearchCV can try the median and the mean as if they were hyperparameters of the forest", "Até daria para buscar a estratégia, mas não é o motivo principal, e ela não é da floresta.", "You could search the strategy, but that is not the main reason, and it does not belong to the forest."),
        op("Porque fora do pipeline o preenchimento apagaria as linhas que têm oxigênio faltando", "Because outside the pipeline the filling would delete the rows with missing oxygen", "O `SimpleImputer` preenche, não apaga, dentro ou fora do pipeline.", "`SimpleImputer` fills, it does not delete, inside or outside the pipeline.")],
        [("De onde vem a mediana usada para preencher?", "Where does the median used for filling come from?"), ("Tudo que aprende com os dados fica dentro do pipeline, para ser ajustado por dobra.", "Anything that learns from the data stays inside the pipeline, to be fitted per fold."), ("É o mesmo caso da escala: ajustar a escala no arquivo todo também vazaria.", "It is the same as with scaling: fitting the scaler on the whole file would leak too.")],
        ("Preenchimento aprende com os dados (a mediana), então vai para dentro do pipeline, como a escala.", "Filling learns from the data (the median), so it goes inside the pipeline, like scaling.")),
], ("Pipeline completo: **preencher, escalar, one-hot e modelo** numa peça só. A grade ajusta no treino; o teste é usado uma vez e é ele que vai para o relatório.", "A complete pipeline: **fill, scale, one-hot and model** in one piece. The grid tunes on the training data; the test set is used once and it is what goes in the report."))
DESAFIO["entrega"] = P("O pipeline das parcelas está pronto: preenche, escala, codifica a zona e roda uma floresta rasa. Relatório: 0,80 no teste, contra 0,53 da baseline.", "The plots pipeline is ready: it fills, scales, encodes the zone and runs a shallow forest. Report: 0.80 on the test set, against a 0.53 baseline.")
