"""Mundo 01 · Problem: transformar uma pergunta em tarefa de aprendizado e medir o palpite mais simples (baseline)."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"conchas_doentes": "sick_shells", "doente": "sick", "doentes": "sick_ones", "saudavel": "healthy", "achadas": "found", "acertos": "hits", "prev": "pred",
           "palpite": "guess", "marea": "tide", "peso_medio": "mean_weight", "caranguejos": "crabs"})

MUNDO = {"numero": "01", "nome": "Problem", "lugar": "m01", "ato": 1,
         "titulo": P("A pergunta certa", "The right question"),
         "abertura": P("Antes de qualquer modelo: o que exatamente queremos prever, e quanto acerta quem só chuta?", "Before any model: what exactly do we want to predict, and how often is a plain guess right?"),
         "competencia": P("Formular a tarefa (alvo, exemplos, atributos) e medir uma baseline", "Frame the task (target, examples, features) and measure a baseline")}

LICOES = [
    licao(("Prever o quê?", "Predict what?"), 3, [
        ideia(("Bem-vindo à estação Mosaic", "Welcome to Mosaic station"), [
            ("Aqui a gente cataloga o que a maré traz: folhas, conchas, caranguejos. São milhares de fichas, e ninguém dá conta de olhar uma por uma.",
             "Here we catalogue what the tide brings in: leaves, shells, crabs. There are thousands of records, and nobody can look at them one by one."),
            ("**Machine learning** é ensinar o computador a responder uma pergunta olhando exemplos que já têm resposta. Mas primeiro a pergunta precisa ser bem feita.",
             "**Machine learning** is teaching a computer to answer a question by looking at examples that already have the answer. But first the question has to be well posed.")],
            termo=(("Alvo (ou rótulo)", "Target (or label)"), ("A resposta que o modelo deve prever, para cada exemplo. Em inglês, target ou label.", "The answer the model must predict for each example."))),
        ideia(("Exemplo, atributo, alvo", "Example, feature, target"), [
            ("Cada **exemplo** é uma linha: uma concha. Os **atributos** são o que medimos nela: largura, peso, cor. O **alvo** é o que queremos saber: está doente ou não?",
             "Each **example** is a row: one shell. The **features** are what we measure on it: width, weight, colour. The **target** is what we want to know: is it sick or not?"),
            ("Se o alvo é uma categoria, a tarefa é de **classificação**. Se é um número, é de **regressão**.",
             "If the target is a category, the task is **classification**. If it is a number, it is **regression**.")], quem="nina",
            tabela={"colunas": [P("largura (mm)", "width (mm)"), P("peso (g)", "weight (g)"), P("cor", "colour"), P("doente?", "sick?")],
                    "linhas": [[42, 9.1, P("creme", "cream"), P("não", "no")], [38, 7.4, P("parda", "brown"), P("sim", "yes")], [45, 10.2, P("creme", "cream"), P("não", "no")]],
                    "legenda": P("Três fichas de concha: atributos e alvo", "Three shell records: features and target")}),
    ], [
        banca(("Separe cada pedido da estação pelo tipo de tarefa.", "Sort each station request by task type."),
              {"tipo": "classificar", "categorias": [{"id": "cl", "texto": P("Classificação", "Classification")}, {"id": "rg", "texto": P("Regressão", "Regression")}, {"id": "nao", "texto": P("Não precisa de ML", "No ML needed")}], "itens": [
                  {"texto": P("Dizer se uma folha é de **mangue-vermelho** ou de **mangue-branco**", "Say whether a leaf is **red mangrove** or **white mangrove**"), "certa": "cl", "fb": P("O alvo é uma de duas categorias: classificação.", "The target is one of two categories: classification.")},
                  {"texto": P("Estimar o **peso em gramas** de um caranguejo pela largura da carapaça", "Estimate a crab's **weight in grams** from its shell width"), "certa": "rg", "fb": P("Peso é um número contínuo: regressão.", "Weight is a continuous number: regression.")},
                  {"texto": P("Prever a **altura da maré** de amanhã, em centímetros", "Predict tomorrow's **tide height**, in centimetres"), "certa": "rg", "fb": P("Centímetros são um número: regressão.", "Centimetres are a number: regression.")},
                  {"texto": P("Somar quantas conchas entraram hoje no catálogo", "Add up how many shells entered the catalogue today"), "certa": "nao", "fb": P("É só uma conta. Não há nada a prever.", "It is just a sum. There is nothing to predict.")}]},
              [("O que se quer saber em cada pedido: um nome ou um número?", "What does each request want to know: a name or a number?"), ("Categoria é classificação; número é regressão; conta pronta não precisa de modelo.", "Category is classification; number is regression; a plain count needs no model."), ("“Esta foto é de gato ou cachorro?” é classificação. “Quanto custa esta casa?” é regressão.", "“Is this photo a cat or a dog?” is classification. “How much is this house?” is regression.")],
              ("A pergunta decide a tarefa, e a tarefa decide tudo o que vem depois.", "The question decides the task, and the task decides everything after it.")),
        escolha(("Dr. Tavares pediu: **“quero saber se a água está boa”**. O que falta para virar uma tarefa de ML?", "Dr. Tavares asked: **“I want to know if the water is good”**. What is missing to turn this into an ML task?"), [
            op("Definir o alvo e ter exemplos rotulados", "Define the target and have labelled examples", "Sem saber o que é “boa” (e sem exemplos com essa resposta) não há o que aprender.", "Without knowing what “good” means (and examples with that answer) there is nothing to learn.", True),
            op("Escolher o algoritmo mais moderno disponível", "Pick the most modern algorithm available", "O algoritmo vem depois. Com a pergunta vaga, nenhum algoritmo sabe o que acertar.", "The algorithm comes later. With a vague question, no algorithm knows what to get right."),
            op("Juntar o máximo possível de colunas na tabela", "Gather as many columns in the table as possible", "Mais colunas não definem o que prever. Primeiro o alvo.", "More columns do not define what to predict. Target first."),
            op("Treinar um modelo e ver o que ele descobre", "Train a model and see what it discovers", "Treinar exige um alvo. Sem ele, o modelo não tem resposta para imitar.", "Training needs a target. Without one, the model has no answer to imitate.")],
            [("O modelo aprende a imitar uma resposta. Qual é a resposta aqui?", "The model learns to imitate an answer. What is the answer here?"), ("“Boa” precisa virar algo medido: potável sim ou não, ou um índice.", "“Good” must become something measured: drinkable yes or no, or an index."), ("“Quero saber se o cliente vai sair” vira “cancelou no mês seguinte: sim/não”, com histórico rotulado.", "“I want to know if the customer will leave” becomes “cancelled next month: yes/no”, with labelled history.")],
            ("Uma tarefa de ML começa com um alvo claro e exemplos rotulados.", "An ML task starts with a clear target and labelled examples.")),
        escolha(("Na tabela de conchas, o que é **atributo** e não alvo?", "In the shell table, what is a **feature** and not the target?"), [
            op("A largura em milímetros", "The width in millimetres", "Largura é medida em cada concha e ajuda a prever. É atributo.", "Width is measured on every shell and helps predict. It is a feature.", True),
            op("A coluna “doente?”, que é o que se quer prever", "The “sick?” column, which is what we want to predict", "Essa é exatamente o alvo: a resposta que o modelo deve dar.", "That is exactly the target: the answer the model must give."),
            op("A linha inteira de uma concha específica", "The whole row of one specific shell", "A linha inteira é um exemplo, não um atributo.", "The whole row is an example, not a feature."),
            op("O total de conchas guardadas no catálogo", "The total number of shells in the catalogue", "Isso descreve a tabela, não uma concha. Não é atributo de exemplo.", "That describes the table, not one shell. It is not a feature of an example.")],
            [("Atributo é algo medido em cada exemplo.", "A feature is something measured on each example."), ("O alvo é o que se quer prever; o resto das colunas medidas são atributos.", "The target is what we want to predict; the other measured columns are features."), ("Numa tabela de casas, “área” é atributo e “preço” é alvo.", "In a house table, “area” is a feature and “price” is the target.")],
            ("Linha = exemplo. Coluna medida = atributo. A coluna que se quer prever = alvo.", "Row = example. Measured column = feature. The column to predict = target.")),
    ], ("**Exemplo** é a linha, **atributo** é a medida, **alvo** é a resposta. Categoria: classificação. Número: regressão.", "**Example** is the row, **feature** is the measurement, **target** is the answer. Category: classification. Number: regression.")),

    licao(("O palpite mais simples", "The simplest guess"), 4, [
        ideia(("Quanto acerta quem só chuta?", "How often is a plain guess right?"), [
            ("Antes de treinar qualquer coisa, a gente mede uma **baseline**: o resultado de uma regra boba. Na classificação, dizer sempre a classe mais comum. Na regressão, prever sempre a média.",
             "Before training anything, we measure a **baseline**: the result of a silly rule. In classification, always say the most common class. In regression, always predict the mean."),
            ("Um modelo só vale alguma coisa se **ganhar da baseline**.", "A model is only worth something if it **beats the baseline**.")],
            termo=(("Baseline", "Baseline"), ("O resultado de uma regra simples, sem aprender nada. É a régua mínima para qualquer modelo.", "The score of a simple rule that learns nothing. It is the minimum bar for any model."))),
        ideia(("O caso da Nina", "Nina's case"), [
            ("Treinei um modelo que acerta **99%** das conchas! Das 1000 do catálogo, só 10 estão doentes.",
             "I trained a model that gets **99%** of the shells right! Of the 1000 in the catalogue, only 10 are sick."),
            ("Hum. E quanto acerta quem diz “saudável” para todas, sem olhar nada?", "Hmm. And how often is someone right who says “healthy” for all of them, without looking?")], quem="nina"),
    ], [
        numero(("Das 1000 conchas, 990 são saudáveis. Qual é a **acurácia**, em %, de quem diz “saudável” para todas?", "Of the 1000 shells, 990 are healthy. What is the **accuracy**, in %, of someone who says “healthy” for all of them?"), 99,
               [("Acurácia é a fração de acertos.", "Accuracy is the fraction of hits."), ("Quem diz “saudável” acerta todas as saudáveis e erra todas as doentes.", "Saying “healthy” gets every healthy one right and every sick one wrong."), ("Com 80 de 100 iguais, chutar a maioria dá 80%.", "With 80 of 100 alike, guessing the majority gives 80%.")],
               ("990 de 1000: 99%. O modelo da Nina empata com quem não olha nada.", "990 out of 1000: 99%. Nina's model ties with someone who looks at nothing."), tol=0.01, unidade=("%", "%"),
               erros=[(1, "Essa é a fração de doentes. A pergunta é quantas o chute acerta.", "That is the share of sick ones. The question is how many the guess gets right."), (0.99, "Certo como fração. Escreva em porcentagem: 99.", "Right as a fraction. Write it as a percentage: 99.")]),
        escolha(("Então o modelo de 99% da Nina…", "So Nina's 99% model…"), [
            op("pode não ter aprendido nada: a baseline também dá 99%", "may have learned nothing: the baseline also scores 99%", "Isso. Sem comparar com a baseline, 99% parece ótimo e pode ser só a maioria.", "Yes. Without comparing to the baseline, 99% looks great and may be just the majority.", True),
            op("é excelente, porque 99% é quase perfeito", "is excellent, because 99% is almost perfect", "99% só impressiona se o chute desse bem menos. Aqui o chute dá o mesmo.", "99% only impresses if guessing scored much less. Here guessing scores the same."),
            op("está com defeito, porque modelos nunca passam de 95%", "is broken, because models never go above 95%", "Não existe esse teto. O problema é a comparação, não o número.", "There is no such ceiling. The problem is the comparison, not the number."),
            op("é ruim, porque acurácia alta sempre indica erro de código", "is bad, because high accuracy always signals a code bug", "Acurácia alta pode ser real. Aqui ela só não prova nada sozinha.", "High accuracy can be real. Here it just proves nothing on its own.")],
            [("Compare o 99% do modelo com o 99% do chute.", "Compare the model's 99% with the guess's 99%."), ("Um modelo precisa ganhar da regra boba.", "A model needs to beat the silly rule."), ("Num teste em que 9 de 10 respostas são “verdadeiro”, marcar tudo “verdadeiro” já dá 90%.", "On a quiz where 9 of 10 answers are “true”, marking everything “true” already gives 90%.")],
            ("Número sozinho não diz nada: compare sempre com a baseline.", "A number alone says nothing: always compare with the baseline.")),
        numero(("Os pesos de cinco caranguejos são 120, 150, 130, 160 e 140 gramas. Qual é a previsão da **baseline de regressão** para o próximo?", "Five crabs weigh 120, 150, 130, 160 and 140 grams. What does the **regression baseline** predict for the next one?"), 140,
               [("Na regressão, a baseline prevê sempre o mesmo número.", "In regression, the baseline always predicts the same number."), ("Esse número é a média dos alvos de treino.", "That number is the mean of the training targets."), ("Para 10, 20 e 30, a baseline prevê 20.", "For 10, 20 and 30, the baseline predicts 20.")],
               ("A média dá 140 g: é o que a baseline prevê para qualquer caranguejo.", "The mean is 140 g: that is what the baseline predicts for any crab."), tol=0.5, unidade=("gramas", "grams"),
               erros=[(160, "Esse é o maior peso. A baseline usa a média.", "That is the largest weight. The baseline uses the mean."), (700, "Essa é a soma. Divida pelo número de caranguejos.", "That is the sum. Divide by the number of crabs.")]),
    ], ("Meça sempre a **baseline** primeiro: a classe mais comum (classificação) ou a média (regressão).", "Always measure the **baseline** first: the most common class (classification) or the mean (regression).")),

    licao(("A baseline em Python", "The baseline in Python"), 6, [
        ideia(("O laboratório de código", "The code lab"), [
            ("Aqui o Python roda de verdade, no seu navegador, com o **scikit-learn**, a biblioteca mais usada de ML clássico.", "Python really runs here, in your browser, with **scikit-learn**, the most used library for classic ML."),
            ("Todo modelo do scikit-learn segue o mesmo ritual: cria, **fit** (aprende com os exemplos) e **predict** (responde).", "Every scikit-learn model follows the same ritual: create, **fit** (learn from examples) and **predict** (answer).")],
            trecho=P('from sklearn.dummy import DummyClassifier\n\nmodelo = DummyClassifier(strategy="most_frequent")\nmodelo.fit(X, y)\nmodelo.predict(X)', 'from sklearn.dummy import DummyClassifier\n\nmodel = DummyClassifier(strategy="most_frequent")\nmodel.fit(X, y)\nmodel.predict(X)')),
        ideia(("Um modelo que não olha", "A model that does not look"), [
            ("O `DummyClassifier` é a baseline em forma de modelo: ele ignora os atributos e repete a classe mais comum. Para regressão existe o `DummyRegressor`, que repete a média.",
             "`DummyClassifier` is the baseline as a model: it ignores the features and repeats the most common class. For regression there is `DummyRegressor`, which repeats the mean."),
            ("Para desenhar na prancha, use `plotar(x, y, classes=...)`.", "To draw on the board, use `plot(x, y, classes=...)`.")], quem="tavares"),
    ], [
        codigo(("Calcule a acurácia da baseline nas 20 conchas: complete a estratégia e o `fit`.", "Compute the baseline accuracy on the 20 shells: fill in the strategy and the `fit`."),
               '''from sklearn.dummy import DummyClassifier

largura = [[41], [38], [44], [40], [39], [43], [45], [37], [42], [40], [44], [41], [39], [46], [38], [42], [43], [40], [36], [44]]
doente = [0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0]

modelo = DummyClassifier(strategy="___")
modelo.___(largura, doente)
acuracia = modelo.score(largura, doente)
print("«acurácia da baseline|baseline accuracy»:", acuracia)''',
               '''from sklearn.dummy import DummyClassifier

largura = [[41], [38], [44], [40], [39], [43], [45], [37], [42], [40], [44], [41], [39], [46], [38], [42], [43], [40], [36], [44]]
doente = [0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0]

modelo = DummyClassifier(strategy="most_frequent")
modelo.fit(largura, doente)
acuracia = modelo.score(largura, doente)
print("«acurácia da baseline|baseline accuracy»:", acuracia)''',
               [('_usa(_codigo, "fit")', "O modelo precisa aprender antes de responder: chame `modelo.fit(largura, doente)`.", "The model has to learn before answering: call `model.fit(width, sick)`."),
                ('modelo.strategy == "most_frequent"', "A baseline de classificação repete a classe **mais frequente**: `\"most_frequent\"`.", "The classification baseline repeats the **most frequent** class: `\"most_frequent\"`."),
                ('_perto(acuracia, 0.8)', "A acurácia deveria ser 0.8: 16 saudáveis em 20.", "Accuracy should be 0.8: 16 healthy out of 20."),
                ('"0.8" in _saida', "Falta escrever a acurácia com `print`.", "The accuracy still has to be printed with `print`.")],
               [("Qual estratégia repete a classe que mais aparece?", "Which strategy repeats the class that appears most?"), ("As estratégias do DummyClassifier têm nomes em inglês: `\"most_frequent\"`, `\"uniform\"`, `\"stratified\"`…", "DummyClassifier strategies have English names: `\"most_frequent\"`, `\"uniform\"`, `\"stratified\"`…"), ("O ritual é sempre `modelo.fit(X, y)`. Aqui o X é `largura` e o y é `doente`.", "The ritual is always `model.fit(X, y)`. Here X is `width` and y is `sick`.")],
               ("80% sem olhar nada: essa é a régua. Qualquer modelo daqui em diante precisa passar disso.", "80% without looking at anything: that is the bar. Any model from now on has to beat it."),
               pacotes=["sklearn"], pecas=['"most_frequent"', '"uniform"', "fit", "predict"]),
        codigo(("Agora regressão: preveja o peso dos caranguejos com a baseline da **média** e desenhe os pontos e a previsão na prancha.", "Now regression: predict the crabs' weight with the **mean** baseline and draw the points and the prediction on the board."),
               '''from sklearn.dummy import DummyRegressor

largura = [[52], [58], [61], [55], [66], [70], [63], [57]]
peso = [118, 141, 150, 127, 172, 190, 160, 138]

modelo = DummyRegressor(strategy="___")
modelo.fit(largura, peso)
previsao = modelo.predict(largura)
print("«previsão|prediction»:", previsao[0])

plotar(largura, peso, nome="«caranguejos|crabs»")
plotar(largura, previsao, tipo="linha", tinta="ambar", nome="baseline")''',
               '''from sklearn.dummy import DummyRegressor

largura = [[52], [58], [61], [55], [66], [70], [63], [57]]
peso = [118, 141, 150, 127, 172, 190, 160, 138]

modelo = DummyRegressor(strategy="mean")
modelo.fit(largura, peso)
previsao = modelo.predict(largura)
print("«previsão|prediction»:", previsao[0])

plotar(largura, peso, nome="«caranguejos|crabs»")
plotar(largura, previsao, tipo="linha", tinta="ambar", nome="baseline")''',
               [('modelo.strategy == "mean"', "A baseline de regressão prevê a **média**: `\"mean\"`.", "The regression baseline predicts the **mean**: `\"mean\"`."),
                ('_perto(previsao[0], 149.5)', "A previsão deveria ser a média dos pesos, 149.5 g.", "The prediction should be the mean weight, 149.5 g."),
                ('len(_camadas) == 2', "Faltam as duas camadas na prancha: os pontos e a linha.", "The board needs both layers: the points and the line.")],
               [("Qual palavra em inglês quer dizer média?", "Which English word means average?"), ("As estratégias do DummyRegressor incluem `\"mean\"` e `\"median\"`.", "DummyRegressor strategies include `\"mean\"` and `\"median\"`."), ("É igual ao exercício anterior, trocando a estratégia: `strategy=\"mean\"`.", "It is like the previous exercise, changing the strategy: `strategy=\"mean\"`.")],
               ("Uma linha reta e deitada: a baseline ignora a largura. Os pontos sobem, então um modelo de verdade tem espaço para ganhar.", "A flat line: the baseline ignores the width. The points go up, so a real model has room to win."),
               pacotes=["sklearn"], pecas=['"mean"', '"median"', '"most_frequent"'], painel={"eixos": {"x": P("largura da carapaça (mm)", "shell width (mm)"), "y": P("peso (g)", "weight (g)")}}),
        escolha(("Na prancha, os pontos sobem da esquerda para a direita e a baseline é uma linha deitada. O que isso sugere?", "On the board, the points rise from left to right and the baseline is a flat line. What does this suggest?"), [
            op("A largura informa: um modelo que a use deve errar menos", "Width is informative: a model using it should err less", "Isso: quando o alvo muda junto com o atributo, há o que aprender.", "Yes: when the target moves with the feature, there is something to learn.", True),
            op("A baseline já é o melhor modelo possível para esses dados", "The baseline is already the best possible model for this data", "Ela ignora a largura, que claramente acompanha o peso.", "It ignores the width, which clearly tracks the weight."),
            op("Os dados estão errados, porque a linha não toca os pontos", "The data is wrong, because the line does not touch the points", "A linha deitada é a baseline. Os dados podem estar ótimos.", "The flat line is the baseline. The data can be fine."),
            op("É preciso juntar mais caranguejos antes de olhar para o gráfico", "More crabs must be collected before looking at the chart", "Oito já mostram a tendência. Olhar cedo ajuda a decidir.", "Eight already show the trend. Looking early helps decide.")],
            [("O peso muda quando a largura muda?", "Does the weight change when the width changes?"), ("A baseline usa só a média e ignora a largura.", "The baseline uses only the mean and ignores the width."), ("Se as notas sobem com as horas de estudo, saber as horas ajuda a prever a nota.", "If grades rise with study hours, knowing the hours helps predict the grade.")],
            ("Atributo que acompanha o alvo é onde o modelo pode ganhar da baseline.", "A feature that tracks the target is where a model can beat the baseline.")),
    ], ("`DummyClassifier(strategy=\"most_frequent\")` e `DummyRegressor(strategy=\"mean\")` são a baseline pronta. Ritual: **fit**, depois **predict** ou **score**.", "`DummyClassifier(strategy=\"most_frequent\")` and `DummyRegressor(strategy=\"mean\")` are the ready-made baseline. Ritual: **fit**, then **predict** or **score**.")),
]

DESAFIO = licao(("Os 99% da Nina", "Nina's 99%"), 8, [
    ideia(("O relatório que não convenceu", "The report that did not convince"), [
        ("A Nina vai apresentar o modelo de conchas doentes ao conselho da estação: “acurácia de 99%”. Antes, quero dois números ao lado: a baseline e **quantas doentes o modelo realmente achou**.",
         "Nina is about to present the sick-shell model to the station board: “99% accuracy”. Before that, I want two numbers beside it: the baseline and **how many sick shells the model actually found**."),
        ("Acurácia mede acertos no total. Mas a estação existe para achar as doentes.", "Accuracy measures hits overall. But the station exists to find the sick ones.")], quem="tavares"),
], [
    codigo(("O modelo da Nina respondeu `previsao` para as 200 conchas. Calcule a acurácia dele, a da baseline e quantas das doentes ele achou.", "Nina's model answered `prediction` for the 200 shells. Compute its accuracy, the baseline's, and how many of the sick ones it found."),
           '''# 200 conchas: 1 = doente. Só as posições 17 e 143 estão doentes. || 200 shells: 1 = sick. Only positions 17 and 143 are sick.
doente = [0] * 200
doente[17] = 1
doente[143] = 1

# o modelo da Nina marcou só uma concha, a 60, e ela é saudável || Nina's model marked only one shell, number 60, and it is healthy
previsao = [0] * 200
previsao[60] = 1

acertos = sum(1 for real, prev in zip(doente, previsao) if real == prev)
acuracia_modelo = acertos / len(doente)

# baseline: dizer 0 (saudável) para todas || baseline: say 0 (healthy) for all
acuracia_base = ___

# quantas conchas doentes o modelo marcou como doentes? || how many sick shells did the model mark as sick?
achadas = sum(1 for real, prev in zip(doente, previsao) if real == 1 and prev == ___)

print("modelo:", acuracia_modelo, "| baseline:", acuracia_base, "| «doentes achadas|sick found»:", achadas, "«de|of»", sum(doente))''',
           '''# 200 conchas: 1 = doente. Só as posições 17 e 143 estão doentes. || 200 shells: 1 = sick. Only positions 17 and 143 are sick.
doente = [0] * 200
doente[17] = 1
doente[143] = 1

# o modelo da Nina marcou só uma concha, a 60, e ela é saudável || Nina's model marked only one shell, number 60, and it is healthy
previsao = [0] * 200
previsao[60] = 1

acertos = sum(1 for real, prev in zip(doente, previsao) if real == prev)
acuracia_modelo = acertos / len(doente)

# baseline: dizer 0 (saudável) para todas || baseline: say 0 (healthy) for all
acuracia_base = doente.count(0) / len(doente)

# quantas conchas doentes o modelo marcou como doentes? || how many sick shells did the model mark as sick?
achadas = sum(1 for real, prev in zip(doente, previsao) if real == 1 and prev == 1)

print("modelo:", acuracia_modelo, "| baseline:", acuracia_base, "| «doentes achadas|sick found»:", achadas, "«de|of»", sum(doente))''',
           [('_perto(acuracia_base, 0.99)', "A baseline acerta todas as saudáveis: 198 de 200, ou 0.99. Conte os zeros e divida pelo total.", "The baseline gets every healthy one right: 198 of 200, or 0.99. Count the zeros and divide by the total."),
            ('achadas == 0', "Conte só as conchas que são doentes **e** que o modelo chamou de doentes (`prev == 1`).", "Count only shells that are sick **and** that the model called sick (`prev == 1`)."),
            ('_perto(acuracia_modelo, 0.985)', "Não mude a conta da acurácia do modelo.", "Do not change the model accuracy calculation.")],
           [("A baseline acerta toda concha saudável. Quantas são?", "The baseline gets every healthy shell right. How many are there?"), ("`doente.count(0)` conta as saudáveis; divida por `len(doente)`.", "`sick.count(0)` counts the healthy ones; divide by `len(sick)`."), ("Para contar acertos de uma classe: `real == 1 and prev == 1`.", "To count hits of one class: `real == 1 and prev == 1`.")],
           ("98,5% de acurácia, abaixo dos 99% da baseline, e nenhuma doente achada. O relatório agora conta a verdade.", "98.5% accuracy, below the baseline's 99%, and not a single sick shell found. The report now tells the truth."),
           pecas=["doente.count(0) / len(doente)", "1", "0", "len(doente)"]),
    escolha(("O que a Nina deve escrever no relatório?", "What should Nina write in the report?"), [
        op("Perde da baseline e não achou doente: precisa de outra abordagem", "Loses to the baseline, found no sick shell: needs a new approach", "Honesto e útil: diz o número, a comparação e o que importa para a estação.", "Honest and useful: it gives the number, the comparison and what matters to the station.", True),
        op("O modelo tem 98,5% de acurácia e está pronto para uso", "The model has 98.5% accuracy and is ready for use", "O número é verdadeiro, mas esconde que ele não acha nenhuma doente.", "The number is true, but it hides that it finds no sick shell."),
        op("O modelo é quase tão bom quanto a baseline, então serve", "The model is almost as good as the baseline, so it will do", "Empatar com quem não olha nada não é servir.", "Tying with someone who looks at nothing is not good enough."),
        op("A acurácia é baixa demais; basta treinar por mais tempo", "Accuracy is too low; just train for longer", "O problema não é tempo de treino: é que a acurácia não mede o que importa aqui.", "The problem is not training time: accuracy does not measure what matters here.")],
        [("Qual era o objetivo da estação?", "What was the station's goal?"), ("Compare com a baseline e com as doentes achadas.", "Compare with the baseline and with the sick shells found."), ("Um detector de incêndio que nunca apita acerta quase todos os dias, e falha no único que importa.", "A smoke alarm that never beeps is right almost every day, and fails on the only one that matters.")],
        ("Relatório bom mostra a baseline e a métrica que importa para o problema.", "A good report shows the baseline and the metric that matters for the problem.")),
], ("Todo resultado vem com a **baseline** ao lado. E acurácia alta numa classe rara pode esconder um modelo que não acha nada.", "Every result comes with the **baseline** beside it. And high accuracy on a rare class can hide a model that finds nothing."))
DESAFIO["entrega"] = P("O relatório da Nina agora mostra a baseline e as doentes achadas. O conselho pediu um modelo que ache as raras: é para lá que a estação vai.", "Nina's report now shows the baseline and the sick shells found. The board asked for a model that finds the rare ones: that is where the station is heading.")
