"""Mundo 04 · Regression: reta, MAE e MSE, sobreajuste com polinômios e regularização (Ridge e Lasso)."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"consumo": "usage", "alfa": "alpha", "grade": "grid"})

# Temperatura do dia (°C) contra o consumo de energia da estação (kWh). Dados inventados, perto de y = 4x - 20.
_RETA = [[19, 51], [21, 59], [22, 71], [24, 67], [25, 79], [27, 79], [28, 96], [30, 101], [31, 109], [33, 110]]

MUNDO = {"numero": "04", "nome": "Regression", "lugar": "m04", "ato": 1,
         "titulo": P("A conta de energia", "The energy bill"),
         "abertura": P("Nos dias quentes, o ar-condicionado do laboratório não para. Dá para prever quantos kWh a estação vai gastar amanhã? E quando uma curva começa a acertar demais?",
                       "On hot days, the lab's air conditioning never stops. Can we predict how many kWh the station will use tomorrow? And when does a curve start fitting too well?"),
         "competencia": P("Ajustar uma regressão linear, medir com MAE e MSE e usar regularização para generalizar",
                          "Fit a linear regression, measure it with MAE and MSE and use regularisation to generalise")}

LICOES = [
    licao(("A reta e o erro", "The line and the error"), 4, [
        ideia(("Uma reta que prevê", "A line that predicts"), [
            ("Quanto mais quente o dia, mais a estação gasta. A **regressão linear** procura a reta y = a·x + b que passa mais perto dos pontos: `a` é a inclinação (quantos kWh a mais por grau) e `b` é o intercepto.",
             "The hotter the day, the more the station uses. **Linear regression** looks for the line y = a·x + b that passes closest to the points: `a` is the slope (how many more kWh per degree) and `b` is the intercept."),
            ("“Mais perto” precisa de uma régua. A mais simples é o **MAE**: a média dos erros, sem o sinal.",
             "“Closest” needs a ruler. The simplest is **MAE**: the average of the errors, ignoring their sign.")],
            termo=(("MAE (erro absoluto médio)", "MAE (mean absolute error)"), ("A média de |real − previsto|. Fica na mesma unidade do alvo: aqui, kWh.", "The average of |actual − predicted|. It is in the same unit as the target: here, kWh."))),
        ideia(("O erro ao quadrado", "The squared error"), [
            ("E se eu elevar cada erro ao quadrado antes da média? Aí um erro de 10 vale 100, e um de 1 vale 1!",
             "What if I square each error before averaging? Then an error of 10 is worth 100, and an error of 1 is worth 1!"),
            ("Esse é o **MSE**. Ele castiga os erros grandes muito mais que os pequenos, e é o que a regressão linear minimiza por dentro.",
             "That is **MSE**. It punishes big errors far more than small ones, and it is what linear regression minimises under the hood.")], quem="nina"),
    ], [
        banca(("Ajuste a reta à mão: mexa na inclinação e no intercepto até o MAE ficar abaixo de 6 kWh.", "Fit the line by hand: move the slope and the intercept until the MAE drops below 6 kWh."),
              {"tipo": "reta", "pontos": _RETA, "eixos": {"x": P("temperatura do dia (°C)", "day temperature (°C)"), "y": P("consumo (kWh)", "energy use (kWh)")},
               "a": {"min": 0, "max": 8, "passo": 0.5, "inicial": 1}, "b": {"min": -60, "max": 60, "passo": 5, "inicial": 40}, "meta": {"mae_max": 6}},
              [("Os pontos sobem quanto, mais ou menos, de um grau para o outro?", "Roughly how much do the points rise from one degree to the next?"), ("Acerte primeiro a inclinação (o quanto a reta sobe), depois desça ou suba a reta inteira com o intercepto.", "Get the slope right first (how steeply the line rises), then move the whole line up or down with the intercept."),
               ("Se de 20 °C para 30 °C o consumo vai de 60 para 100, a inclinação é (100 − 60) / 10 = 4.", "If from 20 °C to 30 °C usage goes from 60 to 100, the slope is (100 − 60) / 10 = 4.")],
              ("Perto de 4 kWh por grau, com intercepto negativo. A regressão linear faz essa busca sozinha, e mais rápido.", "Around 4 kWh per degree, with a negative intercept. Linear regression does this search by itself, and faster."),
              previsao=(("Antes de mexer: a reta que segue esses pontos tem inclinação…", "Before moving anything: the line that follows these points has a slope that is…"),
                        [("positiva: sobe com a temperatura", "positive: it rises with temperature"), ("negativa: desce com a temperatura", "negative: it falls with temperature"), ("zero: fica deitada", "zero: it stays flat")], 0,
                        ("Positiva: mais calor, mais ar-condicionado, mais kWh.", "Positive: more heat, more air conditioning, more kWh."))),
        numero(("Numa semana, os erros da previsão (real − previsto) foram 2, −4, 3 e −1 kWh. Qual é o **MAE**?", "Over a week, the prediction errors (actual − predicted) were 2, −4, 3 and −1 kWh. What is the **MAE**?"), 2.5,
               [("O sinal do erro importa para o MAE?", "Does the error's sign matter for MAE?"), ("Tire o sinal de cada erro e faça a média.", "Drop each error's sign and take the average."), ("Para erros 1, −3 e 2: (1 + 3 + 2) / 3 = 2.", "For errors 1, −3 and 2: (1 + 3 + 2) / 3 = 2.")],
               ("(2 + 4 + 3 + 1) / 4 = 2,5 kWh: em média, a previsão erra 2,5 kWh para um lado ou para o outro.", "(2 + 4 + 3 + 1) / 4 = 2.5 kWh: on average, the prediction misses by 2.5 kWh one way or the other."), tol=0.01, unidade=("kWh", "kWh"),
               erros=[(0, "Com o sinal, os erros se cancelam. O MAE usa o valor absoluto de cada um.", "With signs, the errors cancel out. MAE uses each one's absolute value."), (7.5, "Esse é o MSE: você elevou ao quadrado. O MAE só tira o sinal.", "That is the MSE: you squared them. MAE only drops the sign.")]),
        escolha(("Os erros de cinco dias foram 1, 1, 1, 1 e **20** kWh. Qual métrica sente mais esse dia de 20?", "The errors on five days were 1, 1, 1, 1 and **20** kWh. Which metric feels that day of 20 the most?"), [
            op("O MSE, porque eleva cada erro ao quadrado", "MSE, because it squares each error", "Isso. 20² = 400 engole os outros quatro erros de 1.", "Yes. 20² = 400 swamps the other four errors of 1.", True),
            op("O MAE, porque soma todos os erros sem nenhum desconto", "MAE, because it adds up every error with no discount", "O MAE soma sim, mas sem ampliar: o 20 conta como 20, não como 400.", "MAE does add them up, but without magnifying: 20 counts as 20, not as 400."),
            op("As duas sobem igual, porque partem dos mesmos cinco erros", "Both rise equally, because they start from the same five errors", "Mesmos erros, contas diferentes: o quadrado amplia os grandes.", "Same errors, different sums: squaring magnifies the big ones."),
            op("Nenhuma das duas, porque um erro sozinho some na média", "Neither, because a single error disappears in the average", "Ele pesa nas duas. No MSE, pesa muito mais.", "It weighs on both. On MSE, it weighs far more.")],
            [("Quanto vale 20 ao quadrado, perto de 1 ao quadrado?", "What is 20 squared, next to 1 squared?"), ("O MSE eleva ao quadrado antes da média; o MAE não.", "MSE squares before averaging; MAE does not."),
             ("Erros 2, 2 e 8: MAE = 4, MSE = (4 + 4 + 64) / 3 = 24. O 8 domina o MSE.", "Errors 2, 2 and 8: MAE = 4, MSE = (4 + 4 + 64) / 3 = 24. The 8 dominates the MSE.")],
            ("MAE: erro típico, na unidade do alvo. MSE: castiga erros grandes. Escolha pelo que custa mais caro para a estação.", "MAE: typical error, in the target's unit. MSE: punishes big errors. Choose by what costs the station more.")),
    ], ("A regressão linear acha a reta y = a·x + b. **MAE** é o erro médio sem sinal; **MSE** eleva ao quadrado e castiga os erros grandes.", "Linear regression finds the line y = a·x + b. **MAE** is the average unsigned error; **MSE** squares it and punishes big errors.")),

    licao(("Ajuste demais", "Fitting too much"), 5, [
        ideia(("A curva que decora", "The curve that memorises"), [
            ("Um polinômio de grau 12 passa por quase todos os pontos do treino. O erro de treino vai a quase zero. Mas entre os pontos a curva dá voltas malucas, e na validação erra feio.",
             "A degree-12 polynomial passes through almost every training point. The training error drops to almost zero. But between the points the curve makes wild loops, and on validation it misses badly."),
            ("Isso é **sobreajuste**: aprender o ruído junto com a regra. O contrário, uma reta rígida demais para uma curva, é **subajuste**. E nem todo erro alto é um dos dois: às vezes o problema é o dado.",
             "That is **overfitting**: learning the noise along with the rule. The opposite, a line too rigid for a curve, is **underfitting**. And not every high error is one of them: sometimes the problem is the data.")],
            termo=(("Sobreajuste (overfitting)", "Overfitting"), ("Quando o modelo vai muito bem no treino e mal em dados novos: decorou em vez de aprender.", "When the model does very well on training and badly on new data: it memorised instead of learning."))),
        ideia(("Um freio nos coeficientes", "A brake on the coefficients"), [
            ("A curva maluca precisa de coeficientes enormes. A **regularização** soma uma punição pelo tamanho deles: o modelo só usa um coeficiente grande se ele valer muito a pena.",
             "The wild curve needs huge coefficients. **Regularisation** adds a penalty for their size: the model only uses a large coefficient if it is really worth it."),
            ("**Ridge** encolhe todos os coeficientes. **Lasso** pode zerar alguns, jogando fora atributos inúteis. O `alpha` é a força do freio, e se escolhe na validação.",
             "**Ridge** shrinks every coefficient. **Lasso** can set some to zero, throwing away useless features. `alpha` is the strength of the brake, and it is chosen on validation.")], quem="tavares",
            termo=(("Regularização", "Regularisation"), ("Punição pelo tamanho dos coeficientes, somada ao erro. Deixa o modelo mais simples e mais estável.", "A penalty for coefficient size, added to the error. It makes the model simpler and more stable."))),
    ], [
        banca(("A baseline (prever a média) tem MAE de 13 kWh na validação. Diagnostique cada modelo pelo MAE de treino e de validação.", "The baseline (predicting the mean) has a validation MAE of 13 kWh. Diagnose each model by its training and validation MAE."),
              {"tipo": "classificar", "categorias": [{"id": "sub", "texto": P("Subajuste", "Underfitting")}, {"id": "sobre", "texto": P("Sobreajuste", "Overfitting")}, {"id": "bom", "texto": P("Bem ajustado", "Good fit")}], "itens": [
                  {"texto": P("Treino 12 kWh, validação 12,5 kWh", "Train 12 kWh, validation 12.5 kWh"), "certa": "sub", "fb": P("Erra muito nos dois e mal ganha da baseline: rígido demais.", "It misses a lot on both and barely beats the baseline: too rigid.")},
                  {"texto": P("Treino 0,4 kWh, validação 9 kWh", "Train 0.4 kWh, validation 9 kWh"), "certa": "sobre", "fb": P("Quase perfeito no treino, muito pior na validação: decorou.", "Almost perfect on training, much worse on validation: it memorised.")},
                  {"texto": P("Treino 3,1 kWh, validação 3,4 kWh", "Train 3.1 kWh, validation 3.4 kWh"), "certa": "bom", "fb": P("Erros baixos e parecidos, bem abaixo da baseline.", "Low, similar errors, well below the baseline.")},
                  {"texto": P("Treino 6 kWh, validação 25 kWh", "Train 6 kWh, validation 25 kWh"), "certa": "sobre", "fb": P("Na validação fica pior até que a baseline. Sobreajuste forte.", "On validation it is worse than even the baseline. Strong overfitting.")}]},
              [("Compare o treino com a validação, e os dois com a baseline.", "Compare training with validation, and both with the baseline."), ("Treino muito melhor que validação: sobreajuste. Os dois ruins e perto da baseline: subajuste.", "Training much better than validation: overfitting. Both bad and close to the baseline: underfitting."),
               ("Aluno que tira 10 nos exercícios decorados e 3 na prova sobreajustou; o que tira 4 nos dois ainda não aprendeu.", "A student who scores 10 on memorised exercises and 3 on the exam overfitted; one who scores 4 on both has not learned yet.")],
              ("O diagnóstico vem da **diferença** entre treino e validação e da comparação com a baseline.", "The diagnosis comes from the **gap** between training and validation and from the comparison with the baseline.")),
        escolha(("No Ridge, o que acontece quando o `alpha` fica **muito** grande?", "In Ridge, what happens when `alpha` gets **very** large?"), [
            op("Os coeficientes encolhem e a curva fica lisa, até rígida demais", "Coefficients shrink and the curve flattens, until too rigid", "Isso. Freio forte demais vira subajuste: a curva quase deita.", "Yes. Too strong a brake becomes underfitting: the curve nearly goes flat.", True),
            op("O modelo passa a decorar cada um dos pontos do treino", "The model starts memorising every single training point", "É o contrário: decorar acontece com alpha perto de zero.", "It is the opposite: memorising happens with alpha near zero."),
            op("As colunas passam a ser padronizadas automaticamente", "The columns start being standardised automatically", "O Ridge não padroniza nada. Isso é trabalho do StandardScaler, antes dele.", "Ridge standardises nothing. That is the StandardScaler's job, before it."),
            op("O erro de treino e o de validação sempre caem juntos", "Training error and validation error always drop together", "Com alpha grande o erro de treino sobe. A validação melhora só até certo ponto.", "With a large alpha the training error rises. Validation improves only up to a point.")],
            [("O alpha é a força do freio. O que acontece se o freio trava?", "Alpha is the strength of the brake. What happens if the brake locks?"), ("Alpha pequeno: quase sem freio, risco de sobreajuste. Alpha grande: coeficientes perto de zero, risco de subajuste.", "Small alpha: almost no brake, risk of overfitting. Large alpha: coefficients near zero, risk of underfitting."),
             ("Com alpha = 1000, uma curva de grau 12 vira quase uma linha deitada na média.", "With alpha = 1000, a degree-12 curve becomes almost a flat line at the mean.")],
            ("O `alpha` tem um ponto bom no meio, e quem acha esse ponto é a validação.", "`alpha` has a sweet spot in the middle, and validation is what finds it.")),
        escolha(("A estação tem 20 colunas de sensores e desconfia que metade não serve para nada. Qual regularização ajuda mais a descobrir quais?", "The station has 20 sensor columns and suspects half of them are useless. Which regularisation helps most to find out which ones?"), [
            op("Lasso, porque pode zerar coeficientes inúteis", "Lasso, because it can zero out useless coefficients", "Isso. Coeficiente zerado é coluna descartada pelo próprio modelo.", "Yes. A zeroed coefficient is a column the model itself discarded.", True),
            op("Ridge, porque é a única que aceita muitas colunas", "Ridge, because it is the only one that accepts many columns", "As duas aceitam muitas colunas. O Ridge encolhe, mas raramente zera.", "Both accept many columns. Ridge shrinks, but rarely zeroes."),
            op("Lasso, porque dispensa a validação para escolher o alpha", "Lasso, because it needs no validation to choose alpha", "Lasso também precisa de alpha escolhido na validação.", "Lasso also needs alpha chosen on validation."),
            op("Nenhuma: regularização só funciona com polinômios", "Neither: regularisation only works with polynomials", "Funciona com qualquer regressão linear, com ou sem polinômio.", "It works with any linear regression, with or without polynomials.")],
            [("Qual das duas pode deixar um coeficiente exatamente em zero?", "Which of the two can leave a coefficient at exactly zero?"), ("Ridge encolhe tudo um pouco; Lasso zera o que não ajuda.", "Ridge shrinks everything a little; Lasso zeroes what does not help."),
             ("Com 50 perguntas num questionário, o Lasso pode dizer: “só 8 importam para prever a nota”.", "With 50 questions in a survey, Lasso may say: “only 8 matter for predicting the score”.")],
            ("**Ridge** encolhe; **Lasso** encolhe e zera. Para escolher colunas, o Lasso ajuda.", "**Ridge** shrinks; **Lasso** shrinks and zeroes. For picking columns, Lasso helps.")),
    ], ("**Sobreajuste**: ótimo no treino, ruim na validação. **Regularização** (Ridge encolhe, Lasso zera) põe freio nos coeficientes; o `alpha` se escolhe na validação.", "**Overfitting**: great on training, bad on validation. **Regularisation** (Ridge shrinks, Lasso zeroes) brakes the coefficients; `alpha` is chosen on validation.")),

    licao(("Regressão em Python", "Regression in Python"), 6, [
        ideia(("O mesmo ritual", "The same ritual"), [
            ("A `LinearRegression` segue o ritual de sempre: cria, `fit`, `predict`. Depois do `fit`, a inclinação fica em `coef_` e o intercepto em `intercept_`.",
             "`LinearRegression` follows the usual ritual: create, `fit`, `predict`. After `fit`, the slope is in `coef_` and the intercept in `intercept_`."),
            ("Para medir, `mean_absolute_error(y_real, y_previsto)`, sempre na validação.", "To measure, `mean_absolute_error(y_true, y_pred)`, always on validation.")],
            trecho=P('from sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import mean_absolute_error\n\nmodelo = LinearRegression()\nmodelo.fit(x_treino, y_treino)\nmean_absolute_error(y_val, modelo.predict(x_val))',
                     'from sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import mean_absolute_error\n\nmodel = LinearRegression()\nmodel.fit(X_train, y_train)\nmean_absolute_error(y_val, model.predict(X_val))')),
        ideia(("Sem baseline, sem conversa", "No baseline, no deal"), [
            ("Todo MAE que chegar na minha mesa vem com o MAE do `DummyRegressor` ao lado. “Erra 5 kWh” só é bom se prever a média errasse bem mais.",
             "Every MAE that lands on my desk comes with the `DummyRegressor` MAE beside it. “Misses by 5 kWh” is only good if predicting the mean missed by much more.")], quem="tavares"),
    ], [
        codigo(("Treine a regressão linear da temperatura para o consumo, meça o MAE na **validação** e compare com a baseline.", "Train the linear regression from temperature to energy use, measure the MAE on **validation** and compare it with the baseline."),
               '''import numpy as np
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

rng = np.random.default_rng(4)
temperatura = rng.uniform(18, 34, size=(40, 1))  # °C, dados inventados || °C, made-up data
consumo = 4 * temperatura[:, 0] - 20 + rng.normal(0, 5, 40)  # kWh
x_treino, x_val = temperatura[:30], temperatura[30:]
y_treino, y_val = consumo[:30], consumo[30:]

modelo = LinearRegression()
modelo.___(x_treino, y_treino)
mae_modelo = mean_absolute_error(y_val, modelo.predict(___))

base = DummyRegressor(strategy="mean").fit(x_treino, y_treino)
mae_base = mean_absolute_error(y_val, base.predict(x_val))

print("MAE «do modelo|of the model»:", round(mae_modelo, 2), "| MAE «da baseline|of the baseline»:", round(mae_base, 2))
print("«inclinação|slope»:", round(modelo.coef_[0], 2), "| «intercepto|intercept»:", round(modelo.intercept_, 1))
plotar(x_treino, y_treino, nome="treino")
plotar(x_treino, modelo.predict(x_treino), tipo="linha", tinta="ambar", nome="«reta|line»")''',
               '''import numpy as np
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

rng = np.random.default_rng(4)
temperatura = rng.uniform(18, 34, size=(40, 1))  # °C, dados inventados || °C, made-up data
consumo = 4 * temperatura[:, 0] - 20 + rng.normal(0, 5, 40)  # kWh
x_treino, x_val = temperatura[:30], temperatura[30:]
y_treino, y_val = consumo[:30], consumo[30:]

modelo = LinearRegression()
modelo.fit(x_treino, y_treino)
mae_modelo = mean_absolute_error(y_val, modelo.predict(x_val))

base = DummyRegressor(strategy="mean").fit(x_treino, y_treino)
mae_base = mean_absolute_error(y_val, base.predict(x_val))

print("MAE «do modelo|of the model»:", round(mae_modelo, 2), "| MAE «da baseline|of the baseline»:", round(mae_base, 2))
print("«inclinação|slope»:", round(modelo.coef_[0], 2), "| «intercepto|intercept»:", round(modelo.intercept_, 1))
plotar(x_treino, y_treino, nome="treino")
plotar(x_treino, modelo.predict(x_treino), tipo="linha", tinta="ambar", nome="«reta|line»")''',
               [('_usa(_codigo, "fit")', "O modelo precisa aprender antes de prever: `modelo.fit(x_treino, y_treino)`.", "The model has to learn before predicting: `model.fit(X_train, y_train)`."),
                ('_perto(mae_modelo, 4.645)', "O MAE deve ser medido na validação: preveja com `x_val` e compare com `y_val`.", "The MAE must be measured on validation: predict with `X_val` and compare with `y_val`."),
                ('mae_modelo < mae_base', "O modelo deveria ganhar da baseline.", "The model should beat the baseline."),
                ('len(_camadas) == 2', "Deixe as duas camadas na prancha: os pontos e a reta.", "Keep both layers on the board: the points and the line.")],
               [("Qual método ensina o modelo, e com que dados ele deve ser avaliado?", "Which method teaches the model, and on what data should it be scored?"), ("`fit` com o treino; `predict` com a validação, para comparar com `y_val`.", "`fit` with training; `predict` with validation, to compare with `y_val`."),
                ("Para medir num conjunto de teste: `mean_absolute_error(y_teste, modelo.predict(x_teste))`.", "To measure on a test set: `mean_absolute_error(y_test, model.predict(X_test))`.")],
               ("MAE de 4,6 kWh contra 16,3 da baseline. A reta achou uns 4,2 kWh por grau, perto do que você achou à mão.", "MAE of 4.6 kWh against 16.3 for the baseline. The line found about 4.2 kWh per degree, close to what you found by hand."),
               pacotes=["sklearn"], pecas=["fit", "predict", "x_val", "x_treino"],
               painel={"eixos": {"x": P("temperatura do dia (°C)", "day temperature (°C)"), "y": P("consumo (kWh)", "energy use (kWh)")}}),
        escolha(("A reta saiu com `coef_` = 4,2. O que isso quer dizer para a estação?", "The line came out with `coef_` = 4.2. What does that mean for the station?"), [
            op("Cada grau a mais soma uns 4,2 kWh no consumo previsto", "Each extra degree adds about 4.2 kWh to predicted use", "Isso. A inclinação diz quanto o alvo muda quando o atributo sobe uma unidade.", "Yes. The slope says how much the target changes when the feature goes up by one unit.", True),
            op("A previsão erra, em média, uns 4,2 kWh por dia na validação", "The prediction misses by about 4.2 kWh a day on validation", "Esse seria o MAE. O `coef_` é a inclinação da reta.", "That would be the MAE. `coef_` is the slope of the line."),
            op("A 4,2 °C a estação não gastaria energia nenhuma", "At 4.2 °C the station would use no energy at all", "Isso confunde inclinação com o ponto onde a reta cruza o zero.", "That mixes up the slope with the point where the line crosses zero."),
            op("A temperatura explica 4,2% de todo o consumo da estação", "Temperature explains 4.2% of all the station's energy use", "O coeficiente não é porcentagem. Está em kWh por grau.", "The coefficient is not a percentage. It is in kWh per degree.")],
            [("Qual é a unidade de `coef_` aqui?", "What is the unit of `coef_` here?"), ("Na reta y = a·x + b, `a` é quanto y muda quando x sobe 1.", "In the line y = a·x + b, `a` is how much y changes when x goes up by 1."),
             ("Se o preço de uma casa tem coeficiente 3000 por m², cada m² a mais soma 3000 ao preço previsto.", "If a house price has a coefficient of 3000 per m², each extra m² adds 3000 to the predicted price.")],
            ("O coeficiente é uma taxa: quanto o alvo muda por unidade do atributo. É o que torna a regressão linear fácil de explicar.", "The coefficient is a rate: how much the target changes per unit of the feature. It is what makes linear regression easy to explain.")),
        numero(("Uma reta de consumo tem inclinação 4 e intercepto −20. Quanto ela prevê, em kWh, para um dia de **30 °C**?", "An energy line has slope 4 and intercept −20. How much does it predict, in kWh, for a **30 °C** day?"), 100,
               [("Substitua x por 30 em y = a·x + b.", "Put 30 in for x in y = a·x + b."), ("y = 4 × 30 + (−20).", "y = 4 × 30 + (−20)."), ("Com inclinação 2 e intercepto 10, para x = 5: 2 × 5 + 10 = 20.", "With slope 2 and intercept 10, for x = 5: 2 × 5 + 10 = 20.")],
               ("4 × 30 − 20 = 100 kWh.", "4 × 30 − 20 = 100 kWh."), tol=0.5, unidade=("kWh", "kWh"),
               erros=[(120, "Faltou somar o intercepto, que é −20.", "You forgot to add the intercept, which is −20."), (140, "O intercepto é negativo: 120 − 20, não 120 + 20.", "The intercept is negative: 120 − 20, not 120 + 20.")]),
    ], ("`LinearRegression().fit(X, y)`: inclinação em `coef_`, intercepto em `intercept_`. Meça com `mean_absolute_error` na validação, sempre ao lado da baseline.", "`LinearRegression().fit(X, y)`: slope in `coef_`, intercept in `intercept_`. Measure with `mean_absolute_error` on validation, always beside the baseline.")),
]

DESAFIO = licao(("A curva de grau 12", "The degree-12 curve"), 9, [
    ideia(("Erro quase zero", "Almost zero error"), [
        ("A Nina ajustou um polinômio de grau 12 ao consumo e mostrou um MAE de treino de 3 kWh. Na validação, passa de 60. Parece um modelo que decorou as 15 leituras de treino.",
         "Nina fitted a degree-12 polynomial to energy use and showed a training MAE of 3 kWh. On validation, it goes past 60. It looks like a model that memorised its 15 training readings."),
        ("Mantenha o grau 12, mas ponha um freio: Ridge, com o `alpha` escolhido na **validação**. O teste é aberto uma vez, no fim, e o número dele vai para o relatório ao lado da baseline. Dados inventados.",
         "Keep degree 12, but add a brake: Ridge, with `alpha` chosen on **validation**. The test set is opened once, at the end, and its number goes into the report beside the baseline. Made-up data.")], quem="tavares"),
], [
    codigo(("Teste seis forças de freio, escolha o `alpha` pela validação e só então meça o teste, uma vez.", "Try six brake strengths, choose `alpha` on validation and only then score the test set, once."),
           '''import numpy as np
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import mean_absolute_error
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

rng = np.random.default_rng(11)
temperatura = rng.uniform(16, 36, size=(45, 1)).round(1)
consumo = (0.2 * (temperatura[:, 0] - 24) ** 2 + 2 * temperatura[:, 0] + 40 + rng.normal(0, 8, 45)).round(1)
x_treino, y_treino = temperatura[:15], consumo[:15]
x_val, y_val = temperatura[15:30], consumo[15:30]
x_teste, y_teste = temperatura[30:], consumo[30:]

# o modelo da Nina: grau 12, sem freio || Nina's model: degree 12, no brake
nina = make_pipeline(PolynomialFeatures(12), StandardScaler(), LinearRegression()).fit(x_treino, y_treino)
print("Nina | treino:", round(mean_absolute_error(y_treino, nina.predict(x_treino)), 1), "| val:", round(mean_absolute_error(y_val, nina.predict(x_val)), 1))

erros = {}
for alfa in [0.001, 0.01, 0.1, 1, 10, 100]:
    modelo = make_pipeline(PolynomialFeatures(12), StandardScaler(), Ridge(alpha=alfa)).fit(x_treino, y_treino)
    erros[alfa] = mean_absolute_error(___, modelo.predict(___))
melhor = min(erros, key=erros.get)
print("«MAE de validação por alpha|validation MAE by alpha»:", {a: round(e, 1) for a, e in erros.items()}, "| «melhor|best»:", melhor)

final = make_pipeline(PolynomialFeatures(12), StandardScaler(), Ridge(alpha=___)).fit(x_treino, y_treino)
mae_teste = mean_absolute_error(y_teste, final.predict(x_teste))  # o teste, uma vez só || the test set, once only
mae_base = mean_absolute_error(y_teste, [y_treino.mean()] * len(y_teste))
print("«teste|test» | Ridge:", round(mae_teste, 1), "| baseline:", round(mae_base, 1))

grade = np.linspace(x_treino.min(), x_treino.max(), 80).reshape(-1, 1)
plotar(x_treino, y_treino, nome="treino")
plotar(grade, nina.predict(grade), tipo="linha", tinta="vermelho", nome="«Nina, sem freio|Nina, no brake»")
plotar(grade, final.predict(grade), tipo="linha", tinta="ambar", nome="Ridge")''',
           '''import numpy as np
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import mean_absolute_error
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

rng = np.random.default_rng(11)
temperatura = rng.uniform(16, 36, size=(45, 1)).round(1)
consumo = (0.2 * (temperatura[:, 0] - 24) ** 2 + 2 * temperatura[:, 0] + 40 + rng.normal(0, 8, 45)).round(1)
x_treino, y_treino = temperatura[:15], consumo[:15]
x_val, y_val = temperatura[15:30], consumo[15:30]
x_teste, y_teste = temperatura[30:], consumo[30:]

# o modelo da Nina: grau 12, sem freio || Nina's model: degree 12, no brake
nina = make_pipeline(PolynomialFeatures(12), StandardScaler(), LinearRegression()).fit(x_treino, y_treino)
print("Nina | treino:", round(mean_absolute_error(y_treino, nina.predict(x_treino)), 1), "| val:", round(mean_absolute_error(y_val, nina.predict(x_val)), 1))

erros = {}
for alfa in [0.001, 0.01, 0.1, 1, 10, 100]:
    modelo = make_pipeline(PolynomialFeatures(12), StandardScaler(), Ridge(alpha=alfa)).fit(x_treino, y_treino)
    erros[alfa] = mean_absolute_error(y_val, modelo.predict(x_val))
melhor = min(erros, key=erros.get)
print("«MAE de validação por alpha|validation MAE by alpha»:", {a: round(e, 1) for a, e in erros.items()}, "| «melhor|best»:", melhor)

final = make_pipeline(PolynomialFeatures(12), StandardScaler(), Ridge(alpha=melhor)).fit(x_treino, y_treino)
mae_teste = mean_absolute_error(y_teste, final.predict(x_teste))  # o teste, uma vez só || the test set, once only
mae_base = mean_absolute_error(y_teste, [y_treino.mean()] * len(y_teste))
print("«teste|test» | Ridge:", round(mae_teste, 1), "| baseline:", round(mae_base, 1))

grade = np.linspace(x_treino.min(), x_treino.max(), 80).reshape(-1, 1)
plotar(x_treino, y_treino, nome="treino")
plotar(grade, nina.predict(grade), tipo="linha", tinta="vermelho", nome="«Nina, sem freio|Nina, no brake»")
plotar(grade, final.predict(grade), tipo="linha", tinta="ambar", nome="Ridge")''',
           [('melhor == 10', "O alpha deve ser escolhido pelo erro na **validação**: `mean_absolute_error(y_val, modelo.predict(x_val))`. Medindo no treino, ganha sempre o menor freio.", "Alpha must be chosen by the error on **validation**: `mean_absolute_error(y_val, model.predict(X_val))`. Measured on training, the weakest brake always wins."),
            ('_perto(erros[10], 5.11, 0.02)', "Os erros de validação não batem. Compare `y_val` com as previsões para `x_val`.", "The validation errors do not match. Compare `y_val` with the predictions for `X_val`."),
            ('final[-1].alpha == melhor', "O modelo final usa o alpha escolhido: `Ridge(alpha=melhor)`.", "The final model uses the chosen alpha: `Ridge(alpha=best)`."),
            ('mae_teste < mae_base', "O Ridge final deveria ganhar da baseline no teste.", "The final Ridge should beat the baseline on the test set."),
            ('len(_camadas) == 3', "Deixe as três camadas na prancha: pontos, curva da Nina e curva do Ridge.", "Keep the three layers on the board: points, Nina's curve and the Ridge curve.")],
           [("Em qual pilha a escolha do alpha pode olhar?", "Which pile can the choice of alpha look at?"), ("Dentro do laço, meça com `y_val` e `x_val`. No final, use o `melhor` que o laço achou.", "Inside the loop, measure with `y_val` and `X_val`. At the end, use the `best` the loop found."),
            ("Para escolher a profundidade de uma árvore: `erros[p] = mean_absolute_error(y_val, arvore.predict(x_val))`, depois `min(erros, key=erros.get)`.", "To choose a tree's depth: `errors[d] = mean_absolute_error(y_val, tree.predict(X_val))`, then `min(errors, key=errors.get)`.")],
           ("O freio 10 venceu na validação (5,1 kWh contra mais de 60 da curva da Nina). No teste, aberto uma vez, deu 7,8 kWh contra 19,1 da baseline. Na prancha, a curva vermelha dá voltas; a âmbar segue a tendência.", "Brake 10 won on validation (5.1 kWh against over 60 for Nina's curve). On the test set, opened once, it scored 7.8 kWh against 19.1 for the baseline. On the board, the red curve loops around; the amber one follows the trend."),
           pacotes=["sklearn"], pecas=["y_val", "x_val", "melhor", "y_treino", "x_treino"],
           painel={"eixos": {"x": P("temperatura do dia (°C)", "day temperature (°C)"), "y": P("consumo (kWh)", "energy use (kWh)")}}),
    escolha(("Que número vai para o relatório de energia do Dr. Tavares?", "Which number goes into Dr. Tavares's energy report?"), [
        op("O MAE de teste do Ridge escolhido, ao lado da baseline", "The chosen Ridge's test MAE, beside the baseline", "Isso. Um número que não participou de nenhuma escolha, com a régua mínima ao lado.", "Yes. A number that took part in no choice, with the minimum bar beside it.", True),
        op("O MAE de treino da Nina, que mostra o modelo quase perfeito", "Nina's training MAE, which shows an almost perfect model", "Erro de treino baixo com validação alta é sinal de decoreba, não de qualidade.", "Low training error with high validation error signals memorising, not quality."),
        op("O menor MAE de validação entre os seis valores de alpha testados", "The lowest validation MAE among the six alpha values tried", "Ele ajudou a escolher, então é um pouco otimista. O número final vem do teste.", "It helped choose, so it is a bit optimistic. The final number comes from the test set."),
        op("O MAE de teste dos seis alphas, para mostrar qual saiu melhor", "The test MAE of all six alphas, to show which came out best", "Aí o teste vira validação: escolher olhando o teste infla o resultado.", "Then the test set becomes validation: choosing by looking at it inflates the result.")],
        [("Qual desses números não ajudou em nenhuma escolha?", "Which of these numbers helped with no choice at all?"), ("Escolhe-se na validação; relata-se o teste, uma vez, com a baseline.", "Choose on validation; report the test, once, with the baseline."),
         ("Num campeonato, os treinos escolhem o time titular; o placar que conta é o do jogo.", "In a championship, practice picks the starting team; the score that counts is the match's.")],
        ("Relatório honesto: o modelo escolhido na validação, medido uma vez no teste, com a baseline ao lado.", "An honest report: the model chosen on validation, scored once on the test set, with the baseline beside it.")),
], ("Polinômio grande sem freio decora. **Ridge** com `alpha` escolhido na validação doma a curva; o teste, usado uma vez, dá o número do relatório.", "A big polynomial with no brake memorises. **Ridge** with `alpha` chosen on validation tames the curve; the test set, used once, gives the report's number."))
DESAFIO["entrega"] = P("A estação agora prevê o consumo de energia com erro de uns 8 kWh por dia, menos da metade da baseline, e sabe por que a curva da Nina enganava. O próximo pedido não é um número: é dizer se uma leitura é normal ou suspeita.",
                       "The station now predicts energy use with an error of about 8 kWh a day, less than half the baseline's, and knows why Nina's curve was misleading. The next request is not a number: it is saying whether a reading is normal or suspicious.")
