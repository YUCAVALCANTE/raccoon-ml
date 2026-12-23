"""Mundo 05 · Classification: regressão logística, kNN e fronteiras de decisão. Fecha o Ato 1."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"oxigenio": "oxygen", "suspeita": "suspicious", "leituras": "readings", "distancia": "distance",
           "candidatos": "candidates", "notas": "scores", "escolhido": "chosen", "logistica": "logistic", "nota_teste": "test_score", "nota_base": "baseline_score"})

# Probabilidade de “suspeita” dada por um modelo a 20 leituras de validação, com a resposta real (1 = suspeita).
# Nenhuma probabilidade cai num múltiplo de 0.05, para não haver dúvida de lado no limiar. Dados inventados.
_LIMIAR = [[0.92, 1], [0.87, 1], [0.74, 1], [0.66, 1], [0.57, 1], [0.42, 1], [0.33, 1], [0.18, 1],
           [0.71, 0], [0.48, 0], [0.38, 0], [0.29, 0], [0.24, 0], [0.21, 0], [0.14, 0], [0.12, 0], [0.09, 0], [0.07, 0], [0.04, 0], [0.03, 0]]

# Leituras de oxigênio (mg/L) e pH: "a" normal, "b" suspeita. Sem empates de distância nas fronteiras de k.
# Validação por k (voto da maioria, distância euclidiana): k=1: 0.75, 3: 0.75, 5: 0.9, 7: 0.9, 9: 0.85, 15: 0.8.
_VIZ_TREINO = [[6.23, 7.34, "a"], [9.06, 6.46, "a"], [9.59, 6.7, "a"], [6.09, 5.62, "a"], [4.19, 7.44, "b"], [2.69, 5.24, "b"], [4.04, 7.21, "b"], [9.47, 7.36, "a"], [7.09, 6.17, "a"], [6.28, 7.43, "a"], [6.59, 6.57, "a"], [8.52, 7.32, "a"], [7.99, 8.25, "a"], [4.26, 8.63, "b"], [8.33, 6.62, "a"], [8.92, 5.36, "a"], [7.93, 8.92, "b"], [3.05, 6.1, "b"], [3.87, 6.18, "b"], [2.83, 7.1, "b"], [5.25, 5.91, "b"], [6.25, 8.58, "b"], [8.07, 8.86, "b"], [2.52, 7.94, "b"], [4.69, 6.28, "b"], [4.74, 6.45, "b"], [4.23, 8.74, "b"], [6.26, 5.23, "b"], [4.16, 7.01, "a"], [6.38, 8.05, "a"]]
_VIZ_VAL = [[4.02, 7.78, "b"], [9.46, 8.94, "a"], [4.94, 8.26, "b"], [5.72, 7.38, "a"], [8.35, 6.06, "a"], [8.86, 7.94, "a"], [8.89, 7.42, "a"], [5.25, 6.85, "a"], [5.95, 6.57, "a"], [9.56, 6.22, "a"], [9.86, 8.33, "a"], [9.03, 8.82, "a"], [4.49, 7.68, "b"], [2.96, 5.94, "b"], [7.77, 7.54, "a"], [9.04, 8.11, "a"], [5.88, 8.42, "b"], [6.16, 8.87, "a"], [9.5, 6.36, "a"], [9.07, 8.57, "a"]]

MUNDO = {"numero": "05", "nome": "Classification", "lugar": "m05", "ato": 1,
         "titulo": P("A linha entre normal e suspeito", "The line between normal and suspicious"),
         "abertura": P("Os sensores mandam leituras dia e noite, e algumas são estranhas. Um classificador diz qual lado de uma fronteira cada leitura cai. Mas onde passa essa fronteira?",
                       "The sensors send readings day and night, and some are strange. A classifier says which side of a boundary each reading falls on. But where does that boundary run?"),
         "competencia": P("Comparar regressão logística e kNN pela fronteira de decisão, usando probabilidades e escolhendo k na validação",
                          "Compare logistic regression and kNN through the decision boundary, using probabilities and choosing k on validation")}

LICOES = [
    licao(("Probabilidade de suspeita", "Probability of suspicion"), 4, [
        ideia(("Uma regressão que classifica", "A regression that classifies"), [
            ("A **regressão logística** combina os atributos como uma reta e depois espreme o resultado entre 0 e 1. Sai uma **probabilidade**: “0,8 de chance de esta leitura ser suspeita”.",
             "**Logistic regression** combines the features like a line and then squeezes the result between 0 and 1. Out comes a **probability**: “0.8 chance that this reading is suspicious”."),
            ("Para virar classe, entra um **limiar**: no padrão, acima de 0,5 é suspeita. No scikit-learn, `predict_proba` dá as probabilidades e `predict` já aplica o limiar.",
             "To become a class, a **threshold** comes in: by default, above 0.5 is suspicious. In scikit-learn, `predict_proba` gives the probabilities and `predict` already applies the threshold.")],
            termo=(("Regressão logística", "Logistic regression"), ("Apesar do nome, é um classificador: dá a probabilidade de cada classe a partir de uma combinação linear dos atributos.", "Despite the name, it is a classifier: it gives each class's probability from a linear combination of the features."))),
        ideia(("Onde passa a fronteira", "Where the boundary runs"), [
            ("Se eu juntar todos os pontos onde o modelo fica em dúvida, exatamente 0,5, sai uma linha no gráfico!",
             "If I gather all the points where the model is torn, exactly 0.5, I get a line on the chart!"),
            ("Essa é a **fronteira de decisão**. De um lado, o modelo diz normal; do outro, suspeita. Na logística, ela é sempre uma reta.",
             "That is the **decision boundary**. On one side, the model says normal; on the other, suspicious. In logistic regression, it is always a straight line.")], quem="nina",
            termo=(("Fronteira de decisão", "Decision boundary"), ("A linha (ou curva) que separa as regiões onde o modelo prevê cada classe.", "The line (or curve) separating the regions where the model predicts each class."))),
    ], [
        escolha(("O modelo deu **0,62** de chance de suspeita para uma leitura. Com o limiar padrão, o que acontece?", "The model gave a reading a **0.62** chance of being suspicious. With the default threshold, what happens?"), [
            op("Vira suspeita, mas o modelo não está muito seguro", "It becomes suspicious, but the model is not very sure", "Isso. Passa do limiar de 0,5, mas 0,62 está longe de certeza.", "Yes. It passes the 0.5 threshold, but 0.62 is far from certainty.", True),
            op("Vira normal, porque 0,62 ainda está perto demais de 0,5", "It becomes normal, because 0.62 is still too close to 0.5", "Perto ou longe, o que conta no `predict` é passar do limiar.", "Near or far, what counts in `predict` is crossing the threshold."),
            op("O modelo erra 38% das vezes em leituras como essa aqui", "The model is wrong 38% of the time on readings like this one", "Quase: se ele for bem calibrado, 38% das leituras assim seriam normais. Mas a pergunta é a classe dada.", "Close: if it is well calibrated, 38% of readings like this would be normal. But the question is which class it gives."),
            op("Ela fica sem classe até o modelo ter mais certeza", "It stays without a class until the model is more certain", "O `predict` sempre escolhe uma classe. Quem decide esperar é a pessoa, com outro limiar.", "`predict` always picks a class. Deciding to wait is up to the person, with another threshold.")],
            [("De que lado de 0,5 está o 0,62?", "Which side of 0.5 is 0.62 on?"), ("Acima do limiar vira a classe positiva; a probabilidade diz o quão seguro o modelo está.", "Above the threshold it becomes the positive class; the probability says how sure the model is."),
             ("Uma previsão de 55% de chuva leva a “vai chover” com limiar 0,5, mas ninguém cancela a viagem por isso.", "A 55% rain forecast becomes “it will rain” with a 0.5 threshold, but nobody cancels a trip over it.")],
            ("A classe vem do limiar; a probabilidade conta a confiança. As duas informações importam.", "The class comes from the threshold; the probability tells the confidence. Both pieces of information matter.")),
        numero(("O modelo deu 0,8 de chance de suspeita a cada uma de 10 leituras. Se as probabilidades forem honestas, quantas dessas 10 devem ser suspeitas **de verdade**?", "The model gave each of 10 readings a 0.8 chance of being suspicious. If the probabilities are honest, how many of those 10 should **really** be suspicious?"), 8,
               [("O que quer dizer “80% de chance” repetido dez vezes?", "What does “80% chance” mean, repeated ten times?"), ("Probabilidade honesta (calibrada): entre muitos casos com 0,8, uns 80% são da classe.", "An honest (calibrated) probability: among many cases at 0.8, about 80% belong to the class."),
                ("Se a previsão diz 30% de chuva em 20 dias, deve chover em uns 6 deles.", "If the forecast says 30% rain on 20 days, it should rain on about 6 of them.")],
               ("Umas 8. As outras 2 seriam normais, mesmo com o modelo marcando todas como suspeitas.", "About 8. The other 2 would be normal, even though the model marks them all as suspicious."), tol=0, unidade=("leituras", "readings"),
               erros=[(10, "Todas passam do limiar, então todas são *marcadas* suspeitas. Mas 0,8 quer dizer que umas 2 em 10 são normais.", "They all pass the threshold, so they are all *marked* suspicious. But 0.8 means about 2 in 10 are normal."), (0.8, "Essa é a probabilidade de cada uma. A pergunta é quantas, das 10.", "That is each one's probability. The question is how many, out of 10.")]),
        banca(("Escolha o limiar: a estação quer achar pelo menos **80% das leituras suspeitas** (recall ≥ 0,8).", "Choose the threshold: the station wants to catch at least **80% of the suspicious readings** (recall ≥ 0.8)."),
              {"tipo": "limiar", "itens": _LIMIAR, "inicial": 0.5, "passo": 0.05,
               "rotulos": {"pos": P("suspeita", "suspicious"), "neg": P("normal", "normal")}, "meta": {"recall_min": 0.8}},
              [("Com 0,5, quantas das 8 suspeitas o modelo acha?", "At 0.5, how many of the 8 suspicious readings does the model catch?"), ("Baixar o limiar marca mais leituras como suspeitas: o recall sobe, e os alarmes falsos também.", "Lowering the threshold marks more readings as suspicious: recall goes up, and so do false alarms."),
               ("Num detector de fumaça, deixar mais sensível acha todo incêndio, mas apita mais com torrada queimada.", "With a smoke detector, making it more sensitive catches every fire, but it beeps more at burnt toast.")],
              ("Perto de 0,30 o modelo acha 7 das 8 suspeitas, com 3 alarmes falsos. O limiar é uma escolha da estação, não do modelo.", "Around 0.30 the model catches 7 of the 8 suspicious readings, with 3 false alarms. The threshold is the station's choice, not the model's."),
              previsao=(("Antes de mexer: para achar mais suspeitas, o limiar deve…", "Before moving anything: to catch more suspicious readings, the threshold should…"),
                        [("descer", "go down"), ("subir", "go up"), ("ficar em 0,5", "stay at 0.5")], 0,
                        ("Descer: com um limiar menor, mais leituras passam da linha e viram suspeitas.", "Go down: with a lower threshold, more readings cross the line and become suspicious."))),
    ], ("A **logística** dá probabilidades (`predict_proba`); o **limiar** transforma em classe. A **fronteira de decisão** é onde a probabilidade vale 0,5.", "**Logistic regression** gives probabilities (`predict_proba`); the **threshold** turns them into a class. The **decision boundary** is where the probability equals 0.5.")),

    licao(("Vizinhos mais próximos", "Nearest neighbours"), 5, [
        ideia(("Diga com quem andas", "Birds of a feather"), [
            ("O **kNN** não aprende fórmula nenhuma: guarda o treino. Para uma leitura nova, procura as `k` leituras mais parecidas e faz uma votação.",
             "**kNN** learns no formula at all: it stores the training set. For a new reading, it looks for the `k` most similar readings and holds a vote."),
            ("Como “parecido” é medido por distância, a escala importa: padronize antes, como no mundo 03.", "Since “similar” is measured by distance, scale matters: standardise first, as in world 03.")],
            termo=(("kNN (k vizinhos mais próximos)", "kNN (k nearest neighbours)"), ("Classifica cada exemplo pela classe mais comum entre os k exemplos de treino mais próximos.", "Classifies each example by the most common class among the k closest training examples."))),
        ideia(("O tamanho da turma", "The size of the crowd"), [
            ("Com k = 1, cada ponto de treino manda na sua vizinhança, até os rótulos errados: a fronteira fica cheia de ilhas e o modelo decora. Com k enorme, a votação vira “a classe mais comum” e a fronteira some.",
             "With k = 1, every training point rules its neighbourhood, even the mislabelled ones: the boundary fills with islands and the model memorises. With a huge k, the vote becomes “the most common class” and the boundary vanishes."),
            ("O k bom fica no meio, e quem mostra onde é a validação.", "The good k sits in the middle, and validation shows where.")], quem="tavares"),
    ], [
        banca(("Escolha o k do kNN olhando a acurácia de treino e de validação.", "Choose kNN's k by looking at training and validation accuracy."),
              {"tipo": "vizinhos", "treino": _VIZ_TREINO, "val": _VIZ_VAL, "classes": {"a": P("normal", "normal"), "b": P("suspeita", "suspicious")},
               "eixos": {"x": P("oxigênio (mg/L)", "oxygen (mg/L)"), "y": P("pH", "pH")}, "ks": [1, 3, 5, 7, 9, 15], "aceita": [5, 7]},
              [("Qual k dá a melhor acurácia na **validação**?", "Which k gives the best **validation** accuracy?"), ("O treino com k = 1 sempre dá 100%: não use o treino para escolher.", "Training with k = 1 always gives 100%: do not use training to choose."),
               ("Se a validação dá 70%, 82%, 85%, 80% para k = 1, 5, 9, 15, o melhor é 9.", "If validation gives 70%, 82%, 85%, 80% for k = 1, 5, 9, 15, the best is 9.")],
              ("k = 5 ou 7: 90% na validação. Com k = 1, 100% no treino e só 75% na validação: decorou. Com k = 15, a fronteira já começa a apagar detalhes.", "k = 5 or 7: 90% on validation. With k = 1, 100% on training and only 75% on validation: it memorised. With k = 15, the boundary is starting to blur details."),
              previsao=(("Antes de mexer: com k = 1, quanto vai dar a acurácia de **treino**?", "Before moving anything: with k = 1, what will the **training** accuracy be?"),
                        [("100%", "100%"), ("Uns 80%", "About 80%"), ("Igual à da validação", "The same as validation")], 0,
                        ("100%: cada ponto de treino é o vizinho mais perto de si mesmo.", "100%: every training point is its own nearest neighbour."))),
        escolha(("Por que o kNN com k = 1 sempre acerta 100% no **treino**?", "Why does kNN with k = 1 always score 100% on **training**?"), [
            op("Cada ponto de treino é o próprio vizinho mais perto", "Each training point is its own nearest neighbour", "Isso. A distância dele para ele mesmo é zero, então ele vota na própria classe.", "Yes. Its distance to itself is zero, so it votes for its own class.", True),
            op("Porque k = 1 é o valor que melhor generaliza sempre", "Because k = 1 is always the value that generalises best", "É o que mais decora. Generalizar se mede na validação.", "It is the one that memorises most. Generalisation is measured on validation."),
            op("Porque os dados de treino foram padronizados antes", "Because the training data was standardised beforehand", "Padronizar muda as distâncias, mas não explica os 100%.", "Standardising changes the distances, but does not explain the 100%."),
            op("Porque com k = 1 o modelo descarta os rótulos errados", "Because with k = 1 the model throws out wrong labels", "Ao contrário: com k = 1, um rótulo errado manda sozinho na vizinhança dele.", "The opposite: with k = 1, a wrong label rules its neighbourhood alone.")],
            [("Qual é o ponto de treino mais perto de um ponto de treino?", "Which training point is closest to a training point?"), ("Distância de um ponto para ele mesmo: zero.", "A point's distance to itself: zero."),
             ("Perguntar a resposta de uma prova a quem escreveu a prova sempre dá a resposta certa, e não mostra nada sobre você.", "Asking the person who wrote an exam for its answers always gets them right, and shows nothing about you.")],
            ("Acurácia de treino do kNN com k = 1 não diz nada. Escolha k na validação.", "kNN's training accuracy with k = 1 says nothing. Choose k on validation.")),
        escolha(("Qual frase compara bem as fronteiras da logística e do kNN?", "Which sentence fairly compares the boundaries of logistic regression and kNN?"), [
            op("A logística traça uma reta; o kNN segue os pontos e faz curvas", "Logistic draws a straight line; kNN follows the points and curves", "Isso. Por isso o kNN cerca formas que uma reta não alcança, e também pode decorar ruído.", "Yes. That is why kNN can surround shapes a straight line cannot reach, and can also memorise noise.", True),
            op("A logística faz curvas livres; o kNN só consegue traçar linhas retas", "Logistic makes free curves; kNN can only draw straight lines", "Está trocado: reta é da logística, curva é do kNN.", "It is swapped: straight is logistic, curved is kNN."),
            op("As duas desenham sempre a mesma fronteira, só que em velocidades diferentes", "Both always draw the same boundary, just at different speeds", "Desenham fronteiras bem diferentes, como a prancha vai mostrar.", "They draw very different boundaries, as the board will show."),
            op("O kNN não tem fronteira de decisão, só uma lista de probabilidades", "kNN has no decision boundary, only a list of probabilities", "Todo classificador tem fronteira: é onde a previsão muda de classe.", "Every classifier has a boundary: it is where the prediction changes class.")],
            [("Como a logística combina os atributos antes de espremer em 0 a 1?", "How does logistic regression combine the features before squeezing into 0 to 1?"), ("Combinação linear dá fronteira reta; votação de vizinhos dá fronteira que acompanha os pontos.", "A linear combination gives a straight boundary; a neighbour vote gives a boundary that follows the points."),
             ("Separar um campo com uma cerca reta é logística; contornar cada canteiro é kNN.", "Splitting a field with one straight fence is logistic; going around each flower bed is kNN.")],
            ("Logística: fronteira reta, estável e fácil de explicar. kNN: fronteira flexível, que depende de k.", "Logistic: a straight, stable, easy-to-explain boundary. kNN: a flexible boundary that depends on k.")),
    ], ("O **kNN** vota entre os k vizinhos mais próximos. k pequeno decora, k grande apaga a fronteira; escolha k na validação e padronize antes.", "**kNN** votes among the k nearest neighbours. Small k memorises, large k erases the boundary; choose k on validation and standardise first.")),

    licao(("Fronteiras em Python", "Boundaries in Python"), 6, [
        ideia(("Probabilidade e prancha", "Probability and board"), [
            ("`predict_proba(X)` devolve uma coluna por classe, na ordem de `modelo.classes_`. A segunda coluna, `[:, 1]`, é a chance da segunda classe.",
             "`predict_proba(X)` returns one column per class, in the order of `model.classes_`. The second column, `[:, 1]`, is the chance of the second class."),
            ("Para ver a fronteira, `fronteira(modelo, X)` pinta na prancha a região de cada classe, para X com duas colunas.", "To see the boundary, `boundary(model, X)` paints each class's region on the board, for an X with two columns.")],
            trecho=P('from sklearn.linear_model import LogisticRegression\n\nmodelo = LogisticRegression()\nmodelo.fit(x_treino, y_treino)\nmodelo.predict_proba(x_val)[:, 1]\nfronteira(modelo, x_treino)',
                     'from sklearn.linear_model import LogisticRegression\n\nmodel = LogisticRegression()\nmodel.fit(X_train, y_train)\nmodel.predict_proba(X_val)[:, 1]\nboundary(model, X_train)')),
        ideia(("A régua mínima, de novo", "The minimum bar, again"), [
            ("Classificador novo, mesma regra: a acurácia de validação vem ao lado da baseline, o `DummyClassifier` que repete a classe mais comum.",
             "New classifier, same rule: validation accuracy comes beside the baseline, the `DummyClassifier` that repeats the most common class.")], quem="tavares"),
    ], [
        codigo(("Treine a logística com oxigênio e temperatura, pegue as probabilidades de suspeita na validação e pinte a fronteira.", "Train logistic regression on oxygen and temperature, get the suspicion probabilities on validation and paint the boundary."),
               '''import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression

rng = np.random.default_rng(4)
oxigenio = rng.uniform(2, 10, 60).round(1)  # mg/L, dados inventados || mg/L, made-up data
temperatura = rng.uniform(24, 34, 60).round(1)
rotulo = np.where(oxigenio - 0.4 * (temperatura - 24) + rng.normal(0, 0.8, 60) < 4, "suspeita", "normal")
leituras = np.column_stack([oxigenio, temperatura])
x_treino, y_treino = leituras[:40], rotulo[:40]
x_val, y_val = leituras[40:], rotulo[40:]

modelo = LogisticRegression()
modelo.fit(x_treino, y_treino)
prob = modelo.___(x_val)[:, 1]  # chance de suspeita || chance of suspicious

acc_modelo = modelo.score(x_val, y_val)
acc_base = DummyClassifier(strategy="most_frequent").fit(x_treino, y_treino).score(x_val, y_val)
print("«classes|classes»:", modelo.classes_, "| «chance da 1ª leitura|chance for the 1st reading»:", prob[0].round(2))
print("«acurácia|accuracy»:", acc_modelo, "| baseline:", acc_base)

___(modelo, x_treino)
plotar(x_treino, classes=y_treino)''',
               '''import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression

rng = np.random.default_rng(4)
oxigenio = rng.uniform(2, 10, 60).round(1)  # mg/L, dados inventados || mg/L, made-up data
temperatura = rng.uniform(24, 34, 60).round(1)
rotulo = np.where(oxigenio - 0.4 * (temperatura - 24) + rng.normal(0, 0.8, 60) < 4, "suspeita", "normal")
leituras = np.column_stack([oxigenio, temperatura])
x_treino, y_treino = leituras[:40], rotulo[:40]
x_val, y_val = leituras[40:], rotulo[40:]

modelo = LogisticRegression()
modelo.fit(x_treino, y_treino)
prob = modelo.predict_proba(x_val)[:, 1]  # chance de suspeita || chance of suspicious

acc_modelo = modelo.score(x_val, y_val)
acc_base = DummyClassifier(strategy="most_frequent").fit(x_treino, y_treino).score(x_val, y_val)
print("«classes|classes»:", modelo.classes_, "| «chance da 1ª leitura|chance for the 1st reading»:", prob[0].round(2))
print("«acurácia|accuracy»:", acc_modelo, "| baseline:", acc_base)

fronteira(modelo, x_treino)
plotar(x_treino, classes=y_treino)''',
               [('_usa(_codigo, "predict_proba")', "As probabilidades vêm de `modelo.predict_proba(x_val)`; o `predict` só dá a classe.", "The probabilities come from `model.predict_proba(X_val)`; `predict` only gives the class."),
                ('len(prob) == 20 and 0 <= prob.min() and prob.max() <= 1', "`prob` deveria ter 20 probabilidades entre 0 e 1, uma por leitura de validação.", "`prob` should hold 20 probabilities between 0 and 1, one per validation reading."),
                ('len(_camadas) == 2 and _camadas[0]["«tipo|tipo»"] == "regiao"', "Falta pintar a fronteira: `fronteira(modelo, x_treino)`.", "The boundary still needs painting: `boundary(model, X_train)`."),
                ('acc_modelo > acc_base', "A logística deveria ganhar da baseline na validação.", "Logistic regression should beat the baseline on validation.")],
               [("Qual método dá probabilidades, e qual função pinta regiões na prancha?", "Which method gives probabilities, and which function paints regions on the board?"), ("`predict_proba` para as chances; `fronteira(modelo, X)` para a prancha.", "`predict_proba` for the chances; `boundary(model, X)` for the board."),
                ("Para um kNN: `knn.predict_proba(x_val)[:, 1]` e depois `fronteira(knn, x_treino)`.", "For a kNN: `knn.predict_proba(X_val)[:, 1]` and then `boundary(knn, X_train)`.")],
               ("85% contra 65% da baseline. Na prancha, a fronteira é uma reta inclinada: com mais calor, a estação desconfia mais cedo do oxigênio baixo.", "85% against 65% for the baseline. On the board, the boundary is a tilted straight line: with more heat, the station gets suspicious of low oxygen sooner."),
               pacotes=["sklearn"], pecas=["predict_proba", "predict", "fronteira", "plotar"],
               painel={"eixos": {"x": P("oxigênio (mg/L)", "oxygen (mg/L)"), "y": P("temperatura da água (°C)", "water temperature (°C)")}}),
        escolha(("Na prancha, a fronteira da logística é uma reta inclinada. O que ela representa?", "On the board, the logistic boundary is a tilted straight line. What does it represent?"), [
            op("Os pontos onde o modelo dá 50% de chance de suspeita", "The points where the model gives a 50% chance of suspicious", "Isso. De um lado a chance passa de 0,5; do outro, fica abaixo.", "Yes. On one side the chance is above 0.5; on the other, below.", True),
            op("A média de oxigênio de todas as leituras do treino", "The mean oxygen of all the training readings", "A média seria uma linha reta em pé, sem inclinação. A fronteira mistura as duas colunas.", "The mean would be an upright line, with no tilt. The boundary mixes both columns."),
            op("O caminho que liga as leituras suspeitas umas às outras", "The path that connects the suspicious readings to each other", "A fronteira não liga pontos: ela separa regiões.", "The boundary does not connect points: it separates regions."),
            op("O limite de temperatura a partir do qual o sensor falha", "The temperature limit beyond which the sensor fails", "Não tem nada a ver com o sensor: é onde a decisão do modelo muda.", "It has nothing to do with the sensor: it is where the model's decision changes.")],
            [("O que muda quando uma leitura cruza a linha?", "What changes when a reading crosses the line?"), ("A fronteira é onde a probabilidade vale exatamente o limiar, 0,5.", "The boundary is where the probability equals the threshold exactly, 0.5."),
             ("Num mapa de previsão do tempo, a linha dos 50% separa onde é mais provável chover de onde não é.", "On a weather map, the 50% line separates where rain is more likely from where it is not.")],
            ("Fronteira é onde o modelo muda de ideia. Na logística, onde a probabilidade cruza 0,5.", "The boundary is where the model changes its mind. In logistic regression, where the probability crosses 0.5.")),
        numero(("Na validação, a logística classificou 20 leituras e errou 3. Qual é a acurácia, em %?", "On validation, logistic regression classified 20 readings and got 3 wrong. What is the accuracy, in %?"), 85,
               [("Quantas ela acertou?", "How many did it get right?"), ("Acurácia = acertos / total.", "Accuracy = hits / total."), ("Com 2 erros em 10, a acurácia é 8 / 10 = 80%.", "With 2 errors out of 10, accuracy is 8 / 10 = 80%.")],
               ("17 acertos em 20: 85%. A baseline dava 65%, então o modelo ganhou 20 pontos.", "17 hits out of 20: 85%. The baseline gave 65%, so the model gained 20 points."), tol=0.01, unidade=("%", "%"),
               erros=[(15, "Essa é a taxa de erro. A acurácia é a parte que acertou.", "That is the error rate. Accuracy is the share it got right."), (0.85, "Certo como fração. Escreva em porcentagem: 85.", "Right as a fraction. Write it as a percentage: 85.")]),
    ], ("`predict_proba(X)[:, 1]` dá a chance da segunda classe de `classes_`. `fronteira(modelo, X)` pinta as regiões. Acurácia sempre ao lado da baseline.", "`predict_proba(X)[:, 1]` gives the chance of the second class in `classes_`. `boundary(model, X)` paints the regions. Accuracy always beside the baseline.")),
]

DESAFIO = licao(("Normal ou suspeita?", "Normal or suspicious?"), 9, [
    ideia(("A ilha das leituras normais", "The island of normal readings"), [
        ("A água boa do manguezal tem oxigênio e temperatura num meio-termo. Leitura suspeita é a que foge para **qualquer** lado: oxigênio baixo demais, alto demais, água quente ou fria demais.",
         "Healthy mangrove water has oxygen and temperature somewhere in the middle. A suspicious reading is one that strays in **any** direction: oxygen too low, too high, water too hot or too cold."),
        ("Quero a logística e o kNN com vários k, todos padronizados, comparados na validação. Fique com o melhor, desenhe a fronteira dele e abra o teste uma vez, com a baseline ao lado. As leituras são inventadas.",
         "I want logistic regression and kNN with several k values, all standardised, compared on validation. Keep the best, draw its boundary and open the test set once, with the baseline beside it. The readings are made up.")], quem="tavares"),
], [
    codigo(("Compare os candidatos na **validação**, escolha o melhor, pinte a fronteira dele e meça o teste uma vez.", "Compare the candidates on **validation**, pick the best, paint its boundary and score the test set once."),
           '''import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(13)
oxigenio = rng.uniform(2, 11, 150).round(1)  # mg/L, dados inventados || mg/L, made-up data
temperatura = rng.uniform(22, 34, 150).round(1)
distancia = ((oxigenio - 6.5) / 2.5) ** 2 + ((temperatura - 28) / 3.5) ** 2  # longe do meio-termo || far from the middle
rotulo = np.where(distancia + rng.normal(0, 0.3, 150) > 1, "suspeita", "normal")
leituras = np.column_stack([oxigenio, temperatura])
x_treino, y_treino = leituras[:90], rotulo[:90]
x_val, y_val = leituras[90:120], rotulo[90:120]
x_teste, y_teste = leituras[120:], rotulo[120:]

candidatos = {"logistica": make_pipeline(StandardScaler(), LogisticRegression())}
for k in [1, 3, 5, 9, 15]:
    candidatos[f"knn_{k}"] = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k))

notas = {}
for nome, modelo in candidatos.items():
    modelo.fit(x_treino, y_treino)
    notas[nome] = modelo.score(___, ___)
escolhido = max(notas, key=notas.get)
print("«validação|validation»:", {n: round(v, 2) for n, v in notas.items()}, "| «escolhido|chosen»:", escolhido)

final = candidatos[escolhido]
nota_teste = final.score(x_teste, y_teste)  # o teste, uma vez só || the test set, once only
nota_base = DummyClassifier(strategy="most_frequent").fit(x_treino, y_treino).score(x_teste, y_teste)
print("«teste|test»:", round(nota_teste, 2), "| baseline:", round(nota_base, 2))

fronteira(___, x_treino)
plotar(x_treino, classes=y_treino)''',
           '''import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(13)
oxigenio = rng.uniform(2, 11, 150).round(1)  # mg/L, dados inventados || mg/L, made-up data
temperatura = rng.uniform(22, 34, 150).round(1)
distancia = ((oxigenio - 6.5) / 2.5) ** 2 + ((temperatura - 28) / 3.5) ** 2  # longe do meio-termo || far from the middle
rotulo = np.where(distancia + rng.normal(0, 0.3, 150) > 1, "suspeita", "normal")
leituras = np.column_stack([oxigenio, temperatura])
x_treino, y_treino = leituras[:90], rotulo[:90]
x_val, y_val = leituras[90:120], rotulo[90:120]
x_teste, y_teste = leituras[120:], rotulo[120:]

candidatos = {"logistica": make_pipeline(StandardScaler(), LogisticRegression())}
for k in [1, 3, 5, 9, 15]:
    candidatos[f"knn_{k}"] = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=k))

notas = {}
for nome, modelo in candidatos.items():
    modelo.fit(x_treino, y_treino)
    notas[nome] = modelo.score(x_val, y_val)
escolhido = max(notas, key=notas.get)
print("«validação|validation»:", {n: round(v, 2) for n, v in notas.items()}, "| «escolhido|chosen»:", escolhido)

final = candidatos[escolhido]
nota_teste = final.score(x_teste, y_teste)  # o teste, uma vez só || the test set, once only
nota_base = DummyClassifier(strategy="most_frequent").fit(x_treino, y_treino).score(x_teste, y_teste)
print("«teste|test»:", round(nota_teste, 2), "| baseline:", round(nota_base, 2))

fronteira(final, x_treino)
plotar(x_treino, classes=y_treino)''',
           [('escolhido != "knn_1"', "Com notas de treino, o k = 1 sempre vence (100%). Meça na validação: `modelo.score(x_val, y_val)`.", "With training scores, k = 1 always wins (100%). Measure on validation: `model.score(X_val, y_val)`."),
            ('escolhido == "knn_5" and _perto(notas["logistica"], 0.667, 0.02)', "As notas não batem com a validação. Use `x_val` e `y_val`, nessa ordem.", "The scores do not match validation. Use `X_val` and `y_val`, in that order."),
            ('len(_camadas) == 2 and _camadas[0]["«tipo|tipo»"] == "regiao"', "Falta pintar a fronteira do escolhido: `fronteira(final, x_treino)`.", "The chosen model's boundary still needs painting: `boundary(final, X_train)`."),
            ('re.search(r"fronteira\\((final|candidatos\\[escolhido\\])", _codigo)', "A fronteira na prancha precisa ser a do modelo escolhido: `fronteira(final, x_treino)`.", "The boundary on the board must be the chosen model's: `boundary(final, X_train)`."),
            ('_perto(nota_teste, 0.9, 0.02) and nota_teste > nota_base', "O modelo final, medido uma vez no teste, deveria ganhar da baseline.", "The final model, scored once on the test set, should beat the baseline.")],
           [("Em qual pilha os candidatos são comparados, e qual modelo vai para a prancha?", "On which pile are the candidates compared, and which model goes on the board?"), ("`score(x_val, y_val)` dentro do laço; `fronteira(final, x_treino)` no fim.", "`score(X_val, y_val)` inside the loop; `boundary(final, X_train)` at the end."),
            ("Para escolher entre árvores: `notas[p] = arvore.score(x_val, y_val)` e depois `max(notas, key=notas.get)`.", "To choose between trees: `scores[d] = tree.score(X_val, y_val)` and then `max(scores, key=scores.get)`.")],
           ("O kNN com k = 5 venceu na validação (93%); a logística ficou em 67%, empatada com quem chuta sempre a classe mais comum. No teste, aberto uma vez: 90% contra 70% da baseline. Na prancha, a região normal é uma ilha no meio do mapa.", "kNN with k = 5 won on validation (93%); logistic regression scored 67%, tied with always guessing the most common class. On the test set, opened once: 90% against 70% for the baseline. On the board, the normal region is an island in the middle of the map."),
           pacotes=["sklearn"], pecas=["x_val", "y_val", "final", "x_treino", "x_teste"],
           painel={"eixos": {"x": P("oxigênio (mg/L)", "oxygen (mg/L)"), "y": P("temperatura da água (°C)", "water temperature (°C)")}}),
    escolha(("Por que a logística perdeu feio nesta missão?", "Why did logistic regression lose so badly in this mission?"), [
        op("As normais formam uma ilha, e uma reta só não cerca uma ilha", "Normal readings form an island, and one line cannot fence an island", "Isso. A logística corta o mapa em dois lados; aqui as suspeitas ficam em volta, de todos os lados.", "Yes. Logistic regression cuts the map into two sides; here the suspicious readings surround it on every side.", True),
        op("Porque faltou padronizar as colunas antes de treinar a logística", "Because the columns were not standardised before training it", "Ela foi padronizada no pipeline. Escala não transforma reta em curva.", "It was standardised in the pipeline. Scale does not turn a line into a curve."),
        op("Porque a logística precisa de bem mais leituras para aprender", "Because logistic regression needs far more readings to learn", "Com mil vezes mais leituras, a fronteira continuaria reta.", "With a thousand times more readings, the boundary would still be straight."),
        op("Porque a logística só funciona quando as classes têm o mesmo tamanho", "Because logistic regression only works when the classes are the same size", "Ela lida com classes de tamanhos diferentes. O problema é o formato da fronteira.", "It handles classes of different sizes. The problem is the shape of the boundary.")],
        [("Que formato tem a região das leituras normais na prancha?", "What shape is the region of normal readings on the board?"), ("A fronteira da logística é sempre uma reta; o kNN acompanha qualquer formato.", "The logistic boundary is always a straight line; kNN follows any shape."),
         ("Para separar o miolo de uma pizza da borda, uma faca reta não basta: é preciso um corte redondo.", "To separate a pizza's middle from its crust, one straight knife cut is not enough: you need a round cut.")],
        ("Nem todo erro é sobreajuste: aqui a logística **subajusta**, porque a forma dos dados pede uma fronteira curva.", "Not every error is overfitting: here logistic regression **underfits**, because the shape of the data calls for a curved boundary.")),
    escolha(("Fim do Ato 1. Qual explicação descreve melhor o raciocínio desta missão?", "End of Act 1. Which explanation best describes the reasoning in this mission?"), [
        op("Comparei na validação, o kNN com k = 5 cercou a ilha e o teste foi aberto uma vez, com a baseline ao lado",
           "I compared on validation, kNN with k = 5 fenced the island, and the test was opened once, beside the baseline",
           "Isso. Escolha na validação, fronteira que combina com os dados e teste usado uma vez: é o ciclo do Ato 1 inteiro.", "Yes. Choosing on validation, a boundary that fits the data and a test used once: that is the whole Act 1 cycle.", True),
        op("Escolhi o kNN com k = 1, que acertou 100% do treino, porque acertar tudo no treino prova que o modelo aprendeu",
           "I picked kNN with k = 1, which scored 100% on training, because getting all training right proves the model learned",
           "100% no treino com k = 1 é garantido e não prova nada. Generalizar se mede na validação.", "100% on training with k = 1 is guaranteed and proves nothing. Generalisation is measured on validation."),
        op("Comparei os seis candidatos direto no teste e fiquei com o melhor, porque o teste é o número mais honesto que existe",
           "I compared all six candidates straight on the test set and kept the best, because the test is the most honest number there is",
           "Escolhido no teste, o teste vira validação e o número final fica otimista.", "Chosen on the test set, the test becomes validation and the final number turns optimistic."),
        op("Fiquei com a logística sem olhar a validação, porque o modelo mais simples sempre generaliza melhor que os outros",
           "I kept logistic regression without checking validation, because the simplest model always generalises better than the rest",
           "Simples é ótimo quando cabe nos dados. Aqui uma reta não cerca a ilha, e só a validação mostra isso.", "Simple is great when it fits the data. Here a line cannot fence the island, and only validation shows it.")],
        [("Qual explicação usa cada pilha de dados para o papel certo?", "Which explanation uses each pile of data for the right job?"), ("Treino ensina, validação escolhe, teste prova uma vez, baseline ao lado. E a fronteira tem que caber na forma dos dados.", "Training teaches, validation chooses, the test proves once, baseline beside it. And the boundary has to fit the shape of the data."),
         ("Na regressão de energia: o alpha foi escolhido na validação, e o MAE do teste foi relatado uma vez, ao lado da baseline.", "In the energy regression: alpha was chosen on validation, and the test MAE was reported once, beside the baseline.")],
        ("Esse é o raciocínio que atravessa o Ato 1: pergunta clara, dados bem divididos, colunas preparadas sem vazar, escolha na validação e teste usado uma vez.", "That is the reasoning that runs through Act 1: a clear question, well-split data, columns prepared without leaking, choice on validation and a test used once.")),
], ("Compare modelos na validação e olhe a fronteira: ela precisa caber na forma dos dados. O teste, com a baseline ao lado, fecha o relatório.", "Compare models on validation and look at the boundary: it has to fit the shape of the data. The test set, with the baseline beside it, closes the report."))
DESAFIO["entrega"] = P("A estação agora separa leituras normais de suspeitas com um kNN escolhido na validação, e o relatório mostra a fronteira, o teste e a baseline. Fim do Ato 1: a estação sabe descobrir. No Ato 2, vêm modelos mais fortes, como árvores e florestas.",
                       "The station now separates normal from suspicious readings with a kNN chosen on validation, and the report shows the boundary, the test and the baseline. End of Act 1: the station knows how to discover. In Act 2 come stronger models, such as trees and forests.")
