"""Mundo 06 · Trees: árvores de decisão (cortes, Gini, profundidade) e florestas (bagging, importância com cuidado)."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"salinidade": "salinity", "floracao": "bloom", "ruido": "noise", "profundidade": "depth", "profundidades": "depths", "arvore": "tree",
           "floresta": "forest", "ficha": "record_id", "importancias": "importances", "permutacao": "permutation", "nitrato": "nitrate", "luz": "light",
           "risco": "risk", "teste_final": "final_test", "acc": "acc", "x_resto": "X_rest", "y_resto": "y_rest", "nomes": "names"})

MUNDO = {"numero": "06", "nome": "Trees", "lugar": "m06", "ato": 2,
         "titulo": P("A árvore das perguntas", "The tree of questions"),
         "abertura": P("Uma pergunta de sim ou não por vez, até chegar numa resposta. E depois, muitas árvores votando juntas.", "One yes-or-no question at a time, until an answer. And then, many trees voting together."),
         "competencia": P("Treinar árvores e florestas, controlar a profundidade e ler a importância dos atributos com cuidado", "Train trees and forests, control depth and read feature importance with care")}

LICOES = [
    licao(("Uma pergunta por vez", "One question at a time"), 4, [
        ideia(("A árvore das perguntas", "The tree of questions"), [
            ("Começa o Ato 2. A estação agora quer modelos que expliquem o que fazem. Uma **árvore de decisão** faz perguntas de sim ou não sobre um atributo por vez: “a folha tem mais de 8 cm?”.",
             "Act 2 begins. The station now wants models that explain what they do. A **decision tree** asks yes-or-no questions about one feature at a time: “is the leaf longer than 8 cm?”."),
            ("Cada resposta leva a outra pergunta, até uma **folha** da árvore, que dá a classe da maioria dos exemplos que chegaram ali.",
             "Each answer leads to another question, until a **leaf** of the tree, which gives the majority class of the examples that ended up there.")],
            termo=(("Corte (split)", "Split"), ("Uma pergunta do tipo “atributo ≤ valor?” que divide os exemplos em dois grupos. Em inglês, split.", "A question like “feature ≤ value?” that divides the examples into two groups."))),
        ideia(("Gini: quão misturado está", "Gini: how mixed it is"), [
            ("Para escolher o corte, a árvore mede a **impureza** de cada lado. A mais usada é o **Gini**: 1 menos a soma dos quadrados das proporções de cada classe.",
             "To choose the split, the tree measures the **impurity** of each side. The most used is **Gini**: 1 minus the sum of the squared proportions of each class."),
            ("Grupo puro (uma classe só): Gini 0. Metade de cada: Gini 0,5. A árvore testa vários cortes e fica com o que deixa os dois lados mais puros, na média ponderada pelo tamanho.",
             "Pure group (one class only): Gini 0. Half and half: Gini 0.5. The tree tries many splits and keeps the one that leaves both sides purest, averaged by size.")], quem="tavares",
            tabela={"colunas": [P("grupo", "group"), P("vermelhas", "red"), P("brancas", "white"), "Gini"],
                    "linhas": [["A", 10, 0, "0"], ["B", 5, 5, "0.5"], ["C", 8, 2, "0.32"]],
                    "legenda": P("Folhas de mangue em três grupos: quanto mais misturado, maior o Gini", "Mangrove leaves in three groups: the more mixed, the higher the Gini")}),
    ], [
        banca(("Escolha o primeiro corte: comprimento da folha para separar mangue-vermelho de mangue-branco. Chegue a no máximo 1 erro.", "Choose the first split: leaf length to separate red mangrove from white mangrove. Get to at most 1 error."),
              {"tipo": "corte", "pontos": [[3, "b"], [4, "b"], [4, "b"], [5, "b"], [6, "b"], [6, "b"], [7, "b"], [11, "b"], [9, "a"], [10, "a"], [10, "a"], [12, "a"], [13, "a"], [14, "a"]],
               "classes": {"a": P("mangue-vermelho", "red mangrove"), "b": P("mangue-branco", "white mangrove")}, "eixo": P("comprimento da folha (cm)", "leaf length (cm)"),
               "passo": 1, "inicial": 5, "meta": {"erros_max": 1}},
              [("Onde as brancas acabam e as vermelhas começam?", "Where do the white leaves end and the red ones begin?"), ("Cada lado do corte vota na sua maioria. Um bom corte deixa cada lado quase todo de uma classe só.", "Each side of the split votes for its majority. A good split leaves each side almost all one class."), ("Com alturas 150, 155, 160 (crianças) e 175, 180 (adultos), o corte vai entre 160 e 175.", "With heights 150, 155, 160 (children) and 175, 180 (adults), the split goes between 160 and 175.")],
              ("O corte em 8 cm erra só a folha branca de 11 cm. Tentar acertá-la com um corte só estragaria o resto: ela fica para uma pergunta mais funda, ou é só ruído.", "The split at 8 cm only misses the 11 cm white leaf. Trying to catch it with a single split would ruin the rest: it is left for a deeper question, or it is just noise."),
              previsao=(("Antes de mexer: onde você acha que fica o melhor corte?", "Before moving it: where do you think the best split is?"),
                        [("Entre 7 e 9 cm, onde as classes trocam", "Between 7 and 9 cm, where the classes switch"), ("Em 11 cm, para isolar a folha branca grande", "At 11 cm, to isolate the big white leaf"), ("Na média de todos os comprimentos", "At the mean of all lengths")], 0,
                        ("A troca de classe acontece entre 7 e 9 cm. A folha de 11 cm é uma exceção: um corte nela erraria várias vermelhas.", "The class switch happens between 7 and 9 cm. The 11 cm leaf is an exception: a split there would miss several red ones."))),
        numero(("Um galho da árvore recebeu 6 folhas vermelhas e 2 brancas. Qual é o **Gini** desse grupo?", "A branch of the tree received 6 red leaves and 2 white ones. What is the **Gini** of this group?"), 0.375,
               [("Quais são as proporções de cada classe nesse grupo?", "What are the proportions of each class in this group?"), ("Gini = 1 − (p₁² + p₂²). Aqui p₁ = 6/8 e p₂ = 2/8.", "Gini = 1 − (p₁² + p₂²). Here p₁ = 6/8 and p₂ = 2/8."), ("Com 3 de uma classe e 1 da outra: 1 − (0,75² + 0,25²) = 1 − 0,625 = 0,375. Confira se o seu caso dá a mesma proporção.", "With 3 of one class and 1 of the other: 1 − (0.75² + 0.25²) = 1 − 0.625 = 0.375. Check whether your case has the same proportion.")],
               ("6/8 = 0,75 e 2/8 = 0,25. 1 − (0,5625 + 0,0625) = 0,375. Um grupo bem misturado ainda, mas longe do pior caso (0,5).", "6/8 = 0.75 and 2/8 = 0.25. 1 − (0.5625 + 0.0625) = 0.375. Still a fairly mixed group, but far from the worst case (0.5)."), tol=0.005,
               erros=[(0.625, "Essa é a soma dos quadrados. O Gini é 1 menos ela.", "That is the sum of squares. Gini is 1 minus it."), (0.25, "Essa é a fração de brancas. O Gini usa as proporções ao quadrado.", "That is the share of white leaves. Gini uses the squared proportions."), (0.5, "0,5 é o Gini de um grupo meio a meio. Aqui são 6 contra 2.", "0.5 is the Gini of a half-and-half group. Here it is 6 against 2.")]),
        escolha(("São 12 folhas, 6 de cada espécie. Qual corte a árvore prefere?", "There are 12 leaves, 6 of each species. Which split does the tree prefer?"), [
            op("O que deixa 5 vermelhas e 0 brancas de um lado, e 1 vermelha e 6 brancas do outro", "The one leaving 5 red and 0 white on one side, 1 red and 6 white on the other", "Isso: os dois lados ficam quase puros, então o Gini médio é o menor.", "Yes: both sides end up almost pure, so the average Gini is the lowest.", True),
            op("O que deixa 3 vermelhas e 3 brancas de cada lado, dividindo as folhas em duas metades iguais", "The one leaving 3 red and 3 white on each side, splitting the leaves into two equal halves", "Metades do mesmo tamanho não ajudam: cada lado continua meio a meio, Gini 0,5.", "Halves of the same size do not help: each side stays half and half, Gini 0.5."),
            op("O que separa 1 folha sozinha de um lado e deixa as outras 11 misturadas do outro", "The one that puts 1 leaf alone on one side and leaves the other 11 mixed together", "Um lado puro com uma folha só quase não muda nada: o lado grande continua misturado.", "One pure side with a single leaf barely changes anything: the big side stays mixed."),
            op("Qualquer um: a árvore sorteia o corte e corrige depois", "Any of them: the tree picks at random and fixes it later", "A árvore não sorteia: testa os cortes possíveis e escolhe o de menor impureza.", "The tree does not pick at random: it tries the possible splits and chooses the one with the lowest impurity.")],
            [("Depois do corte, qual opção deixa cada lado com uma classe só, ou quase?", "After the split, which option leaves each side with one class, or nearly?"), ("A árvore minimiza o Gini médio dos dois lados, ponderado pelo número de exemplos.", "The tree minimises the average Gini of the two sides, weighted by the number of examples."), ("Separar 10 alunos em “fez a lição / não fez” prevê melhor a nota do que separar por ordem alfabética.", "Splitting 10 students into “did the homework / did not” predicts the grade better than splitting alphabetically.")],
            ("O melhor corte é o que mais reduz a mistura: lados puros, Gini baixo.", "The best split is the one that most reduces the mix: pure sides, low Gini.")),
    ], ("Uma **árvore de decisão** faz cortes “atributo ≤ valor?” e escolhe o que deixa os lados mais puros. **Gini** = 1 − Σp²: 0 é puro, 0,5 é meio a meio.", "A **decision tree** makes “feature ≤ value?” splits and picks the one that leaves the sides purest. **Gini** = 1 − Σp²: 0 is pure, 0.5 is half and half.")),

    licao(("Fundo demais", "Too deep"), 5, [
        ideia(("A árvore que decora", "The tree that memorises"), [
            ("Sem limite, a árvore continua cortando até cada folha ficar pura. No treino ela acerta 100%: decorou até o ruído, aquela folha de 11 cm que era exceção.",
             "With no limit, the tree keeps splitting until every leaf is pure. On training data it scores 100%: it memorised even the noise, like that 11 cm leaf that was an exception."),
            ("Fiz uma árvore sem limite: 100% no treino e 71% na validação. Com `max_depth=3`, 88% no treino e 85% na validação. A menor ganhou!",
             "I made a tree with no limit: 100% on training and 71% on validation. With `max_depth=3`, 88% on training and 85% on validation. The smaller one won!")], quem="nina",
            termo=(("Profundidade máxima (max_depth)", "Maximum depth (max_depth)"), ("Quantas perguntas seguidas a árvore pode fazer. Menos perguntas, árvore mais simples. Também existe min_samples_leaf: o mínimo de exemplos numa folha.", "How many questions in a row the tree can ask. Fewer questions, simpler tree. There is also min_samples_leaf: the minimum number of examples in a leaf."))),
        ideia(("Muitas árvores, um voto", "Many trees, one vote"), [
            ("Uma árvore funda muda muito se você trocar alguns exemplos. Ideia do **bagging**: treine várias árvores, cada uma num sorteio com reposição dos exemplos, e faça elas votarem.",
             "A deep tree changes a lot if you swap a few examples. The idea of **bagging**: train many trees, each on a sample drawn with replacement, and let them vote."),
            ("A **floresta aleatória** (random forest) vai além: em cada corte, cada árvore só pode olhar um sorteio dos atributos. As árvores erram de jeitos diferentes, e no voto os erros se cancelam. O **boosting** é outro jeito de juntar árvores: cada nova árvore corrige os erros das anteriores.",
             "A **random forest** goes further: at each split, each tree may only look at a random subset of the features. The trees make different mistakes, and in the vote the mistakes cancel out. **Boosting** is another way to combine trees: each new tree fixes the errors of the previous ones.")],
            termo=(("Bagging", "Bagging"), ("Bootstrap aggregating: treinar vários modelos em sorteios com reposição dos dados e juntar as respostas por voto ou média.", "Bootstrap aggregating: training several models on samples drawn with replacement and combining their answers by vote or average."))),
    ], [
        banca(("Cada linha é uma árvore treinada na estação (a baseline é 60%). Diga o que está acontecendo.", "Each row is a tree trained at the station (the baseline is 60%). Say what is going on."),
              {"tipo": "classificar", "categorias": [{"id": "over", "texto": P("Decorou (overfitting)", "Memorised (overfitting)")}, {"id": "under", "texto": P("Simples demais (underfitting)", "Too simple (underfitting)")}, {"id": "ok", "texto": P("Equilibrada", "Balanced")}], "itens": [
                  {"texto": P("Sem limite de profundidade: treino 100%, validação 70%", "No depth limit: training 100%, validation 70%"), "certa": "over", "fb": P("Treino perfeito e validação bem pior: decorou o treino.", "Perfect training and much worse validation: it memorised the training set.")},
                  {"texto": P("`max_depth=1`: treino 62%, validação 61%", "`max_depth=1`: training 62%, validation 61%"), "certa": "under", "fb": P("Treino e validação baixos, quase na baseline: uma pergunta só não basta.", "Training and validation both low, close to the baseline: one question is not enough.")},
                  {"texto": P("`max_depth=4`: treino 86%, validação 84%", "`max_depth=4`: training 86%, validation 84%"), "certa": "ok", "fb": P("Bem acima da baseline e com treino e validação próximos.", "Well above the baseline, with training and validation close together.")},
                  {"texto": P("`min_samples_leaf=1` e 30 níveis: treino 99%, validação 66%", "`min_samples_leaf=1` and 30 levels: training 99%, validation 66%"), "certa": "over", "fb": P("Folhas com um exemplo só: cada folha decora uma ficha.", "Leaves with a single example: each leaf memorises one record.")},
                  {"texto": P("`max_depth=2` com alvo quase aleatório: treino 63%, validação 62%", "`max_depth=2` with a nearly random target: training 63%, validation 62%"), "certa": "under", "fb": P("Perto da baseline nos dois. Pode ser falta de informação nos dados, não só na árvore: aprofundar só ajuda se houver o que aprender.", "Close to the baseline on both. The data may lack information, not just the tree: going deeper only helps if there is something to learn.")}]},
              [("Compare o treino com a validação, e os dois com a baseline de 60%.", "Compare training with validation, and both with the 60% baseline."), ("Treino alto e validação baixa: decorou. Os dois baixos, perto da baseline: simples demais. Os dois altos e próximos: equilibrada.", "High training and low validation: memorised. Both low, near the baseline: too simple. Both high and close: balanced."), ("Um aluno que tira 10 nos exercícios que já viu e 5 na prova decorou. Um que tira 5 nos dois não estudou o suficiente.", "A student who gets 10 on exercises already seen and 5 on the exam memorised. One who gets 5 on both did not study enough.")],
              ("Nem toda árvore ruim está funda demais. Olhe treino, validação e baseline juntos antes de decidir para que lado mexer.", "Not every bad tree is too deep. Look at training, validation and baseline together before deciding which way to go."),
              previsao=(("Antes de separar: uma árvore com validação baixa sempre está funda demais?", "Before sorting: is a tree with low validation always too deep?"),
                        [("Não: pode estar rasa demais, ou o dado não ter informação", "No: it may be too shallow, or the data may lack information"), ("Sim: validação baixa é sempre overfitting", "Yes: low validation always means overfitting"), ("Só se o treino também for baixo", "Only if training is also low")], 0,
                        ("Validação baixa tem várias causas. O treino mostra qual: alto aponta decoreba, baixo aponta modelo simples ou dado fraco.", "Low validation has several causes. Training shows which: high points to memorising, low points to a simple model or weak data."))),
        numero(("A Nina testou várias profundidades. Validação: 1 → 68%, 2 → 81%, 3 → 86%, 4 → 87%, 6 → 84%, 12 → 77%. Treino: chega a 100% em 12. Qual **max_depth** você escolhe?", "Nina tried several depths. Validation: 1 → 68%, 2 → 81%, 3 → 86%, 4 → 87%, 6 → 84%, 12 → 77%. Training reaches 100% at 12. Which **max_depth** do you choose?"), 4,
               [("Qual número decide: o do treino ou o da validação?", "Which number decides: training or validation?"), ("Escolha a profundidade com a melhor validação. O treino sempre sobe com a profundidade.", "Choose the depth with the best validation. Training always goes up with depth."), ("Se k=3 dá 70% na validação e k=9 dá 74%, escolhe-se 9, mesmo que o treino de k=3 seja maior.", "If k=3 gives 70% on validation and k=9 gives 74%, you choose 9, even if k=3 has a higher training score.")],
               ("Profundidade 4: 87% na validação. Depois dela a árvore começa a decorar e a validação cai. (A 3 dá quase o mesmo e é mais simples: também seria uma boa defesa.)", "Depth 4: 87% on validation. After that the tree starts memorising and validation drops. (Depth 3 is almost the same and simpler: also a defensible choice.)"), tol=0,
               erros=[(12, "Em 12 o treino é 100%, mas a validação caiu para 77%. O treino não decide.", "At 12 training is 100%, but validation fell to 77%. Training does not decide."), (3, "Quase! A 3 é mais simples e só 1 ponto abaixo, mas a melhor validação é a da 4.", "Almost! Depth 3 is simpler and only 1 point lower, but the best validation is at 4.")]),
        escolha(("Por que uma floresta de 30 árvores costuma ganhar de uma árvore funda sozinha?", "Why does a forest of 30 trees usually beat a single deep tree?"), [
            op("As árvores erram de jeitos diferentes e o voto cancela parte desses erros", "The trees make different mistakes and the vote cancels part of them", "Isso: sorteio de exemplos e de atributos deixa as árvores diferentes, e a média é mais estável.", "Yes: drawing examples and features makes the trees different, and the average is more stable.", True),
            op("Cada árvore da floresta é mais funda, então a floresta decora melhor o treino inteiro", "Each tree in the forest is deeper, so the forest memorises the whole training set better", "Decorar melhor o treino não é o objetivo. A força vem da diversidade, não da profundidade.", "Memorising training better is not the goal. The strength comes from diversity, not depth."),
            op("A floresta usa o conjunto de teste para escolher quais árvores entram no voto final", "The forest uses the test set to choose which trees take part in the final vote", "Nada disso: o teste nunca entra no treino. Cada árvore vê só um sorteio do treino.", "Not at all: the test set never enters training. Each tree only sees a sample of the training data."),
            op("30 árvores iguais dão um resultado 30 vezes mais preciso", "30 identical trees give a result 30 times more precise", "Árvores iguais votariam igual: não ganharia nada. O sorteio existe para elas serem diferentes.", "Identical trees would vote the same: nothing gained. The random sampling exists to make them different.")],
            [("Se todas as árvores fossem idênticas, o voto mudaria alguma coisa?", "If all the trees were identical, would the vote change anything?"), ("Bagging e sorteio de atributos fazem árvores diferentes. Erros que não se repetem se diluem na média.", "Bagging and feature sampling make different trees. Errors that do not repeat get diluted in the average."), ("Perguntar o peso de um boi a 30 pessoas e tirar a média costuma acertar mais do que o palpite de uma pessoa só.", "Asking 30 people to guess the weight of an ox and averaging usually beats any single guess.")],
            ("Floresta = árvores diferentes votando. A diversidade é o que reduz o erro.", "Forest = different trees voting. Diversity is what reduces the error.")),
    ], ("Árvore sem limite decora o treino: controle com `max_depth` e escolha pela validação. **Floresta**: muitas árvores diferentes (bagging + sorteio de atributos) votando.", "A tree with no limit memorises training data: control it with `max_depth` and choose by validation. **Forest**: many different trees (bagging + feature sampling) voting.")),

    licao(("Árvores em Python", "Trees in Python"), 7, [
        ideia(("O ritual de sempre", "The usual ritual"), [
            ("No scikit-learn, a árvore é `DecisionTreeClassifier` e a floresta é `RandomForestClassifier`. Mesmo ritual: cria, `fit`, `score`.",
             "In scikit-learn, the tree is `DecisionTreeClassifier` and the forest is `RandomForestClassifier`. Same ritual: create, `fit`, `score`."),
            ("A árvore não precisa de atributos na mesma escala: ela só compara cada atributo com um valor. Fixe `random_state` para o resultado não mudar a cada execução.",
             "Trees do not need features on the same scale: they only compare each feature with a value. Set `random_state` so the result does not change on every run.")],
            trecho=P('from sklearn.tree import DecisionTreeClassifier\n\narvore = DecisionTreeClassifier(max_depth=3, random_state=0)\narvore.fit(x_treino, y_treino)\narvore.score(x_val, y_val)',
                     'from sklearn.tree import DecisionTreeClassifier\n\ntree = DecisionTreeClassifier(max_depth=3, random_state=0)\ntree.fit(X_train, y_train)\ntree.score(X_val, y_val)')),
        ideia(("Importância, com cuidado", "Importance, with care"), [
            ("A floresta dá `feature_importances_`: quanto cada atributo reduziu a impureza. É útil, mas engana: favorece colunas com muitos valores diferentes, como um número de ficha, e divide o mérito entre colunas parecidas.",
             "A forest gives `feature_importances_`: how much each feature reduced impurity. It is useful, but misleading: it favours columns with many distinct values, like a record number, and splits the credit between similar columns."),
            ("Para conferir, use a **importância por permutação** na validação: embaralhe uma coluna e veja quanto a acurácia cai. E importância nunca prova causa.",
             "To check, use **permutation importance** on validation data: shuffle one column and see how much accuracy drops. And importance never proves cause.")], quem="tavares",
            termo=(("Importância por permutação", "Permutation importance"), ("Quanto o desempenho cai quando os valores de uma coluna são embaralhados. Medida em dados que o modelo não viu.", "How much performance drops when one column's values are shuffled. Measured on data the model has not seen."))),
    ], [
        codigo(("Treine árvores de várias profundidades nos dados de floração e compare treino e validação. Complete a profundidade e o `score` de validação.", "Train trees of several depths on the bloom data and compare training and validation. Fill in the depth and the validation `score`."),
               '''import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

# dados inventados: floração de algas quando a água é quente e pouco salgada, com 15% de ruído || made-up data: algae bloom when water is warm and not too salty, with 15% noise
rng = np.random.default_rng(6)
salinidade = rng.uniform(5, 35, 200)
temperatura = rng.uniform(20, 32, 200)
floracao = ((temperatura > 26) & (salinidade < 22)).astype(int)
ruido = rng.random(200) < 0.15
floracao[ruido] = 1 - floracao[ruido]
X = np.column_stack([salinidade, temperatura])
x_treino, x_val, y_treino, y_val = train_test_split(X, floracao, test_size=0.3, random_state=0)

profundidades = [1, 2, 3, 4, 6, 8, 12, 20]
acc_treino, acc_val = [], []
for profundidade in profundidades:
    arvore = DecisionTreeClassifier(max_depth=___, random_state=0)
    arvore.fit(x_treino, y_treino)
    acc_treino.append(arvore.score(x_treino, y_treino))
    acc_val.append(arvore.score(___, ___))

melhor = profundidades[int(np.argmax(acc_val))]
print("«melhor profundidade|best depth»:", melhor, "| «validação|validation»:", max(acc_val))
plotar(profundidades, acc_treino, tipo="linha", tinta="ambar", nome="«treino|training»")
plotar(profundidades, acc_val, tipo="linha", nome="«validação|validation»")''',
               '''import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

# dados inventados: floração de algas quando a água é quente e pouco salgada, com 15% de ruído || made-up data: algae bloom when water is warm and not too salty, with 15% noise
rng = np.random.default_rng(6)
salinidade = rng.uniform(5, 35, 200)
temperatura = rng.uniform(20, 32, 200)
floracao = ((temperatura > 26) & (salinidade < 22)).astype(int)
ruido = rng.random(200) < 0.15
floracao[ruido] = 1 - floracao[ruido]
X = np.column_stack([salinidade, temperatura])
x_treino, x_val, y_treino, y_val = train_test_split(X, floracao, test_size=0.3, random_state=0)

profundidades = [1, 2, 3, 4, 6, 8, 12, 20]
acc_treino, acc_val = [], []
for profundidade in profundidades:
    arvore = DecisionTreeClassifier(max_depth=profundidade, random_state=0)
    arvore.fit(x_treino, y_treino)
    acc_treino.append(arvore.score(x_treino, y_treino))
    acc_val.append(arvore.score(x_val, y_val))

melhor = profundidades[int(np.argmax(acc_val))]
print("«melhor profundidade|best depth»:", melhor, "| «validação|validation»:", max(acc_val))
plotar(profundidades, acc_treino, tipo="linha", tinta="ambar", nome="«treino|training»")
plotar(profundidades, acc_val, tipo="linha", nome="«validação|validation»")''',
               [('len(set(acc_treino)) > 1', "Todas as árvores deram o mesmo treino: use a variável do laço, `max_depth=profundidade`.", "Every tree got the same training score: use the loop variable, `max_depth=depth`."),
                ('acc_treino[-1] == 1.0', "A árvore mais funda deveria decorar o treino (100%). Confira o `max_depth=profundidade`.", "The deepest tree should memorise training (100%). Check `max_depth=depth`."),
                ('max(acc_val) < 0.99', "A validação deve usar `x_val` e `y_val`, não o treino.", "Validation must use `X_val` and `y_val`, not the training set."),
                ('melhor == 2', "A melhor validação deveria sair em profundidade 2. Confira o `score(x_val, y_val)`.", "The best validation should be at depth 2. Check `score(X_val, y_val)`."),
                ('len(_camadas) == 2', "Faltam as duas linhas na prancha.", "The board needs both lines.")],
               [("O que muda de uma volta do laço para a outra?", "What changes from one loop iteration to the next?"), ("`max_depth` recebe a profundidade da volta; a validação é `arvore.score(x_val, y_val)`.", "`max_depth` gets the depth of the iteration; validation is `tree.score(X_val, y_val)`."), ("Num laço `for k in [1, 3, 5]`, o modelo usa `n_neighbors=k`, não um número fixo.", "In a loop `for k in [1, 3, 5]`, the model uses `n_neighbors=k`, not a fixed number.")],
               ("A linha âmbar (treino) sobe até 100%. A de validação sobe até a profundidade 2 e depois desce: daí para frente, cada pergunta nova decora ruído.", "The amber line (training) climbs to 100%. The validation line climbs until depth 2 and then falls: from there on, each new question memorises noise."),
               pacotes=["sklearn"], pecas=["profundidade", "x_val, y_val", "x_treino, y_treino", "None"], painel={"eixos": {"x": P("max_depth", "max_depth"), "y": P("acurácia", "accuracy")}}),
        codigo(("A Nina colocou o número da ficha (sorteado) como atributo. Compare a importância da floresta com a importância por permutação na validação.", "Nina added the record number (random) as a feature. Compare the forest's importance with permutation importance on validation."),
               '''import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(6)
salinidade = rng.uniform(5, 35, 200)
temperatura = rng.uniform(20, 32, 200)
floracao = ((temperatura > 26) & (salinidade < 22)).astype(int)
ruido = rng.random(200) < 0.15
floracao[ruido] = 1 - floracao[ruido]
ficha = rng.permutation(200)  # número da ficha: não tem nada a ver com a floração || record number: has nothing to do with the bloom
X = np.column_stack([salinidade, temperatura, ficha])
nomes = ["salinidade", "temperatura", "ficha"]
x_treino, x_val, y_treino, y_val = train_test_split(X, floracao, test_size=0.3, random_state=0)

floresta = RandomForestClassifier(n_estimators=30, random_state=0)
floresta.fit(x_treino, y_treino)

importancias = floresta.___
permutacao = permutation_importance(floresta, ___, ___, n_repeats=5, random_state=0).importances_mean

for n, a, b in zip(nomes, importancias, permutacao):
    print(n, round(a, 3), round(b, 3))
plotar(nomes, importancias, tipo="barras", tinta="ambar", nome="«impureza|impurity»")
plotar(nomes, permutacao, tipo="barras", nome="«permutação|permutation»")''',
               '''import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(6)
salinidade = rng.uniform(5, 35, 200)
temperatura = rng.uniform(20, 32, 200)
floracao = ((temperatura > 26) & (salinidade < 22)).astype(int)
ruido = rng.random(200) < 0.15
floracao[ruido] = 1 - floracao[ruido]
ficha = rng.permutation(200)  # número da ficha: não tem nada a ver com a floração || record number: has nothing to do with the bloom
X = np.column_stack([salinidade, temperatura, ficha])
nomes = ["salinidade", "temperatura", "ficha"]
x_treino, x_val, y_treino, y_val = train_test_split(X, floracao, test_size=0.3, random_state=0)

floresta = RandomForestClassifier(n_estimators=30, random_state=0)
floresta.fit(x_treino, y_treino)

importancias = floresta.feature_importances_
permutacao = permutation_importance(floresta, x_val, y_val, n_repeats=5, random_state=0).importances_mean

for n, a, b in zip(nomes, importancias, permutacao):
    print(n, round(a, 3), round(b, 3))
plotar(nomes, importancias, tipo="barras", tinta="ambar", nome="«impureza|impurity»")
plotar(nomes, permutacao, tipo="barras", nome="«permutação|permutation»")''',
               [('_usa(_codigo, "feature_importances_")', "A importância da floresta fica em `floresta.feature_importances_` (com o `_` no fim).", "The forest's importance is in `forest.feature_importances_` (with the `_` at the end)."),
                ('_perto(sum(importancias), 1.0)', "As importâncias da floresta somam 1. Confira o atributo.", "The forest's importances add up to 1. Check the attribute."),
                ('permutacao[2] < 0.05 and permutacao[0] > 0.1', "A permutação deve ser medida na validação: `x_val, y_val`.", "Permutation must be measured on validation: `X_val, y_val`."),
                ('importancias[2] > 0.1', "Não mude os dados: a ficha precisa continuar como terceira coluna.", "Do not change the data: the record number must stay as the third column.")],
               [("Qual atributo de um modelo treinado termina com `_` e guarda a importância?", "Which attribute of a trained model ends with `_` and holds the importance?"), ("`feature_importances_` vem do treino; `permutation_importance(modelo, X, y)` deve receber dados que o modelo não viu.", "`feature_importances_` comes from training; `permutation_importance(model, X, y)` should get data the model has not seen."), ("Para avaliar uma prova, use questões novas, não as que o aluno já treinou: `x_val, y_val`.", "To grade an exam, use new questions, not the ones the student practised: `X_val, y_val`.")],
               ("A ficha leva uns 24% da importância por impureza, porque tem 200 valores diferentes para cortar. Na permutação, perto de zero: embaralhar a ficha não muda nada. Ruído decorado parece importante.", "The record number takes about 24% of the impurity importance, because it has 200 distinct values to split on. With permutation, close to zero: shuffling it changes nothing. Memorised noise looks important."),
               pacotes=["sklearn"], pecas=["feature_importances_", "x_val, y_val", "x_treino, y_treino", "predict_proba"]),
        escolha(("O relatório da Nina diz: “a ficha tem importância 0,24, então o número da ficha influencia a floração”. O que responder?", "Nina's report says: “the record number has importance 0.24, so the record number influences the bloom”. How do you reply?"), [
            op("A importância por impureza infla colunas de muitos valores; a permutação mostra quase zero", "Impurity importance inflates many-valued columns; permutation shows nearly zero", "Isso: a floresta decorou ruído na ficha. A permutação na validação desmente.", "Yes: the forest memorised noise in the record number. Permutation on validation refutes it.", True),
            op("Está certo: acima de 0,2, a coluna fica no modelo", "It is right: above 0.2, the column stays in the model", "Não existe esse corte mágico. E aqui a coluna é um número sorteado.", "There is no such magic threshold. And here the column is a random number."),
            op("Só faltou treinar mais árvores; com 500 árvores a importância da ficha passaria a ser zero", "Only more trees were missing; with 500 trees the record number's importance would drop to zero", "Mais árvores não corrigem o viés da importância por impureza.", "More trees do not fix the bias of impurity importance."),
            op("A importância mostra causa e efeito, então a estação deve estudar como a ficha muda a água", "Importance shows cause and effect, so the station should study how the record number changes the water", "Importância nunca prova causa, e um número de ficha não muda a água.", "Importance never proves cause, and a record number does not change the water.")],
            [("Faz sentido o número da ficha influenciar algas? O que a permutação disse?", "Does it make sense for the record number to influence algae? What did permutation say?"), ("Importância por impureza favorece colunas com muitos valores distintos. Confirme com permutação em dados não vistos.", "Impurity importance favours columns with many distinct values. Confirm with permutation on unseen data."), ("Se o CPF de um cliente aparece como “importante” para prever compras, o modelo decorou clientes, não aprendeu um padrão.", "If a customer's ID number shows up as “important” for predicting purchases, the model memorised customers, it did not learn a pattern.")],
            ("Importância por impureza é um palpite inicial. Confirme com permutação na validação, e nunca leia como causa.", "Impurity importance is a first hint. Confirm with permutation on validation, and never read it as cause.")),
    ], ("`DecisionTreeClassifier(max_depth=...)` e `RandomForestClassifier(n_estimators=...)`. `feature_importances_` engana com colunas de muitos valores: confira com `permutation_importance` na validação.", "`DecisionTreeClassifier(max_depth=...)` and `RandomForestClassifier(n_estimators=...)`. `feature_importances_` misleads with many-valued columns: check with `permutation_importance` on validation.")),
]

DESAFIO = licao(("A árvore e a floresta", "The tree and the forest"), 9, [
    ideia(("O pedido do Dr. Tavares", "Dr. Tavares's request"), [
        ("Quero prever floração de algas com quatro medições: temperatura, salinidade, nitrato e luz. Monte primeiro uma árvore de decisão, depois uma floresta, e compare as duas na validação, com a baseline ao lado.",
         "I want to predict algae blooms from four measurements: temperature, salinity, nitrate and light. First build a decision tree, then a forest, and compare both on validation, with the baseline beside them."),
        ("O teste fica guardado. Só o modelo escolhido pela validação vai até ele, uma vez.", "The test set stays locked away. Only the model chosen on validation goes to it, once.")], quem="tavares"),
], [
    codigo(("Complete a floresta (entre 10 e 50 árvores), o `score` dela na validação e a escolha do modelo que vai ao teste.", "Fill in the forest (between 10 and 50 trees), its validation `score` and the choice of the model that goes to the test."),
           '''import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# 300 coletas inventadas || 300 made-up samples
rng = np.random.default_rng(17)
n = 300
temperatura = rng.normal(27, 2.5, n)
salinidade = rng.normal(20, 6, n)
nitrato = rng.gamma(2, 1.5, n)
luz = rng.uniform(0, 10, n)
risco = 0.8 * (temperatura - 27) - 0.25 * (salinidade - 20) + 0.9 * (nitrato - 3) + 0.3 * (luz - 5)
floracao = (risco + rng.normal(0, 1.2, n) > 0).astype(int)
X = np.column_stack([temperatura, salinidade, nitrato, luz])

# teste separado primeiro; depois treino e validação || test split off first; then training and validation
x_resto, x_teste, y_resto, y_teste = train_test_split(X, floracao, test_size=0.2, random_state=0)
x_treino, x_val, y_treino, y_val = train_test_split(x_resto, y_resto, test_size=0.25, random_state=0)

base = DummyClassifier(strategy="most_frequent").fit(x_treino, y_treino).score(x_val, y_val)

arvore = DecisionTreeClassifier(max_depth=4, random_state=0)
arvore.fit(x_treino, y_treino)
val_arvore = arvore.score(x_val, y_val)

floresta = RandomForestClassifier(n_estimators=___, random_state=0)
floresta.fit(x_treino, y_treino)
val_floresta = floresta.score(___, ___)

melhor = ___ if val_floresta > val_arvore else arvore
teste_final = melhor.score(x_teste, y_teste)  # o teste, uma vez só || the test, only once
print("baseline:", round(base, 3), "| «árvore|tree»:", round(val_arvore, 3), "| «floresta|forest»:", round(val_floresta, 3), "| «teste|test»:", round(teste_final, 3))''',
           '''import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# 300 coletas inventadas || 300 made-up samples
rng = np.random.default_rng(17)
n = 300
temperatura = rng.normal(27, 2.5, n)
salinidade = rng.normal(20, 6, n)
nitrato = rng.gamma(2, 1.5, n)
luz = rng.uniform(0, 10, n)
risco = 0.8 * (temperatura - 27) - 0.25 * (salinidade - 20) + 0.9 * (nitrato - 3) + 0.3 * (luz - 5)
floracao = (risco + rng.normal(0, 1.2, n) > 0).astype(int)
X = np.column_stack([temperatura, salinidade, nitrato, luz])

# teste separado primeiro; depois treino e validação || test split off first; then training and validation
x_resto, x_teste, y_resto, y_teste = train_test_split(X, floracao, test_size=0.2, random_state=0)
x_treino, x_val, y_treino, y_val = train_test_split(x_resto, y_resto, test_size=0.25, random_state=0)

base = DummyClassifier(strategy="most_frequent").fit(x_treino, y_treino).score(x_val, y_val)

arvore = DecisionTreeClassifier(max_depth=4, random_state=0)
arvore.fit(x_treino, y_treino)
val_arvore = arvore.score(x_val, y_val)

floresta = RandomForestClassifier(n_estimators=30, random_state=0)
floresta.fit(x_treino, y_treino)
val_floresta = floresta.score(x_val, y_val)

melhor = floresta if val_floresta > val_arvore else arvore
teste_final = melhor.score(x_teste, y_teste)  # o teste, uma vez só || the test, only once
print("baseline:", round(base, 3), "| «árvore|tree»:", round(val_arvore, 3), "| «floresta|forest»:", round(val_floresta, 3), "| «teste|test»:", round(teste_final, 3))''',
           [('10 <= floresta.n_estimators <= 50', "Use entre 10 e 50 árvores: o Python do navegador é lento, e isso já basta aqui.", "Use between 10 and 50 trees: browser Python is slow, and that is enough here."),
            ('val_floresta < 0.99', "O `score` da floresta deve ser na validação (`x_val, y_val`), não no treino.", "The forest's `score` must be on validation (`X_val, y_val`), not on training."),
            ('val_floresta > val_arvore > base', "A floresta deveria ganhar da árvore, e a árvore da baseline. Confira se a validação usa `x_val, y_val`.", "The forest should beat the tree, and the tree the baseline. Check that validation uses `X_val, y_val`."),
            ('melhor is floresta', "O modelo que vai ao teste é o de melhor validação: a floresta.", "The model that goes to the test is the one with the best validation: the forest."),
            ('"baseline" in _saida', "Não apague o `print` do relatório.", "Do not delete the report `print`.")],
           [("Qual dos dois modelos ganhou na validação? É esse que vai ao teste.", "Which of the two models won on validation? That one goes to the test."), ("Floresta: `RandomForestClassifier(n_estimators=30, random_state=0)`; validação: `floresta.score(x_val, y_val)`.", "Forest: `RandomForestClassifier(n_estimators=30, random_state=0)`; validation: `forest.score(X_val, y_val)`."), ("A escolha é como `melhor = a if nota_a > nota_b else b`: o nome do modelo, não um número.", "The choice is like `best = a if score_a > score_b else b`: the model's name, not a number.")],
           ("Baseline perto de 53%, árvore uns 73%, floresta acima de 80% na validação. O teste, usado uma vez, confirma a floresta perto de 80%.", "Baseline around 53%, tree about 73%, forest above 80% on validation. The test, used once, confirms the forest at around 80%."),
           pacotes=["sklearn"], pecas=["30", "x_val, y_val", "floresta", "x_teste, y_teste"]),
    escolha(("A Nina quer rodar a árvore e a floresta no teste e ficar com a que for melhor lá. O que o Dr. Tavares diria?", "Nina wants to run both the tree and the forest on the test set and keep whichever does better there. What would Dr. Tavares say?"), [
        op("Escolha na validação; o teste mede uma vez o escolhido, senão vira mais uma validação", "Choose on validation; the test checks the chosen one once, or it turns into validation", "Isso: escolher pelo teste torna o número do teste otimista.", "Yes: choosing by the test makes the test number optimistic.", True),
        op("Pode, desde que ela anote os dois resultados de teste no relatório final da estação", "She can, as long as she writes both test results in the station's final report", "Anotar não resolve: a escolha feita pelo teste já gastou o teste.", "Writing them down does not fix it: a choice made on the test has already spent it."),
        op("Melhor ainda: juntar treino, validação e teste e escolher pela acurácia no conjunto inteiro", "Even better: merge training, validation and test and choose by accuracy on the whole set", "Isso mede o modelo nos dados em que ele treinou: a floresta ganharia por decorar.", "That measures the model on data it trained on: the forest would win by memorising."),
        op("Tanto faz, porque floresta sempre ganha de árvore, então o teste nem precisa ser feito", "It does not matter, because forests always beat trees, so the test does not even need to run", "Nem sempre: em dados pequenos ou muito simples, uma árvore rasa pode empatar ou ganhar.", "Not always: on small or very simple data, a shallow tree can tie or win.")],
        [("Se o teste ajuda a escolher, ele ainda mede algo novo?", "If the test helps choose, does it still measure anything new?"), ("Validação escolhe; teste confirma, uma vez, no fim.", "Validation chooses; the test confirms, once, at the end."), ("Se o professor deixa refazer a prova até tirar 10, a nota final não mostra o que o aluno sabe.", "If the teacher lets you retake the exam until you get a 10, the final grade does not show what you know.")],
        ("Validação para escolher, teste para confirmar. Usar o teste para escolher é vazamento.", "Validation to choose, test to confirm. Using the test to choose is leakage.")),
], ("Árvore primeiro, floresta depois, as duas contra a baseline na validação. Só o escolhido vai ao teste, uma vez.", "Tree first, forest second, both against the baseline on validation. Only the chosen one goes to the test, once."))
DESAFIO["entrega"] = P("A estação tem um modelo de floração: uma floresta de 30 árvores, escolhida na validação e conferida no teste uma vez. A árvore rasa ficou no relatório, porque explica o raciocínio em poucas perguntas.", "The station has a bloom model: a forest of 30 trees, chosen on validation and checked on the test once. The shallow tree stayed in the report, because it explains the reasoning in a few questions.")
