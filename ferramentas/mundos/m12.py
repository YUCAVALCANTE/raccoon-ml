"""Mundo 12 · Validation: validação cruzada (k-fold, estratificada, por grupo) e seleção de modelos sem tocar no teste."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"notas": "scores", "desvio": "spread", "caranguejo": "crab", "perfil": "profile", "muda": "molt", "grupo": "group",
           "salinidade": "salinity", "turbidez": "turbidity", "oxigenio": "oxygen", "contaminado": "contaminated", "risco": "risk",
           "dobras": "folds", "medias": "means", "escolhido": "chosen", "floresta": "forest"})

MUNDO = {"numero": "12", "nome": "Validation", "lugar": "m12", "ato": 3,
         "titulo": P("Dobras honestas", "Honest folds"),
         "abertura": P("Uma divisão só pode dar sorte. Com várias dobras, você vê a média e o quanto o resultado balança, e escolhe sem espiar o teste.", "A single split can get lucky. With several folds, you see the mean and how much the result wobbles, and you choose without peeking at the test set."),
         "competencia": P("Validar com dobras (k-fold, estratificada, por grupo) e escolher modelos sem tocar no teste", "Validate with folds (k-fold, stratified, grouped) and select models without touching the test set")}

LICOES = [
    licao(("Uma divisão só é sorte", "One split is luck"), 4, [
        ideia(("A nota que mudou sozinha", "The score that changed by itself"), [
            ("Separei 20% das folhas para validar e minha árvore deu 0,92! Aí troquei a semente do sorteio e deu 0,81. O modelo é o mesmo!",
             "I held out 20% of the leaves for validation and my tree scored 0.92! Then I changed the random seed and it scored 0.81. Same model!"),
            ("Com poucos dados, a nota depende muito de **quais** exemplos caíram na validação. Uma divisão só é uma amostra de um.",
             "With little data, the score depends a lot on **which** examples landed in validation. One split is a sample of one.")], quem="nina"),
        ideia(("Validação cruzada", "Cross-validation"), [
            ("Na **validação cruzada** com k dobras, os dados de treino viram k partes. Cada parte serve de validação uma vez, com o modelo treinado nas outras k − 1. Saem k notas.",
             "In **k-fold cross-validation**, the training data is cut into k parts. Each part serves as validation once, with the model trained on the other k − 1. You get k scores."),
            ("Olho a **média** (quanto o modelo acerta) e o **desvio** (quanto a nota balança). O teste fica guardado fora disso tudo.",
             "I look at the **mean** (how well the model does) and the **spread** (how much the score wobbles). The test set stays locked away from all of this.")],
            termo=(("Dobra", "Fold"), ("Cada uma das k partes da validação cruzada. Em inglês, fold.", "Each of the k parts in cross-validation."))),
    ], [
        banca(("Ponha em ordem os passos de uma comparação honesta com validação cruzada.", "Put the steps of an honest comparison with cross-validation in order."),
              {"tipo": "ordenar", "cartoes": [
                  {"texto": P("Separar o conjunto de teste e guardá-lo", "Split off the test set and lock it away"), "fb": P("Primeiro de tudo: o teste não participa de nenhuma escolha.", "First of all: the test set takes part in no decision.")},
                  {"texto": P("Dividir o treino em 5 dobras", "Cut the training data into 5 folds"), "fb": P("As dobras saem só do treino.", "The folds come only from the training data.")},
                  {"texto": P("Para cada dobra, treinar nas outras 4 e avaliar nela", "For each fold, train on the other 4 and score on it"), "fb": P("Cada exemplo de treino vira validação exatamente uma vez.", "Each training example becomes validation exactly once.")},
                  {"texto": P("Comparar os modelos pela média e pelo desvio das notas", "Compare the models by the mean and spread of the scores"), "fb": P("Média diz quanto acerta; desvio diz quanto a nota muda de dobra para dobra. Como as dobras são as mesmas, compare também dobra a dobra.", "The mean says how well it does; the spread says how much the score changes from fold to fold. Since the folds are the same, compare fold by fold too.")},
                  {"texto": P("Treinar o escolhido no treino todo e avaliar no teste, uma vez", "Train the chosen one on all the training data and score it on the test set, once"), "fb": P("O teste confirma a escolha. Não serve para escolher de novo.", "The test confirms the choice. It is not for choosing again.")}]},
              [("O que precisa estar separado antes de qualquer conta?", "What must be set aside before any calculation?"), ("Teste guardado, dobras no treino, comparação pelas notas das dobras, teste no fim.", "Test locked away, folds on the training data, compare by fold scores, test at the end."), ("Numa prova: estudar com listas de exercícios (dobras), e só no dia fazer a prova de verdade (teste).", "For an exam: practise with exercise sheets (folds), and only on the day take the real exam (test).")],
              ("Teste à parte, dobras no treino, escolha pela média das dobras, teste uma vez no fim.", "Test aside, folds on the training data, choose by the fold mean, test once at the end."),
              previsao=(("Em que momento o conjunto de teste entra na história?", "When does the test set come into the story?"), [("Logo no começo, para escolher o modelo", "Right at the start, to choose the model"), ("Só no fim, uma vez, depois da escolha", "Only at the end, once, after the choice"), ("Em cada dobra, junto com a validação", "In every fold, alongside validation")], 1,
                        ("O teste é a prova final: entra uma vez, depois que tudo foi escolhido.", "The test set is the final exam: it comes in once, after everything has been chosen."))),
        numero(("A floresta tirou 0,80, 0,84, 0,78, 0,86 e 0,82 nas 5 dobras. Qual é a **nota média** da validação cruzada?", "The forest scored 0.80, 0.84, 0.78, 0.86 and 0.82 on the 5 folds. What is the cross-validation **mean score**?"), 0.82,
               [("Uma nota resume as cinco. Qual conta?", "One score sums up all five. Which calculation?"), ("Some as cinco notas e divida por 5.", "Add the five scores and divide by 5."), ("Notas 0,70, 0,75 e 0,80 têm média 0,75.", "Scores 0.70, 0.75 and 0.80 have a mean of 0.75.")],
               ("4,10 / 5 = 0,82. E as notas vão de 0,78 a 0,86: esse balanço também entra no relatório.", "4.10 / 5 = 0.82. And the scores range from 0.78 to 0.86: that wobble goes in the report too."), tol=0.001,
               erros=[(0.86, "Essa é a melhor dobra. Escolher a melhor dobra é se enganar: use a média.", "That is the best fold. Picking the best fold is fooling yourself: use the mean."), (4.1, "Essa é a soma. Divida pelas 5 dobras.", "That is the sum. Divide by the 5 folds."), (82, "Certo em porcentagem. Aqui escreva como fração: 0,82.", "Right as a percentage. Here write it as a fraction: 0.82.")]),
        escolha(("Na validação cruzada, a floresta deu 0,86 ± 0,08 e a árvore deu 0,85 ± 0,01. O que dá para concluir?", "In cross-validation, the forest scored 0.86 ± 0.08 and the tree 0.85 ± 0.01. What can you conclude?"), [
            op("Empatam: com esse balanço, quem ganha muda de uma dobra para outra", "A tie: with that wobble, the winner changes from fold to fold", "Isso. A árvore fica perto de 0,85 e a floresta balança 0,08: ela ganha em umas dobras e perde em outras.", "Yes. The tree stays near 0.85 and the forest wobbles by 0.08: it wins on some folds and loses on others.", True),
            op("A floresta é melhor, porque a média dela é maior que a da árvore", "The forest is better, because its mean is higher than the tree's", "Maior por 0,01, com notas balançando 0,08. Isso não separa os dois.", "Higher by 0.01, with scores wobbling by 0.08. That does not separate the two."),
            op("A árvore é melhor, porque desvio pequeno garante uma nota maior no teste", "The tree is better, because a small spread guarantees a higher test score", "Desvio pequeno indica estabilidade, não uma nota maior. Não há garantia assim.", "A small spread signals stability, not a higher score. There is no such guarantee."),
            op("Nenhuma serve: desvio de 0,08 prova que a floresta está com overfitting", "Neither works: a spread of 0.08 proves the forest is overfitting", "Desvio mostra instabilidade entre dobras, não overfitting por si só. E nem todo problema é overfitting.", "Spread shows instability across folds, not overfitting on its own. And not every problem is overfitting.")],
            [("Imagine as 5 dobras lado a lado. A floresta ganharia em todas?", "Picture the 5 folds side by side. Would the forest win all of them?"), ("Compare dobra a dobra. Se quem ganha muda de uma dobra para outra, não dá para apontar um vencedor.", "Compare fold by fold. If the winner changes from fold to fold, you cannot name one."), ("Dois corredores correm as mesmas 5 provas. Se cada um vence algumas, a média 0,1 s menor não separa os dois.", "Two runners run the same 5 races. If each wins some, a mean 0.1 s lower does not separate them.")],
            ("Compare dobra a dobra, com as mesmas dobras. Se quem ganha muda, trate como empate e prefira o modelo mais simples ou mais estável. E uma diferença pequena que se repete em todas as dobras é um sinal, mesmo menor que o desvio.", "Compare fold by fold, on the same folds. If the winner changes, treat it as a tie and prefer the simpler or more stable model. And a small gap that repeats on every fold is a signal, even if it is smaller than the spread.")),
    ], ("**Validação cruzada**: k dobras, cada uma valida uma vez. Relate **média e desvio** e compare os modelos **dobra a dobra**: se quem ganha muda de uma dobra para outra, trate como empate.", "**Cross-validation**: k folds, each one validates once. Report the **mean and the spread** and compare models **fold by fold**: if the winner changes from fold to fold, treat it as a tie.")),

    licao(("Dobras que respeitam os dados", "Folds that respect the data"), 5, [
        ideia(("Estratificada e por grupo", "Stratified and grouped"), [
            ("Se só 5% das conchas são doentes, uma dobra sorteada pode ficar sem nenhuma. A divisão **estratificada** (`StratifiedKFold`) mantém a mesma proporção de cada classe em toda dobra.",
             "If only 5% of the shells are sick, a randomly drawn fold may end up with none. A **stratified** split (`StratifiedKFold`) keeps the same share of each class in every fold."),
            ("Quando várias linhas vêm da **mesma fonte** (o mesmo caranguejo medido 4 vezes, a mesma árvore com 10 folhas), elas precisam ficar na mesma dobra. É o `GroupKFold`. Senão, o modelo reconhece o indivíduo em vez de aprender o padrão.",
             "When several rows come from the **same source** (the same crab measured 4 times, the same tree with 10 leaves), they must stay in the same fold. That is `GroupKFold`. Otherwise, the model recognises the individual instead of learning the pattern.")],
            termo=(("Grupo", "Group"), ("A fonte comum de várias linhas: o indivíduo, o local, o dia. Validar por grupo imita prever para fontes novas.", "The shared source of several rows: the individual, the site, the day. Grouped validation mimics predicting for new sources."))),
        ideia(("Vazamento pelo pré-processamento", "Leakage through preprocessing"), [
            ("Padronizar (tirar a média, dividir pelo desvio) usando **todos** os dados, antes das dobras, deixa a validação ver números que vieram dela mesma. É vazamento, discreto, mas é.",
             "Standardising (subtract the mean, divide by the spread) using **all** the data, before the folds, lets validation see numbers that came from itself. It is leakage, subtle, but real."),
            ("Regra: tudo o que **aprende com os dados** (escala, preenchimento de faltantes, seleção de colunas) é ajustado dentro de cada dobra, só no treino dela. No próximo mundo, o pipeline faz isso por você.",
             "Rule: anything that **learns from the data** (scaling, filling missing values, choosing columns) is fitted inside each fold, on its training part only. In the next world, the pipeline does it for you.")], quem="tavares"),
    ], [
        banca(("Para cada pedido da estação, qual divisão em dobras é a certa?", "For each station request, which way of splitting into folds is right?"),
              {"tipo": "classificar", "categorias": [{"id": "kf", "texto": P("KFold simples", "Plain KFold")}, {"id": "st", "texto": P("Estratificada", "Stratified")}, {"id": "gr", "texto": P("Por grupo", "Grouped")}], "itens": [
                  {"texto": P("Prever o **peso** de 150 caranguejos diferentes, cada um medido uma vez", "Predict the **weight** of 150 different crabs, each measured once"), "certa": "kf", "fb": P("Regressão com exemplos independentes: KFold simples basta.", "Regression with independent examples: plain KFold is enough.")},
                  {"texto": P("Classificar 200 conchas em doente ou saudável, com só 8 doentes", "Classify 200 shells as sick or healthy, with only 8 sick ones"), "certa": "st", "fb": P("Classe rara: a estratificada garante doentes em toda dobra.", "A rare class: stratifying guarantees sick shells in every fold.")},
                  {"texto": P("Fotos de folhas: 10 fotos por árvore, 30 árvores, e a pergunta é sobre árvores novas", "Leaf photos: 10 photos per tree, 30 trees, and the question is about new trees"), "certa": "gr", "fb": P("As fotos da mesma árvore ficam juntas, senão a validação reconhece a árvore.", "Photos of the same tree stay together, or validation recognises the tree.")},
                  {"texto": P("Medidas da água: 12 por ponto de coleta, e o modelo vai para pontos onde nunca medimos", "Water readings: 12 per sampling point, and the model will go to points we never measured"), "certa": "gr", "fb": P("Pontos novos: o grupo é o ponto de coleta.", "New points: the group is the sampling point.")},
                  {"texto": P("Separar três espécies de alga, uma delas com só 6% das amostras", "Tell apart three algae species, one with only 6% of the samples"), "certa": "st", "fb": P("Uma classe pequena: estratifique para ela aparecer em toda dobra.", "A small class: stratify so it shows up in every fold.")}]},
              [("As linhas são independentes? Alguma classe é rara?", "Are the rows independent? Is any class rare?"), ("Mesma fonte em várias linhas: por grupo. Classe rara: estratificada. Nenhum dos dois: KFold.", "Same source in several rows: grouped. Rare class: stratified. Neither: KFold."), ("Exames de 50 pacientes, 3 por pessoa, para prever pacientes novos: GroupKFold, com o grupo sendo a pessoa.", "Tests from 50 patients, 3 per person, to predict new patients: GroupKFold, with the person as the group.")],
              ("A divisão das dobras imita como o modelo vai ser usado: classes na mesma proporção, fontes novas inteiras na validação.", "The fold split mimics how the model will be used: classes in the same proportion, whole new sources in validation.")),
        numero(("São 100 conchas, 10 delas doentes. Com `StratifiedKFold` de 5 dobras, quantas doentes caem em **cada dobra de validação**?", "There are 100 shells, 10 of them sick. With a 5-fold `StratifiedKFold`, how many sick shells land in **each validation fold**?"), 2,
               [("Cada dobra fica com quanto do total?", "What share of the total does each fold get?"), ("Estratificar mantém a proporção: cada dobra recebe 1/5 das doentes.", "Stratifying keeps the share: each fold gets 1/5 of the sick ones."), ("Com 30 positivos e 3 dobras, cada dobra tem 10 positivos.", "With 30 positives and 3 folds, each fold has 10 positives.")],
               ("10 / 5 = 2 doentes por dobra, e 18 saudáveis. Toda dobra tem os mesmos 10% de doentes do conjunto.", "10 / 5 = 2 sick shells per fold, plus 18 healthy ones. Every fold has the same 10% sick as the whole set."), tol=0, unidade=("conchas", "shells"),
               erros=[(20, "Esse é o tamanho da dobra inteira. A pergunta é só sobre as doentes.", "That is the size of the whole fold. The question is only about the sick ones."), (10, "Essas são todas as doentes. Elas se dividem entre as 5 dobras.", "That is all the sick ones. They are shared among the 5 folds.")]),
        escolha(("A Nina padronizou as 300 medidas de água com `StandardScaler` e **depois** rodou a validação cruzada. O que há de errado?", "Nina standardised the 300 water readings with `StandardScaler` and **then** ran cross-validation. What is wrong?"), [
            op("A escala aprendeu média e desvio com as dobras de validação também: vazou", "The scaler learned mean and spread from the validation folds too: a leak", "Isso. A validação ajudou a ajustar a escala. O certo é ajustar a escala dentro de cada dobra.", "Yes. Validation helped fit the scaler. The right way is to fit the scaler inside each fold.", True),
            op("Nada: padronizar não usa o alvo, então não tem como vazar informação alguma", "Nothing: scaling does not use the target, so it cannot leak any information", "Vazamento não é só do alvo. A média e o desvio da validação entraram no treino.", "Leakage is not only about the target. The validation mean and spread got into training."),
            op("Ela devia ter padronizado o conjunto de teste junto, para ficar tudo na mesma escala", "She should have scaled the test set along with it, so everything is on the same scale", "Isso piora: o teste também vazaria. A escala aprende só com o treino.", "That makes it worse: the test set would leak too. The scaler learns from training only."),
            op("O erro é usar validação cruzada; com padronização, só uma divisão simples funciona", "The mistake is using cross-validation; with scaling, only a single split works", "Validação cruzada funciona com escala, desde que a escala seja ajustada dentro das dobras.", "Cross-validation works with scaling, as long as the scaler is fitted inside the folds.")],
            [("De onde vieram a média e o desvio usados pela escala?", "Where did the mean and spread used by the scaler come from?"), ("Tudo que aprende com os dados deve ver só o treino de cada dobra.", "Anything that learns from the data should only see each fold's training part."), ("Preencher notas faltantes com a média da turma inteira, incluindo a prova que você vai corrigir, é o mesmo vazamento.", "Filling missing grades with the whole class's mean, including the exam you are about to grade, is the same leak.")],
            ("Escala, preenchimento e seleção de colunas são ajustados dentro de cada dobra, só no treino dela.", "Scaling, filling in and column selection are fitted inside each fold, on its training part only.")),
    ], ("Classe rara: **estratificada**. Várias linhas da mesma fonte: **GroupKFold**. E tudo que aprende com os dados é ajustado **dentro** das dobras.", "Rare class: **stratified**. Several rows from the same source: **GroupKFold**. And anything that learns from the data is fitted **inside** the folds.")),

    licao(("Validação cruzada em Python", "Cross-validation in Python"), 6, [
        ideia(("Uma linha, cinco notas", "One line, five scores"), [
            ("`cross_val_score(modelo, X, y, cv=5)` faz as 5 rodadas e devolve as 5 notas. Para classificação, `cv=5` já é estratificado.",
             "`cross_val_score(model, X, y, cv=5)` runs the 5 rounds and returns the 5 scores. For classification, `cv=5` is already stratified."),
            ("Com as notas na mão: `notas.mean()` e `notas.std()`.", "With the scores in hand: `scores.mean()` and `scores.std()`.")],
            trecho=P('from sklearn.model_selection import cross_val_score\n\nnotas = cross_val_score(modelo, X, y, cv=5)\nprint(notas.mean(), notas.std())', 'from sklearn.model_selection import cross_val_score\n\nscores = cross_val_score(model, X, y, cv=5)\nprint(scores.mean(), scores.std())')),
        ideia(("Escolhendo a divisão", "Choosing the split"), [
            ("O `cv` também aceita um divisor: `KFold(5, shuffle=True, random_state=0)`, `StratifiedKFold(...)` ou `GroupKFold(n_splits=5)`.",
             "`cv` also accepts a splitter: `KFold(5, shuffle=True, random_state=0)`, `StratifiedKFold(...)` or `GroupKFold(n_splits=5)`."),
            ("Com `GroupKFold`, diga a quem cada linha pertence: `groups=caranguejo`.", "With `GroupKFold`, say whom each row belongs to: `groups=crab`.")], quem="nina"),
    ], [
        codigo(("Rode a validação cruzada de 5 dobras na árvore que separa mangue-vermelho de mangue-branco pelas folhas, e calcule média e desvio.", "Run 5-fold cross-validation on the tree that tells red mangrove from white mangrove by the leaves, and compute the mean and spread."),
               '''import numpy as np
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier

rng = np.random.default_rng(12)
# 120 folhas; especie 1 = mangue-branco, 0 = mangue-vermelho || 120 leaves; species 1 = white mangrove, 0 = red mangrove
especie = rng.integers(0, 2, 120)
comprimento = rng.normal(9 + 2.0 * especie, 1.6)
largura = rng.normal(4 + 0.8 * especie, 0.9)
X = np.column_stack([comprimento, largura])

modelo = DecisionTreeClassifier(max_depth=3, random_state=0)
notas = ___(modelo, X, especie, cv=___)
desvio = notas.___()
print("«notas|scores»:", notas.round(2))
print("«média|mean»:", round(notas.mean(), 3), "| «desvio|spread»:", round(desvio, 3))

plotar(["1", "2", "3", "4", "5"], notas, tipo="barras", nome="«dobras|folds»")''',
               '''import numpy as np
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier

rng = np.random.default_rng(12)
# 120 folhas; especie 1 = mangue-branco, 0 = mangue-vermelho || 120 leaves; species 1 = white mangrove, 0 = red mangrove
especie = rng.integers(0, 2, 120)
comprimento = rng.normal(9 + 2.0 * especie, 1.6)
largura = rng.normal(4 + 0.8 * especie, 0.9)
X = np.column_stack([comprimento, largura])

modelo = DecisionTreeClassifier(max_depth=3, random_state=0)
notas = cross_val_score(modelo, X, especie, cv=5)
desvio = notas.std()
print("«notas|scores»:", notas.round(2))
print("«média|mean»:", round(notas.mean(), 3), "| «desvio|spread»:", round(desvio, 3))

plotar(["1", "2", "3", "4", "5"], notas, tipo="barras", nome="«dobras|folds»")''',
               [('len(notas) == 5', "Devem sair 5 notas: use `cross_val_score(modelo, X, especie, cv=5)`.", "There should be 5 scores: use `cross_val_score(model, X, species, cv=5)`."),
                ('_perto(notas.mean(), 0.8)', "A média deveria dar 0.8. Confira se o modelo e os dados são os do código.", "The mean should be 0.8. Check that the model and data are the ones in the code."),
                ('_perto(desvio, 0.0928)', "O desvio é `notas.std()`, perto de 0.093.", "The spread is `scores.std()`, close to 0.093."),
                ('len(_camadas) == 1', "Mantenha o `plotar` do fim.", "Keep the `plot` at the end.")],
               [("Qual função faz as rodadas de treino e validação sozinha?", "Which function runs the training and validation rounds by itself?"), ("`cross_val_score(modelo, X, y, cv=k)`. O desvio de um array numpy é `.std()`.", "`cross_val_score(model, X, y, cv=k)`. The spread of a numpy array is `.std()`."), ("Para 10 dobras num modelo de regressão: `cross_val_score(reg, X, peso, cv=10)`.", "For 10 folds with a regression model: `cross_val_score(reg, X, weight, cv=10)`.")],
               ("Média 0,80, mas as dobras vão de 0,67 a 0,96. Uma divisão só podia ter contado qualquer uma dessas histórias.", "Mean 0.80, but the folds range from 0.67 to 0.96. A single split could have told any one of those stories."),
               pacotes=["sklearn"], pecas=["cross_val_score", "5", "std", "mean", "train_test_split"], painel={"eixos": {"x": P("dobra", "fold"), "y": P("acurácia", "accuracy")}}),
        codigo(("Cada caranguejo foi medido 4 vezes. Compare o KFold comum com o `GroupKFold`, que mantém as 4 medidas de cada caranguejo juntas.", "Each crab was measured 4 times. Compare plain KFold with `GroupKFold`, which keeps each crab's 4 readings together."),
               '''import numpy as np
from sklearn.model_selection import cross_val_score, KFold, GroupKFold
from sklearn.neighbors import KNeighborsClassifier

rng = np.random.default_rng(12)
# 30 caranguejos, 4 medidas de cada; muda = 1 se trocou de carapaça no mês || 30 crabs, 4 readings each; molt = 1 if it shed its shell that month
caranguejo = np.repeat(np.arange(30), 4)
perfil = rng.normal(0, 1, (30, 3))
X = perfil[caranguejo] + rng.normal(0, 0.1, (120, 3))
muda = (perfil[:, 0] + rng.normal(0, 1.2, 30) > 0).astype(int)[caranguejo]

modelo = KNeighborsClassifier(n_neighbors=3)
notas_kfold = cross_val_score(modelo, X, muda, cv=KFold(5, shuffle=True, random_state=0))
notas_grupo = cross_val_score(modelo, X, muda, cv=___, groups=___)
print("KFold:", round(notas_kfold.mean(), 3), "| GroupKFold:", round(notas_grupo.mean(), 3))

plotar(["KFold", "GroupKFold"], [notas_kfold.mean(), notas_grupo.mean()], tipo="barras", tinta="ambar")''',
               '''import numpy as np
from sklearn.model_selection import cross_val_score, KFold, GroupKFold
from sklearn.neighbors import KNeighborsClassifier

rng = np.random.default_rng(12)
# 30 caranguejos, 4 medidas de cada; muda = 1 se trocou de carapaça no mês || 30 crabs, 4 readings each; molt = 1 if it shed its shell that month
caranguejo = np.repeat(np.arange(30), 4)
perfil = rng.normal(0, 1, (30, 3))
X = perfil[caranguejo] + rng.normal(0, 0.1, (120, 3))
muda = (perfil[:, 0] + rng.normal(0, 1.2, 30) > 0).astype(int)[caranguejo]

modelo = KNeighborsClassifier(n_neighbors=3)
notas_kfold = cross_val_score(modelo, X, muda, cv=KFold(5, shuffle=True, random_state=0))
notas_grupo = cross_val_score(modelo, X, muda, cv=GroupKFold(n_splits=5), groups=caranguejo)
print("KFold:", round(notas_kfold.mean(), 3), "| GroupKFold:", round(notas_grupo.mean(), 3))

plotar(["KFold", "GroupKFold"], [notas_kfold.mean(), notas_grupo.mean()], tipo="barras", tinta="ambar")''',
               [('_usa(_codigo, "GroupKFold") and "GroupKFold(" in _codigo.split("notas_grupo")[1]', "Use `cv=GroupKFold(n_splits=5)` na segunda validação.", "Use `cv=GroupKFold(n_splits=5)` in the second validation."),
                ('_perto(notas_grupo.mean(), 0.6917)', "Os grupos são os caranguejos: `groups=caranguejo`.", "The groups are the crabs: `groups=crab`."),
                ('_perto(notas_kfold.mean(), 0.9417)', "Não mude a linha do KFold: ela é a comparação.", "Do not change the KFold line: it is the comparison."),
                ('len(_camadas) == 1', "Mantenha o `plotar` do fim.", "Keep the `plot` at the end.")],
               [("Qual divisor mantém as linhas do mesmo caranguejo na mesma dobra?", "Which splitter keeps rows from the same crab in the same fold?"), ("`GroupKFold(n_splits=5)` precisa de `groups=`, a lista que diz de quem é cada linha.", "`GroupKFold(n_splits=5)` needs `groups=`, the list saying whom each row belongs to."), ("Com fotos por árvore: `cross_val_score(m, X, y, cv=GroupKFold(n_splits=4), groups=arvore_id)`.", "With photos per tree: `cross_val_score(m, X, y, cv=GroupKFold(n_splits=4), groups=tree_id)`.")],
               ("KFold diz 0,94; GroupKFold diz 0,69. No KFold, outra medida do mesmo caranguejo estava no treino, e o kNN só reconheceu o vizinho gêmeo.", "KFold says 0.94; GroupKFold says 0.69. With KFold, another reading of the same crab was in training, and kNN just recognised its twin."),
               pacotes=["sklearn"], pecas=["GroupKFold(n_splits=5)", "caranguejo", "muda", "KFold(5)"], painel={"eixos": {"x": P("divisão", "split"), "y": P("acurácia média", "mean accuracy")}}),
        escolha(("O modelo de muda vai ser usado em caranguejos que a estação **nunca mediu**. Qual número vai para o relatório?", "The molt model will be used on crabs the station has **never measured**. Which number goes in the report?"), [
            op("0,69, do GroupKFold, porque cada dobra imita caranguejos novos", "0.69, from GroupKFold, because each fold mimics new crabs", "Isso. A validação precisa imitar o uso: indivíduos que o modelo nunca viu.", "Yes. Validation must mimic real use: individuals the model has never seen.", True),
            op("0,94, do KFold, porque usa as mesmas 120 medidas e dobras sorteadas sem viés algum", "0.94, from KFold, because it uses the same 120 readings and randomly drawn, unbiased folds", "O sorteio separa medidas, não caranguejos. O mesmo indivíduo aparece no treino e na validação.", "The draw separates readings, not crabs. The same individual shows up in training and in validation."),
            op("A média dos dois, 0,82, para equilibrar o otimismo de um com o pessimismo do outro", "The average of both, 0.82, to balance one's optimism against the other's pessimism", "O GroupKFold não é pessimista: ele mede a situação real. Misturar com o número vazado só piora.", "GroupKFold is not pessimistic: it measures the real situation. Mixing in the leaked number only makes it worse."),
            op("Nenhum dos dois: só o teste final pode dizer qualquer coisa sobre caranguejos novos", "Neither: only the final test can say anything about new crabs", "A validação existe para isso. O teste confirma no fim, e também precisa separar por caranguejo.", "That is what validation is for. The test confirms at the end, and it also has to split by crab.")],
            [("Quando o modelo for usado, ele já terá visto aquele caranguejo?", "When the model is used, will it have seen that crab before?"), ("A validação deve separar os dados do mesmo jeito que o uso real separa.", "Validation should split the data the same way real use does."), ("Um modelo de voz que vai ouvir pessoas novas é validado com pessoas que não estavam no treino.", "A voice model that will hear new people is validated with people who were not in training.")],
            ("Se o modelo vai para fontes novas, valide por grupo. KFold com a mesma fonte dos dois lados é otimista.", "If the model goes to new sources, validate by group. KFold with the same source on both sides is optimistic.")),
    ], ("`cross_val_score(modelo, X, y, cv=...)` devolve as notas das dobras. Fontes repetidas: `cv=GroupKFold(...)` com `groups=`.", "`cross_val_score(model, X, y, cv=...)` returns the fold scores. Repeated sources: `cv=GroupKFold(...)` with `groups=`.")),
]

DESAFIO = licao(("Comparar sem espiar", "Compare without peeking"), 8, [
    ideia(("Quatro candidatos, um teste lacrado", "Four candidates, one sealed test"), [
        ("Precisamos de um modelo que diga se um banco de ostras está **contaminado**, pela salinidade, turbidez, temperatura e oxigênio da água. São 240 amostras, inventadas, mas com a cara das nossas.",
         "We need a model that says whether an oyster bed is **contaminated**, from the water's salinity, turbidity, temperature and oxygen. There are 240 samples, made up, but they look like ours."),
        ("Quatro candidatos: a baseline, a regressão logística, uma árvore e uma floresta. O teste já está separado e **ninguém encosta nele** hoje. A escolha sai da validação cruzada no treino.",
         "Four candidates: the baseline, logistic regression, a tree and a forest. The test set is already split off and **nobody touches it** today. The choice comes from cross-validation on the training data.")], quem="tavares"),
], [
    codigo(("Complete a validação cruzada usando **só o treino** e escolha o modelo de maior média.", "Complete the cross-validation using **only the training data** and choose the model with the highest mean."),
           '''import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

rng = np.random.default_rng(120)
salinidade = rng.normal(25, 5, 240)
turbidez = rng.gamma(2, 10, 240)
temperatura = rng.normal(27, 2.5, 240)
oxigenio = rng.normal(6, 1.2, 240)
risco = 0.08 * turbidez - 0.9 * (oxigenio - 6) + 0.25 * np.abs(salinidade - 25) + 0.3 * (temperatura - 27) + rng.normal(0, 1, 240)
contaminado = (risco > 2.4).astype(int)
X = np.column_stack([salinidade, turbidez, temperatura, oxigenio])

# o teste fica lacrado até o fim do projeto || the test set stays sealed until the end of the project
x_treino, x_teste, y_treino, y_teste = train_test_split(X, contaminado, test_size=0.25, stratify=contaminado, random_state=0)

dobras = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)
modelos = {"baseline": DummyClassifier(),
           "«logística|logistic»": LogisticRegression(max_iter=1000),
           "«árvore|tree»": DecisionTreeClassifier(max_depth=3, random_state=0),
           "floresta": RandomForestClassifier(n_estimators=30, random_state=0)}
medias = {}
for nome, modelo in modelos.items():
    notas = cross_val_score(modelo, ___, ___, cv=dobras)
    medias[nome] = notas.mean()
    print(nome, round(notas.mean(), 3), "±", round(notas.std(), 3))

escolhido = ___
print("«escolhido|chosen»:", escolhido)
plotar(list(medias), list(medias.values()), tipo="barras")''',
           '''import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

rng = np.random.default_rng(120)
salinidade = rng.normal(25, 5, 240)
turbidez = rng.gamma(2, 10, 240)
temperatura = rng.normal(27, 2.5, 240)
oxigenio = rng.normal(6, 1.2, 240)
risco = 0.08 * turbidez - 0.9 * (oxigenio - 6) + 0.25 * np.abs(salinidade - 25) + 0.3 * (temperatura - 27) + rng.normal(0, 1, 240)
contaminado = (risco > 2.4).astype(int)
X = np.column_stack([salinidade, turbidez, temperatura, oxigenio])

# o teste fica lacrado até o fim do projeto || the test set stays sealed until the end of the project
x_treino, x_teste, y_treino, y_teste = train_test_split(X, contaminado, test_size=0.25, stratify=contaminado, random_state=0)

dobras = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)
modelos = {"baseline": DummyClassifier(),
           "«logística|logistic»": LogisticRegression(max_iter=1000),
           "«árvore|tree»": DecisionTreeClassifier(max_depth=3, random_state=0),
           "floresta": RandomForestClassifier(n_estimators=30, random_state=0)}
medias = {}
for nome, modelo in modelos.items():
    notas = cross_val_score(modelo, x_treino, y_treino, cv=dobras)
    medias[nome] = notas.mean()
    print(nome, round(notas.mean(), 3), "±", round(notas.std(), 3))

escolhido = max(medias, key=medias.get)
print("«escolhido|chosen»:", escolhido)
plotar(list(medias), list(medias.values()), tipo="barras")''',
           [('_codigo.count("x_teste") == 1 and _codigo.count("y_teste") == 1', "O teste está lacrado: não use `x_teste` nem `y_teste` em lugar nenhum.", "The test set is sealed: do not use `X_test` or `y_test` anywhere."),
            ('_perto(medias["floresta"], 0.7556)', "A validação cruzada roda só no treino: `cross_val_score(modelo, x_treino, y_treino, cv=dobras)`.", "Cross-validation runs on the training data only: `cross_val_score(model, X_train, y_train, cv=folds)`."),
            ('escolhido == "«logística|logistic»"', "O escolhido é o nome com a **maior** média: `max(medias, key=medias.get)`.", "The chosen one is the name with the **highest** mean: `max(means, key=means.get)`."),
            ('len(_camadas) == 1', "Mantenha o `plotar` do fim.", "Keep the `plot` at the end.")],
           [("Quais variáveis guardam os dados de treino?", "Which variables hold the training data?"), ("As dobras saem de `x_treino` e `y_treino`. Para pegar a chave de maior valor num dicionário: `max(d, key=d.get)`.", "The folds come from `X_train` and `y_train`. To get the key with the highest value in a dict: `max(d, key=d.get)`."), ("Com `idades = {\"Ana\": 30, \"Rui\": 41}`, `max(idades, key=idades.get)` dá `\"Rui\"`.", "With `ages = {\"Ana\": 30, \"Rui\": 41}`, `max(ages, key=ages.get)` gives `\"Rui\"`.")],
           ("A logística ficou com 0,77 e a floresta com 0,76, as duas bem acima da baseline de 0,57. O teste continua lacrado, pronto para a prova final.", "Logistic regression got 0.77 and the forest 0.76, both well above the 0.57 baseline. The test set is still sealed, ready for the final exam."),
           pacotes=["sklearn"], pecas=["x_treino", "y_treino", "x_teste", "max(medias, key=medias.get)", "min(medias, key=medias.get)"], painel={"eixos": {"x": P("modelo", "model"), "y": P("acurácia média nas dobras", "mean fold accuracy")}}),
    escolha(("A logística deu 0,77 ± 0,08 e a floresta 0,76 ± 0,07. Nas mesmas 5 dobras, cada uma ganha em duas e elas empatam em uma. O que o relatório deve dizer?", "Logistic regression scored 0.77 ± 0.08 and the forest 0.76 ± 0.07. On the same 5 folds, each wins two and they tie on one. What should the report say?"), [
        op("As duas empatam e batem a baseline; fico com a logística, que é mais simples", "Both tie and beat the baseline; I keep the logistic, which is simpler", "Isso. Quem ganha muda de uma dobra para outra, e no empate o modelo mais simples é a escolha sensata.", "Yes. The winner changes from fold to fold, and in a tie the simpler model is the sensible pick.", True),
        op("A logística é claramente superior, porque ganhou da floresta por 0,01 na média das dobras", "Logistic regression is clearly superior, because it beat the forest by 0.01 on the fold mean", "Ganhou na média por 0,01, mas perdeu em duas das cinco dobras. Nada é claro: diga que empatam.", "It won the mean by 0.01, but lost two of the five folds. Nothing is clear: say they tie."),
        op("É preciso olhar o teste dos dois modelos para desempatar com uma nota mais confiável", "You need to look at both models on the test set to break the tie with a more reliable score", "Usar o teste para escolher transforma o teste em validação, e ele deixa de ser honesto.", "Using the test set to choose turns it into validation, and it stops being honest."),
        op("A floresta deve ser a escolhida, porque florestas sempre generalizam melhor que modelos lineares", "The forest should be chosen, because forests always generalise better than linear models", "Não existe “sempre”. Quem decide são as notas, e elas empatam.", "There is no “always”. The scores decide, and they tie.")],
        [("Quem ganha é sempre o mesmo modelo, dobra a dobra?", "Is the winner always the same model, fold by fold?"), ("Empate na validação: prefira o mais simples. O teste não desempata.", "A tie in validation: prefer the simpler one. The test set does not break ties."), ("Dois carros com o mesmo consumo: você fica com o mais barato de manter.", "Two cars with the same fuel use: you keep the cheaper one to maintain.")],
        ("Compare dobra a dobra, mostre a baseline e, no empate, fique com o mais simples. O teste só entra no fim.", "Compare fold by fold, show the baseline and, in a tie, keep the simpler one. The test set only comes in at the end.")),
    escolha(("A Nina sugere: “vamos rodar os quatro no teste, só para ter certeza de qual é o melhor”. O que responder?", "Nina suggests: “let's run all four on the test set, just to be sure which is best”. What do you answer?"), [
        op("Não: escolher pelo teste o torna otimista; ele só confirma o escolhido", "No: choosing by the test set makes it optimistic; it only confirms the pick", "Isso. Se o teste escolhe, a nota dele passa a ser a melhor de quatro sortes, não uma estimativa honesta.", "Yes. If the test set chooses, its score becomes the best of four lucky draws, not an honest estimate.", True),
        op("Pode, desde que depois ela treine de novo o melhor modelo usando o conjunto de teste junto", "Fine, as long as she then retrains the best model with the test set included", "Isso gasta o teste duas vezes: para escolher e para treinar. Não sobra nada honesto.", "That spends the test set twice: to choose and to train. Nothing honest is left."),
        op("Pode, porque olhar o teste não muda o modelo; só treinar no teste seria vazamento de verdade", "Fine, because looking at the test set does not change the model; only training on it is real leakage", "Escolher olhando o teste também vaza: a decisão passa a depender dele.", "Choosing by looking at the test set leaks too: the decision now depends on it."),
        op("Pode, se ela usar validação cruzada no teste também, com as mesmas cinco dobras estratificadas", "Fine, if she uses cross-validation on the test set too, with the same five stratified folds", "Dobras no teste continuam sendo escolher pelo teste. Ele fica de fora até o fim.", "Folds on the test set are still choosing by the test set. It stays out until the end.")],
        [("Para que serve o teste, se ele também escolhe?", "What is the test set for, if it also chooses?"), ("O teste é usado uma vez, depois da escolha.", "The test set is used once, after the choice."), ("Se você faz quatro provas e só mostra a melhor nota, a nota mostrada exagera o quanto você sabe.", "If you sit four exams and only show the best grade, that grade overstates how much you know.")],
        ("Escolha na validação. O teste é usado uma vez, para o modelo já escolhido.", "Choose on validation. The test set is used once, for the model already chosen.")),
], ("Compare modelos pela **validação cruzada no treino**, com média, desvio e baseline. O teste fica lacrado até a escolha estar feita.", "Compare models by **cross-validation on the training data**, with mean, spread and baseline. The test set stays sealed until the choice is made."))
DESAFIO["entrega"] = P("A estação tem um candidato para os bancos de ostras, escolhido sem tocar no teste: a logística, empatada com a floresta e bem acima da baseline.", "The station has a candidate for the oyster beds, chosen without touching the test set: logistic regression, tied with the forest and well above the baseline.")
