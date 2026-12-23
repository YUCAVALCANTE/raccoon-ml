"""Mundo 07 · Margins: SVM (margem, vetores de suporte, C, escala) e kernels (RBF, gamma)."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"angulo": "angle", "raio": "radius", "alterada": "altered", "curvo": "curved", "reto": "straight", "gamas": "gammas", "rio": "river", "turbidez": "turbidity",
           "sem_escala": "unscaled", "margem": "margin", "val_reto": "val_straight", "val_curvo": "val_curved", "acc_treino": "acc_train"})

MUNDO = {"numero": "07", "nome": "Margins", "lugar": "m07", "ato": 2,
         "titulo": P("A rua mais larga", "The widest street"),
         "abertura": P("Entre duas classes cabem muitas retas. O SVM procura a que deixa a rua mais larga entre elas, e sabe dobrar a rua quando reta não basta.", "Many lines fit between two classes. An SVM looks for the one that leaves the widest street between them, and knows how to bend the street when a straight one will not do."),
         "competencia": P("Usar SVM e kernels, escalonar antes, e entender o que a margem, o C e o gamma representam", "Use SVMs and kernels, scale first, and understand what the margin, C and gamma represent")}

LICOES = [
    licao(("A rua entre as classes", "The street between classes"), 4, [
        ideia(("Muitas retas servem", "Many lines will do"), [
            ("A boia do canal mede água do rio e água do mar. Quando as duas classes se separam bem, dá para passar muitas retas entre elas. Qual escolher?",
             "The channel buoy measures river water and sea water. When the two classes separate well, many lines fit between them. Which one to pick?"),
            ("A **máquina de vetores de suporte** (SVM) escolhe a reta que deixa a **margem** mais larga: a rua vazia entre as classes. Rua larga tolera melhor um ponto novo que caia um pouco fora do lugar.",
             "The **support vector machine** (SVM) picks the line that leaves the widest **margin**: the empty street between the classes. A wide street copes better with a new point that lands a little out of place.")],
            termo=(("Margem", "Margin"), ("A distância entre a fronteira e os pontos mais próximos de cada classe. O SVM procura a maior possível.", "The distance between the boundary and the closest points of each class. The SVM looks for the largest one possible."))),
        ideia(("Só os da beira importam", "Only the ones at the kerb matter"), [
            ("Os pontos que encostam na beira da rua são os **vetores de suporte**. A fronteira depende só deles.",
             "The points that touch the edge of the street are the **support vectors**. The boundary depends only on them."),
            ("Então posso apagar os pontos lá longe e a reta nem se mexe? E se eu mexer num ponto da beira, a rua toda muda?",
             "So I can delete the points far away and the line does not even move? And if I move a point at the kerb, the whole street changes?")], quem="nina"),
    ], [
        banca(("O que muda a fronteira de um SVM linear já treinado, se você treinar de novo?", "What changes the boundary of a trained linear SVM, if you train it again?"),
              {"tipo": "classificar", "categorias": [{"id": "muda", "texto": P("Muda a fronteira", "Changes the boundary")}, {"id": "fica", "texto": P("Não muda nada", "Changes nothing")}], "itens": [
                  {"texto": P("Mover um vetor de suporte para dentro da rua", "Move a support vector into the street"), "certa": "muda", "fb": P("Os vetores de suporte seguram a rua: mexeu num, a fronteira se ajusta.", "The support vectors hold the street up: move one and the boundary adjusts.")},
                  {"texto": P("Apagar um ponto do mar bem longe da fronteira", "Delete a sea-water point far from the boundary"), "certa": "fica", "fb": P("Ponto longe da beira não é vetor de suporte: não pesa na fronteira.", "A point far from the kerb is not a support vector: it does not weigh on the boundary.")},
                  {"texto": P("Acrescentar uma leitura nova bem no meio da rua", "Add a new reading right in the middle of the street"), "certa": "muda", "fb": P("A rua estava vazia. Um ponto ali obriga a rua a mudar ou a aceitar um erro.", "The street was empty. A point there forces the street to change or to accept an error.")},
                  {"texto": P("Copiar duas vezes um ponto do rio já longe da beira", "Duplicate a river point that is already far from the kerb"), "certa": "fica", "fb": P("Cópias longe da beira continuam fora do cálculo.", "Copies far from the kerb stay out of the calculation.")},
                  {"texto": P("Passar a turbidez de NTU para milésimos de NTU (números 1000 vezes maiores)", "Change turbidity from NTU to thousandths of NTU (numbers 1000 times larger)"), "certa": "muda", "fb": P("O SVM mede distâncias. Esticar um eixo muda quais pontos ficam perto e a rua inteira.", "An SVM measures distances. Stretching one axis changes which points are close, and the whole street.")}]},
              [("Quais pontos seguram a rua?", "Which points hold the street up?"), ("A fronteira depende só dos vetores de suporte e das distâncias entre os pontos.", "The boundary depends only on the support vectors and on the distances between points."), ("Numa corda de varal, só os dois postes seguram. Tirar uma roupa do meio não mexe nos postes; mudar um poste de lugar muda a corda.", "On a clothesline, only the two posts hold it. Taking a shirt off the middle does not move the posts; moving a post moves the line.")],
              ("Pontos longe da rua não contam. Vetores de suporte, pontos novos na rua e a escala dos eixos contam.", "Points far from the street do not count. Support vectors, new points in the street and the scale of the axes do."),
              previsao=(("Antes de separar: quantos pontos de treino você acha que decidem a fronteira?", "Before sorting: how many training points do you think decide the boundary?"),
                        [("Poucos: os da beira da rua", "A few: the ones at the kerb"), ("Todos, cada um com o mesmo peso", "All of them, each with the same weight"), ("Só os da classe maior", "Only those of the larger class")], 0,
                        ("Só os vetores de suporte. Por isso o SVM ignora pontos fáceis e é sensível aos que ficam na beira.", "Only the support vectors. That is why the SVM ignores easy points and is sensitive to the ones at the kerb."))),
        numero(("Numa reta só (pH), a água do rio mais perto do mar está em 7,4 e a água do mar mais perto do rio está em 7,8. Onde o SVM põe a fronteira?", "On a single line (pH), the river water closest to the sea is at 7.4 and the sea water closest to the river is at 7.8. Where does the SVM put the boundary?"), 7.6,
               [("A rua mais larga deixa os dois lados com a mesma folga?", "Does the widest street leave the same room on both sides?"), ("A fronteira fica no meio dos dois vetores de suporte, um de cada classe.", "The boundary sits halfway between the two support vectors, one from each class."), ("Com a classe A até 10 e a classe B a partir de 20, a fronteira fica em 15 e a margem tem 5 de cada lado.", "With class A up to 10 and class B from 20, the boundary is at 15 and the margin is 5 on each side.")],
               ("No meio: 7,6. A rua vai de 7,4 a 7,8, com 0,2 de folga para cada lado. Os outros pontos nem entram na conta.", "Halfway: 7.6. The street runs from 7.4 to 7.8, with 0.2 of room on each side. The other points do not even enter the calculation."), tol=0.001, unidade=("pH", "pH"),
               erros=[(0.4, "Essa é a largura da rua. A pergunta é onde fica a fronteira.", "That is the width of the street. The question is where the boundary is."), (0.2, "Essa é a folga de cada lado. A fronteira é um valor de pH.", "That is the room on each side. The boundary is a pH value.")]),
        escolha(("O que é um **vetor de suporte**?", "What is a **support vector**?"), [
            op("Um ponto de treino na beira da rua, ou dentro dela, que define a fronteira", "A training point at the edge of the street, or inside it, that defines the boundary", "Isso: são os pontos que seguram a margem.", "Yes: they are the points that hold the margin up.", True),
            op("Uma seta da classe menor para a classe maior", "An arrow from the smaller class to the larger one", "Não existe essa seta. O nome vem dos pontos que sustentam a rua.", "There is no such arrow. The name comes from the points that support the street."),
            op("O ponto mais distante da fronteira, porque é o exemplo mais típico de cada classe", "The point farthest from the boundary, because it is the most typical example of each class", "É o contrário: os distantes não pesam. Os da beira é que decidem.", "It is the opposite: the far ones do not weigh in. The ones at the kerb decide."),
            op("A lista com a média de cada atributo, que o SVM calcula antes de procurar a reta", "The list with each feature's mean, which the SVM computes before looking for the line", "Médias não são vetores de suporte. O SVM nem usa a média para achar a rua.", "Means are not support vectors. The SVM does not even use the mean to find the street.")],
            [("Quais pontos você não pode apagar sem mudar a rua?", "Which points can you not delete without changing the street?"), ("Vetores de suporte são exemplos de treino que tocam a margem ou caem dentro dela.", "Support vectors are training examples that touch the margin or fall inside it."), ("Numa fila em ordem de altura, quem decide onde passa a linha entre “baixos” e “altos” são as pessoas do meio, não as das pontas.", "In a line of people sorted by height, the ones who decide where “short” ends and “tall” begins are those in the middle, not at the ends.")],
            ("Vetores de suporte: os poucos pontos de treino que definem a fronteira.", "Support vectors: the few training points that define the boundary.")),
    ], ("O SVM escolhe a fronteira com a **margem** mais larga. Só os **vetores de suporte** (pontos na beira ou dentro da rua) definem essa fronteira.", "The SVM picks the boundary with the widest **margin**. Only the **support vectors** (points at the edge of or inside the street) define it.")),

    licao(("C e escala", "C and scale"), 5, [
        ideia(("Margem macia", "Soft margin"), [
            ("Dados de verdade se misturam: sempre tem uma leitura do rio no meio do mar. O parâmetro **C** decide o preço de cada erro de treino.",
             "Real data overlaps: there is always a river reading in the middle of the sea. The **C** parameter sets the price of each training error."),
            ("**C pequeno**: erros baratos, rua larga, fronteira calma. **C grande**: erros caros, rua estreita que se contorce para acertar o treino, e pode decorar. Escolha C pela validação.",
             "**Small C**: cheap errors, wide street, calm boundary. **Large C**: expensive errors, a narrow street that twists to get training right, and may memorise. Choose C on validation.")],
            termo=(("C (regularização do SVM)", "C (SVM regularisation)"), ("Quanto custa cada ponto de treino do lado errado ou dentro da rua. C maior, menos tolerância, margem mais estreita.", "How much each training point on the wrong side or inside the street costs. Larger C, less tolerance, narrower margin."))),
        ideia(("A régua das unidades", "The ruler of units"), [
            ("O SVM mede distâncias. Turbidez vai de 0 a 200; pH, de 7 a 8,5. Sem ajuste, a turbidez manda em tudo e o pH, que separa as águas, quase não conta.",
             "An SVM measures distances. Turbidity goes from 0 to 200; pH, from 7 to 8.5. Without adjusting, turbidity rules everything and pH, which actually separates the waters, barely counts."),
            ("Padronize: subtraia a média e divida pelo desvio padrão (`StandardScaler`). E ajuste o escalonador só no treino, dentro de um **pipeline**, para a validação não vazar.",
             "Standardise: subtract the mean and divide by the standard deviation (`StandardScaler`). And fit the scaler on training data only, inside a **pipeline**, so validation does not leak.")], quem="tavares"),
    ], [
        escolha(("Com C = 1000, o SVM da Nina acerta 100% no treino e 74% na validação. Com C = 1, 89% e 87%. O que está acontecendo?", "With C = 1000, Nina's SVM gets 100% on training and 74% on validation. With C = 1, 89% and 87%. What is going on?"), [
            op("C alto deixou a rua estreita e torta para acertar cada ponto: decorou", "High C made the street narrow and twisted to get every point: it memorised", "Isso: erro caro demais faz a fronteira seguir o ruído do treino.", "Yes: errors that are too expensive make the boundary follow the training noise.", True),
            op("C alto deixou a rua mais larga, e rua larga sempre perde na validação para rua estreita", "High C made the street wider, and a wide street always loses to a narrow one on validation", "É o contrário: C alto estreita a rua. E rua larga costuma generalizar melhor.", "It is the opposite: high C narrows the street. And a wide street usually generalises better."),
            op("Os dois resultados são iguais na prática, então tanto faz qual C vai para o relatório", "Both results are the same in practice, so it does not matter which C goes into the report", "13 pontos de diferença na validação não são detalhe.", "A 13-point gap on validation is not a detail."),
            op("Faltou validação; com mais dados, C = 1000 venceria", "Too little validation; with more, C = 1000 would win", "Mais validação não transforma decoreba em acerto. O padrão é de overfitting.", "More validation does not turn memorising into skill. The pattern is overfitting.")],
            [("Treino perfeito e validação baixa: que padrão é esse?", "Perfect training and low validation: what pattern is that?"), ("C alto cobra caro cada erro de treino; a rua se estreita e se dobra em volta do ruído.", "High C charges a lot for each training error; the street narrows and bends around the noise."), ("É como uma árvore sem limite de profundidade: 100% no treino, pior fora dele.", "It is like a tree with no depth limit: 100% on training, worse outside it.")],
            ("C controla a troca entre rua larga e acerto no treino. Escolha pela validação.", "C controls the trade-off between a wide street and training accuracy. Choose it on validation.")),
        numero(("No treino, o pH tem média 7,6 e desvio padrão 0,2. Uma leitura nova tem pH 8,0. Quanto ela vale depois do `StandardScaler`?", "In training, pH has mean 7.6 and standard deviation 0.2. A new reading has pH 8.0. What is it worth after `StandardScaler`?"), 2,
               [("Quantos desvios padrão acima da média está 8,0?", "How many standard deviations above the mean is 8.0?"), ("z = (valor − média) / desvio padrão, usando a média e o desvio do treino.", "z = (value − mean) / standard deviation, using the training mean and deviation."), ("Com média 50 e desvio 10, o valor 65 vira (65 − 50) / 10 = 1,5.", "With mean 50 and deviation 10, the value 65 becomes (65 − 50) / 10 = 1.5.")],
               ("(8,0 − 7,6) / 0,2 = 2. Dois desvios acima da média: agora pH e turbidez falam na mesma régua.", "(8.0 − 7.6) / 0.2 = 2. Two deviations above the mean: now pH and turbidity speak on the same ruler."), tol=0.01,
               erros=[(0.4, "Você subtraiu a média, mas faltou dividir pelo desvio padrão.", "You subtracted the mean, but forgot to divide by the standard deviation."), (40, "Você dividiu pelo desvio mas não subtraiu a média.", "You divided by the deviation but did not subtract the mean.")]),
        escolha(("A Nina rodou `StandardScaler().fit(X)` em **todos** os dados e só depois separou treino e validação. Qual é o problema?", "Nina ran `StandardScaler().fit(X)` on **all** the data and only then split training and validation. What is the problem?"), [
            op("A média e o desvio usaram a validação: vazou informação e a nota fica otimista", "The mean and deviation used validation data: information leaked and the score is optimistic", "Isso: o escalonador é parte do modelo e só pode aprender com o treino.", "Yes: the scaler is part of the model and may only learn from training data.", True),
            op("Nenhum: escalonar é só trocar de unidade, então não importa quais linhas entram na média", "None: scaling just changes units, so it does not matter which rows go into the mean", "Importa: a média e o desvio carregam informação da validação para dentro do treino.", "It does: the mean and deviation carry validation information into training."),
            op("O SVM não aceita dados padronizados", "SVMs do not accept standardised data", "Pelo contrário: o SVM precisa de escala parecida entre os atributos.", "On the contrary: an SVM needs similar scales across features."),
            op("O certo seria padronizar só a validação, e deixar o treino com as unidades originais", "The right thing would be to standardise only validation, and leave training in original units", "Treino e validação precisam passar pela mesma transformação, ajustada no treino.", "Training and validation must go through the same transformation, fitted on training data.")],
            [("Os números da validação ajudaram a calcular a média usada no treino?", "Did the validation numbers help compute the mean used in training?"), ("Tudo que aprende com os dados (escalonador incluso) ajusta só no treino. Um pipeline faz isso sozinho.", "Anything that learns from data (the scaler included) is fitted on training only. A pipeline does this automatically."), ("Se a média da turma inclui a prova que ainda vai ser corrigida, a régua já sabe um pouco da resposta.", "If the class average includes the exam that has not been graded yet, the ruler already knows a bit of the answer.")],
            ("Escalonador ajustado só no treino, de preferência dentro de `make_pipeline(StandardScaler(), SVC())`.", "Scaler fitted on training only, preferably inside `make_pipeline(StandardScaler(), SVC())`.")),
    ], ("**C** pequeno: rua larga e tolerante; C grande: rua estreita que pode decorar. O SVM mede distâncias: **padronize** antes, ajustando o escalonador só no treino (pipeline).", "Small **C**: wide, tolerant street; large C: narrow street that may memorise. An SVM measures distances: **standardise** first, fitting the scaler on training only (pipeline).")),

    licao(("Kernels em Python", "Kernels in Python"), 7, [
        ideia(("Quando reta não basta", "When a line is not enough"), [
            ("Desvio de oxigênio e desvio de pH em relação ao normal: água alterada fica longe do centro em **qualquer** direção. Nenhuma reta separa um anel de um miolo.",
             "Oxygen deviation and pH deviation from normal: altered water sits far from the centre in **any** direction. No straight line separates a ring from a core."),
            ("O **kernel RBF** deixa o SVM fazer fronteiras curvas: cada ponto vira uma pequena colina de influência, e a fronteira passa onde as colinas das duas classes se equilibram.",
             "The **RBF kernel** lets the SVM draw curved boundaries: each point becomes a small hill of influence, and the boundary runs where the hills of the two classes balance out.")],
            termo=(("Kernel", "Kernel"), ("Uma medida de semelhança entre pontos que permite ao SVM fazer fronteiras curvas sem criar colunas novas à mão. O RBF é o mais usado.", "A similarity measure between points that lets the SVM draw curved boundaries without creating new columns by hand. RBF is the most used.")),
            trecho=P('from sklearn.svm import SVC\n\nmodelo = SVC(kernel="rbf", C=1, gamma=1)\nmodelo.fit(x_treino, y_treino)', 'from sklearn.svm import SVC\n\nmodel = SVC(kernel="rbf", C=1, gamma=1)\nmodel.fit(X_train, y_train)')),
        ideia(("Gamma: o alcance de cada ponto", "Gamma: each point's reach"), [
            ("**gamma** diz até onde vai a colina de cada ponto. Gamma pequeno: colinas largas, fronteira suave, quase reta. Gamma grande: colinas estreitas, ilhas em volta de cada ponto de treino.",
             "**gamma** says how far each point's hill reaches. Small gamma: wide hills, a smooth, almost straight boundary. Large gamma: narrow hills, islands around each training point."),
            ("Gamma grande demais decora; pequeno demais não dobra. Como o C, escolha pela validação.", "Gamma too large memorises; too small does not bend. Like C, choose it on validation.")], quem="tavares"),
    ], [
        codigo(("Compare um SVM reto com um curvo nos dados do anel e pinte a fronteira do curvo na prancha.", "Compare a straight SVM with a curved one on the ring data and paint the curved one's boundary on the board."),
               '''import numpy as np
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split

# desvios do normal (já na mesma escala): alterada = longe do centro || deviations from normal (already on the same scale): altered = far from the centre
rng = np.random.default_rng(7)
n = 160
angulo = rng.uniform(0, 2 * np.pi, n)
alterada = (rng.random(n) < 0.5).astype(int)
raio = np.where(alterada == 1, rng.normal(3, 0.5, n), rng.normal(1, 0.5, n))
X = np.column_stack([raio * np.cos(angulo), raio * np.sin(angulo)])
x_treino, x_val, y_treino, y_val = train_test_split(X, alterada, test_size=0.3, random_state=0)

reto = SVC(kernel="linear").fit(x_treino, y_treino)
curvo = SVC(kernel="___").fit(x_treino, y_treino)
val_reto = reto.score(x_val, y_val)
val_curvo = curvo.score(x_val, y_val)
print("«reto|straight»:", round(val_reto, 3), "| «curvo|curved»:", round(val_curvo, 3))

fronteira(___, X)
plotar(X[:, 0], X[:, 1], classes=alterada)''',
               '''import numpy as np
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split

# desvios do normal (já na mesma escala): alterada = longe do centro || deviations from normal (already on the same scale): altered = far from the centre
rng = np.random.default_rng(7)
n = 160
angulo = rng.uniform(0, 2 * np.pi, n)
alterada = (rng.random(n) < 0.5).astype(int)
raio = np.where(alterada == 1, rng.normal(3, 0.5, n), rng.normal(1, 0.5, n))
X = np.column_stack([raio * np.cos(angulo), raio * np.sin(angulo)])
x_treino, x_val, y_treino, y_val = train_test_split(X, alterada, test_size=0.3, random_state=0)

reto = SVC(kernel="linear").fit(x_treino, y_treino)
curvo = SVC(kernel="rbf").fit(x_treino, y_treino)
val_reto = reto.score(x_val, y_val)
val_curvo = curvo.score(x_val, y_val)
print("«reto|straight»:", round(val_reto, 3), "| «curvo|curved»:", round(val_curvo, 3))

fronteira(curvo, X)
plotar(X[:, 0], X[:, 1], classes=alterada)''',
               [('curvo.kernel == "rbf"', "O kernel que dobra a fronteira é o `\"rbf\"`.", "The kernel that bends the boundary is `\"rbf\"`."),
                ('val_curvo > 0.9 and val_reto < 0.75', "O curvo deveria passar de 90% na validação e o reto ficar perto do chute.", "The curved one should pass 90% on validation and the straight one stay near a guess."),
                ('len(_camadas) == 2 and _camadas[0]["«tipo|tipo»"] == "regiao"', "Falta pintar a fronteira: `fronteira(curvo, X)`.", "The boundary still needs painting: `boundary(curved, X)`."),
                ('len({v for lin in _camadas[0]["«grade|grade»"] for v in lin}) == 2 and _camadas[0]["«grade|grade»"][18][18] == "0"', "Pinte a fronteira do modelo curvo: o miolo deve sair como água normal.", "Paint the curved model's boundary: the core should come out as normal water.")],
               [("Qual kernel não é uma reta?", "Which kernel is not a straight line?"), ("`SVC(kernel=\"rbf\")` faz fronteiras curvas; `fronteira(modelo, X)` pinta as regiões de um modelo.", "`SVC(kernel=\"rbf\")` draws curved boundaries; `boundary(model, X)` paints a model's regions."), ("Para pintar um kNN: `fronteira(knn, X)`. Aqui o modelo que interessa é o `curvo`.", "To paint a kNN: `boundary(knn, X)`. Here the model you want is `curved`.")],
               ("O reto fica perto de 50%: nenhuma reta separa anel de miolo. O RBF desenha um círculo em volta da água normal e passa de 95%.", "The straight one stays near 50%: no line separates a ring from a core. The RBF draws a circle around the normal water and goes above 95%."),
               pacotes=["sklearn"], pecas=['"rbf"', '"linear"', "curvo", "reto"], painel={"eixos": {"x": P("desvio de oxigênio", "oxygen deviation"), "y": P("desvio de pH", "pH deviation")}}),
        codigo(("Agora varie o **gamma** do RBF e anote treino e validação. Complete o gamma e o `score` de validação.", "Now vary the RBF **gamma** and record training and validation. Fill in the gamma and the validation `score`."),
               '''import numpy as np
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(7)
n = 160
angulo = rng.uniform(0, 2 * np.pi, n)
alterada = (rng.random(n) < 0.5).astype(int)
raio = np.where(alterada == 1, rng.normal(3, 0.5, n), rng.normal(1, 0.5, n))
X = np.column_stack([raio * np.cos(angulo), raio * np.sin(angulo)])
x_treino, x_val, y_treino, y_val = train_test_split(X, alterada, test_size=0.3, random_state=0)

gamas = [0.01, 0.1, 1, 10, 100]
acc_treino, acc_val = [], []
for g in gamas:
    modelo = SVC(kernel="rbf", C=1, gamma=___)
    modelo.fit(x_treino, y_treino)
    acc_treino.append(modelo.score(x_treino, y_treino))
    acc_val.append(modelo.score(___, ___))

melhor = gamas[int(np.argmax(acc_val))]
print("«melhor gamma|best gamma»:", melhor)
plotar(np.log10(gamas), acc_treino, tipo="linha", tinta="ambar", nome="«treino|training»")
plotar(np.log10(gamas), acc_val, tipo="linha", nome="«validação|validation»")''',
               '''import numpy as np
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(7)
n = 160
angulo = rng.uniform(0, 2 * np.pi, n)
alterada = (rng.random(n) < 0.5).astype(int)
raio = np.where(alterada == 1, rng.normal(3, 0.5, n), rng.normal(1, 0.5, n))
X = np.column_stack([raio * np.cos(angulo), raio * np.sin(angulo)])
x_treino, x_val, y_treino, y_val = train_test_split(X, alterada, test_size=0.3, random_state=0)

gamas = [0.01, 0.1, 1, 10, 100]
acc_treino, acc_val = [], []
for g in gamas:
    modelo = SVC(kernel="rbf", C=1, gamma=g)
    modelo.fit(x_treino, y_treino)
    acc_treino.append(modelo.score(x_treino, y_treino))
    acc_val.append(modelo.score(x_val, y_val))

melhor = gamas[int(np.argmax(acc_val))]
print("«melhor gamma|best gamma»:", melhor)
plotar(np.log10(gamas), acc_treino, tipo="linha", tinta="ambar", nome="«treino|training»")
plotar(np.log10(gamas), acc_val, tipo="linha", nome="«validação|validation»")''',
               [('len(set(acc_treino)) > 1', "Todos os modelos deram o mesmo treino: use a variável do laço, `gamma=g`.", "Every model got the same training score: use the loop variable, `gamma=g`."),
                ('max(acc_val) < 0.99', "A validação deve usar `x_val, y_val`, não o treino.", "Validation must use `X_val, y_val`, not the training set."),
                ('melhor == 1', "O melhor gamma na validação deveria ser 1. Confira o `score(x_val, y_val)`.", "The best gamma on validation should be 1. Check `score(X_val, y_val)`."),
                ('acc_treino[-1] == 1.0 and acc_val[-1] < 0.7', "Com gamma 100 o treino deveria ser 100% e a validação despencar. Não mude a lista de gammas.", "With gamma 100 training should be 100% and validation should collapse. Do not change the list of gammas."),
                ('len(_camadas) == 2', "Faltam as duas linhas na prancha.", "The board needs both lines.")],
               [("O que muda de uma volta do laço para a outra?", "What changes from one loop iteration to the next?"), ("`gamma=g` usa o valor da volta; validação é `modelo.score(x_val, y_val)`.", "`gamma=g` uses the iteration's value; validation is `model.score(X_val, y_val)`."), ("No laço das árvores, era `max_depth=profundidade`. Aqui é o mesmo jeito, com o gamma.", "In the tree loop it was `max_depth=depth`. Here it is the same idea, with gamma.")],
               ("Gamma 0,01 quase não dobra (underfitting). Gamma 1 acerta o anel. Gamma 100 faz uma ilha em cada ponto: 100% no treino e validação perto do chute.", "Gamma 0.01 barely bends (underfitting). Gamma 1 nails the ring. Gamma 100 makes an island around every point: 100% on training and validation near a guess."),
               pacotes=["sklearn"], pecas=["g", "x_val, y_val", "x_treino, y_treino", "melhor"], painel={"eixos": {"x": P("log₁₀(gamma)", "log₁₀(gamma)"), "y": P("acurácia", "accuracy")}}),
        escolha(("Com gamma = 100 o treino deu 100% e a validação 58%. Como a fronteira deve estar na prancha?", "With gamma = 100 training scored 100% and validation 58%. What should the boundary look like on the board?"), [
            op("Pequenas ilhas em volta de cada ponto de treino, e o resto pintado de uma classe só", "Small islands around each training point, and the rest painted as a single class", "Isso: cada ponto só influencia a vizinhança imediata. Ponto novo cai fora das ilhas.", "Yes: each point only influences its immediate neighbourhood. A new point lands outside the islands.", True),
            op("Uma reta quase perfeita cortando o gráfico ao meio, como a do SVM com kernel linear", "An almost perfect straight line cutting the chart in half, like the linear-kernel SVM's", "Reta é o que sai com gamma muito pequeno, não muito grande.", "A straight line is what you get with a very small gamma, not a very large one."),
            op("Um círculo liso e bem redondo em volta do miolo, igual ao do melhor gamma da lista", "A smooth, round circle around the core, just like the one from the best gamma in the list", "Esse é o gamma 1. Com 100, a fronteira se quebra em pedacinhos.", "That is gamma 1. With 100, the boundary breaks into little pieces."),
            op("Nenhuma fronteira, porque com gamma alto o SVM para de usar os vetores de suporte", "No boundary at all, because with high gamma the SVM stops using support vectors", "Ele continua usando vetores de suporte. Aliás, quase todo ponto vira um.", "It still uses support vectors. In fact, almost every point becomes one.")],
            [("Gamma grande deixa a colina de cada ponto larga ou estreita?", "Does large gamma make each point's hill wide or narrow?"), ("Colinas estreitas: a fronteira contorna cada ponto de treino separadamente.", "Narrow hills: the boundary wraps around each training point separately."), ("É como um kNN com k = 1: perfeito no treino, cheio de ilhas, ruim em ponto novo.", "It is like a kNN with k = 1: perfect on training, full of islands, bad on new points.")],
            ("Gamma grande demais decora pontos; pequeno demais não dobra. A validação escolhe.", "Gamma too large memorises points; too small does not bend. Validation decides.")),
    ], ("`SVC(kernel=\"rbf\", C=..., gamma=...)` faz fronteiras curvas. **gamma** é o alcance de cada ponto: grande demais decora, pequeno demais não dobra. Escolha C e gamma pela validação.", "`SVC(kernel=\"rbf\", C=..., gamma=...)` draws curved boundaries. **gamma** is each point's reach: too large memorises, too small does not bend. Choose C and gamma on validation.")),
]

DESAFIO = licao(("A margem mais larga", "The widest margin"), 9, [
    ideia(("Rio ou mar?", "River or sea?"), [
        ("A boia do canal precisa dizer se a água que passa é do rio ou do mar. As duas classes se misturam, e a turbidez, que varia muito, quase não ajuda: o pH é que separa.",
         "The channel buoy needs to tell whether the passing water comes from the river or the sea. The two classes overlap, and turbidity, which varies a lot, barely helps: pH is what separates them."),
        ("Quero a fronteira com a **margem mais larga** entre as que têm a melhor validação. Rua larga aguenta melhor as leituras de amanhã.", "I want the boundary with the **widest margin** among those with the best validation. A wide street copes better with tomorrow's readings.")], quem="tavares"),
], [
    codigo(("Padronize dentro do pipeline, meça cada C na validação e escolha: melhor validação e, no empate, a margem mais larga.", "Standardise inside the pipeline, measure each C on validation and choose: best validation and, on a tie, the widest margin."),
           '''import numpy as np
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

# 200 leituras inventadas: 1 = água do rio, 0 = água do mar || 200 made-up readings: 1 = river water, 0 = sea water
rng = np.random.default_rng(28)
n = 200
rio = (rng.random(n) < 0.5).astype(int)
ph = np.where(rio == 1, rng.normal(7.3, 0.25, n), rng.normal(7.9, 0.25, n))
turbidez = np.where(rio == 1, rng.normal(60, 40, n), rng.normal(45, 40, n)).clip(1)
X = np.column_stack([turbidez, ph])
x_treino, x_val, y_treino, y_val = train_test_split(X, rio, test_size=0.3, random_state=0)

sem_escala = SVC(kernel="rbf").fit(x_treino, y_treino).score(x_val, y_val)
print("«sem escala|unscaled»:", round(sem_escala, 3))

resultados = []
for c in [0.01, 0.1, 1, 10, 100]:
    modelo = make_pipeline(___, SVC(kernel="linear", C=c))
    modelo.fit(x_treino, y_treino)
    val = modelo.score(___, ___)
    margem = 2 / np.linalg.norm(modelo[-1].coef_)
    resultados.append((val, margem, c))
    print("C =", c, "| «validação|validation»:", round(val, 3), "| «margem|margin»:", round(margem, 2), "| «vetores de suporte|support vectors»:", modelo[-1].n_support_.sum())

# tuplas (validação, margem, C): a maior validação vence; no empate, a maior margem || tuples (validation, margin, C): highest validation wins; on a tie, the widest margin
melhor_val, melhor_margem, melhor_c = ___(resultados)
print("«escolhido|chosen»: C =", melhor_c)''',
           '''import numpy as np
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

# 200 leituras inventadas: 1 = água do rio, 0 = água do mar || 200 made-up readings: 1 = river water, 0 = sea water
rng = np.random.default_rng(28)
n = 200
rio = (rng.random(n) < 0.5).astype(int)
ph = np.where(rio == 1, rng.normal(7.3, 0.25, n), rng.normal(7.9, 0.25, n))
turbidez = np.where(rio == 1, rng.normal(60, 40, n), rng.normal(45, 40, n)).clip(1)
X = np.column_stack([turbidez, ph])
x_treino, x_val, y_treino, y_val = train_test_split(X, rio, test_size=0.3, random_state=0)

sem_escala = SVC(kernel="rbf").fit(x_treino, y_treino).score(x_val, y_val)
print("«sem escala|unscaled»:", round(sem_escala, 3))

resultados = []
for c in [0.01, 0.1, 1, 10, 100]:
    modelo = make_pipeline(StandardScaler(), SVC(kernel="linear", C=c))
    modelo.fit(x_treino, y_treino)
    val = modelo.score(x_val, y_val)
    margem = 2 / np.linalg.norm(modelo[-1].coef_)
    resultados.append((val, margem, c))
    print("C =", c, "| «validação|validation»:", round(val, 3), "| «margem|margin»:", round(margem, 2), "| «vetores de suporte|support vectors»:", modelo[-1].n_support_.sum())

# tuplas (validação, margem, C): a maior validação vence; no empate, a maior margem || tuples (validation, margin, C): highest validation wins; on a tie, the widest margin
melhor_val, melhor_margem, melhor_c = max(resultados)
print("«escolhido|chosen»: C =", melhor_c)''',
           [('_usa(_codigo, "StandardScaler") and len(modelo.steps) == 2', "O primeiro passo do pipeline é o escalonador: `StandardScaler()`.", "The first step of the pipeline is the scaler: `StandardScaler()`."),
            ('max(r[0] for r in resultados) < 0.99', "A validação deve usar `x_val, y_val`.", "Validation must use `X_val, y_val`."),
            ('_perto(max(r[0] for r in resultados), 0.9)', "Com escala, a melhor validação deveria chegar a 0,9. Confira o pipeline.", "With scaling, the best validation should reach 0.9. Check the pipeline."),
            ('melhor_c == 1', "Escolha com `max(resultados)`: maior validação primeiro e, no empate, maior margem. Deveria dar C = 1.", "Choose with `max(results)`: highest validation first and, on a tie, widest margin. It should give C = 1."),
            ('melhor_margem > 0.8', "A margem escolhida deveria ser a mais larga entre as de validação 0,9.", "The chosen margin should be the widest among those with validation 0.9.")],
           [("Qual passo coloca pH e turbidez na mesma régua?", "Which step puts pH and turbidity on the same ruler?"), ("`make_pipeline(StandardScaler(), SVC(...))` e `modelo.score(x_val, y_val)`. Para escolher, `max` compara tuplas pelo primeiro item e desempata pelo segundo.", "`make_pipeline(StandardScaler(), SVC(...))` and `model.score(X_val, y_val)`. To choose, `max` compares tuples by the first item and breaks ties with the second."), ("`max([(0.8, 2), (0.9, 1), (0.9, 3)])` dá `(0.9, 3)`: empate em 0,9, vence o 3.", "`max([(0.8, 2), (0.9, 1), (0.9, 3)])` gives `(0.9, 3)`: tie at 0.9, 3 wins.")],
           ("Sem escala, o RBF fica perto de 62%. Com escala, C = 1, 10 e 100 empatam em 90%, e C = 1 tem a rua mais larga. C = 0,01 é ainda mais largo, mas perde validação: largura não vale mais que acerto.", "Without scaling, the RBF stays around 62%. With scaling, C = 1, 10 and 100 tie at 90%, and C = 1 has the widest street. C = 0.01 is wider still, but loses on validation: width does not beat accuracy."),
           pacotes=["sklearn"], pecas=["StandardScaler()", "x_val, y_val", "max", "min"]),
    escolha(("C = 1, 10 e 100 empataram em 90% na validação. Por que ficar com o de margem mais larga?", "C = 1, 10 and 100 tied at 90% on validation. Why keep the one with the widest margin?"), [
        op("Rua larga é a fronteira mais simples e tolera melhor leituras novas um pouco fora do lugar", "A wide street is the simplest boundary and copes better with new readings slightly out of place", "Isso: com o mesmo acerto, o modelo mais tolerante costuma generalizar melhor.", "Yes: with equal accuracy, the more tolerant model usually generalises better.", True),
        op("Porque margem larga garante 100% de acerto no teste, já que nenhum ponto pode cair dentro da rua", "Because a wide margin guarantees 100% on the test, since no point can land inside the street", "Nada garante 100%. Pontos novos podem cair na rua e do lado errado.", "Nothing guarantees 100%. New points can land in the street and on the wrong side."),
        op("Porque C maior é sempre melhor, e ele dá a margem mais larga", "Because larger C is always better, and it gives the widest margin", "É o contrário: C maior estreita a rua. A mais larga do empate veio do C = 1.", "It is the opposite: larger C narrows the street. The widest in the tie came from C = 1."),
        op("Não importa: no empate, o certo é escolher pelo teste, que serve justamente para desempatar", "It does not matter: on a tie, the right move is to choose by the test, which is there to break ties", "O teste não desempata: ele mede uma vez o modelo já escolhido.", "The test does not break ties: it measures the already chosen model once.")],
        [("Se o acerto é igual, o que diferencia os modelos?", "If accuracy is equal, what tells the models apart?"), ("Entre modelos empatados, prefira o mais simples. No SVM, rua larga é o mais simples.", "Among tied models, prefer the simplest. In an SVM, a wide street is the simplest."), ("Duas pontes aguentam o mesmo peso no teste; a com mais folga na estrutura aguenta melhor o imprevisto.", "Two bridges hold the same load in testing; the one with more slack copes better with the unexpected.")],
        ("Empate na validação: fique com a margem mais larga, a fronteira mais tolerante.", "Tie on validation: keep the widest margin, the most tolerant boundary.")),
], ("Padronize dentro do pipeline, escolha C pela validação e, no empate, fique com a **margem mais larga**.", "Standardise inside the pipeline, choose C on validation and, on a tie, keep the **widest margin**."))
DESAFIO["entrega"] = P("A boia do canal agora separa água do rio e do mar com um SVM padronizado, C = 1: a rua mais larga entre as melhores. O relatório mostra o antes e o depois da escala.", "The channel buoy now separates river and sea water with a standardised SVM, C = 1: the widest street among the best. The report shows the before and after of scaling.")
