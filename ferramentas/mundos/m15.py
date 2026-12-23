"""Mundo 15 · Explain: explicar por que o modelo alertou, medir o erro por grupo e declarar os limites."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"coliformes": "coliforms", "salinidade": "salinity", "ficha": "record_id", "contaminada": "contaminated", "contaminadas": "contaminated_rows",
           "risco": "risk", "impureza": "impurity", "comunidade": "community", "previsto": "predicted", "errou": "wrong",
           "taxa_erro": "error_rate", "taxa_perdidas": "miss_rate", "escala": "scaler", "logistica": "logistic", "alerta": "alert",
           "contribuicao": "contribution", "motivo": "reason", "lido": "reading", "n_vila": "n_vila", "n_ponta": "n_ponta",
           "g_treino": "g_train", "g_teste": "g_test", "perm": "perm"})

MUNDO = {"numero": "15", "nome": "Explain", "lugar": "m15", "ato": 4,
         "titulo": P("Por que o alarme tocou?", "Why did the alarm go off?"),
         "abertura": P("Um modelo que alerta precisa saber explicar o alerta, e alguém precisa conferir se ele erra mais para alguns do que para outros.",
                       "A model that raises alerts must be able to explain them, and someone has to check whether it fails some people more than others."),
         "competencia": P("Explicar decisões do modelo, medir o erro por grupo e declarar os limites", "Explain model decisions, measure error per group and state the limits")}

# Os mesmos dados nas duas missões de código: amostras de água sobre os bancos de ostra de duas comunidades.
DADOS = '''import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# dados inventados: amostras de água sobre os bancos de ostra || made-up data: water samples over the oyster beds
rng = np.random.default_rng(3)
n_vila, n_ponta = 160, 80
comunidade = np.array(["Vila do Rio"] * n_vila + ["Ponta da Barra"] * n_ponta)
n = n_vila + n_ponta
coliformes = rng.normal(50, 20, n)
chuva = rng.gamma(2, 10, n)
salinidade = rng.normal(30, 4, n)
risco = 0.07 * (coliformes - 50) + 0.08 * (chuva - 20)
contaminada = (risco + rng.normal(0, 0.8, n) > 0.5).astype(int)
lido = coliformes - np.where(comunidade == "Ponta da Barra", 30, 0)
dados = pd.DataFrame({"coliformes": np.clip(lido, 0, None).round(1), "chuva": chuva.round(1), "salinidade": salinidade.round(1),
                      "comunidade": comunidade, "contaminada": contaminada})

x = dados[["coliformes", "chuva", "salinidade"]]
y = dados["contaminada"]
x_treino, x_teste, y_treino, y_teste, g_treino, g_teste = train_test_split(
    x, y, dados["comunidade"], test_size=0.5, random_state=1, stratify=dados["comunidade"])
modelo = make_pipeline(StandardScaler(), LogisticRegression()).fit(x_treino, y_treino)
'''

LICOES = [
    licao(("Por que este alerta?", "Why this alert?"), 4, [
        ideia(("A pergunta da comunidade", "The community's question"), [
            ("O modelo da estação avisa as comunidades de pescadores quando as ostras de um banco podem estar **contaminadas**. Ontem ele alertou a Ponta da Barra, e a primeira pergunta foi: “por quê?”.",
             "The station's model warns fishing communities when the oysters in a bed may be **contaminated**. Yesterday it alerted Ponta da Barra, and the first question was: “why?”."),
            ("Num modelo linear, como a regressão logística, a resposta está nos **coeficientes**. Cada atributo empurra a pontuação: **contribuição = coeficiente × valor**. Positiva empurra para o alerta; negativa, para longe dele.",
             "In a linear model, such as logistic regression, the answer is in the **coefficients**. Each feature pushes the score: **contribution = coefficient × value**. Positive pushes towards the alert; negative pushes away from it.")],
            quem="tavares",
            termo=(("Coeficiente", "Coefficient"), ("O peso que um modelo linear dá a um atributo. Com os atributos padronizados, dá para comparar os pesos entre si.", "The weight a linear model gives a feature. With standardised features, the weights can be compared with each other."))),
        ideia(("A conta de um alerta", "The arithmetic of one alert"), [
            ("Com os atributos padronizados (o `z` diz quantos desvios-padrão a amostra está acima ou abaixo da média), os coeficientes ficam na mesma régua. Somando as contribuições e o intercepto, sai a pontuação que vira probabilidade.",
             "With standardised features (`z` says how many standard deviations the sample sits above or below the mean), the coefficients share one ruler. Adding the contributions and the intercept gives the score that becomes a probability."),
            ("Uma explicação assim diz **o que pesou no modelo**. Ela não diz o que causou a contaminação no mundo real.",
             "An explanation like this says **what weighed in the model**. It does not say what caused the contamination in the real world.")],
            tabela={"colunas": [P("atributo", "feature"), P("coeficiente", "coefficient"), P("z da amostra", "sample z")],
                    "linhas": [[P("coliformes", "coliforms"), 1.6, -0.5], [P("chuva (48 h)", "rain (48 h)"), 1.4, 2.0], [P("salinidade", "salinity"), -0.3, 1.0]],
                    "legenda": P("O alerta de ontem na Ponta da Barra (intercepto: -0.4)", "Yesterday's alert at Ponta da Barra (intercept: -0.4)")}),
    ], [
        numero(("Pela tabela, qual é a **contribuição da chuva** para o alerta de ontem?", "From the table, what is the **rain contribution** to yesterday's alert?"), 2.8,
               [("A contribuição junta duas colunas da tabela. Quais?", "The contribution combines two columns of the table. Which ones?"),
                ("Contribuição = coeficiente × z.", "Contribution = coefficient × z."),
                ("Para coliformes: 1.6 × (-0.5) = -0.8.", "For coliforms: 1.6 × (-0.5) = -0.8.")],
               ("1.4 × 2.0 = 2.8. É a maior contribuição da amostra: choveu dois desvios-padrão acima do normal.", "1.4 × 2.0 = 2.8. It is the sample's largest contribution: rain was two standard deviations above normal."), tol=0.05,
               erros=[(1.4, "Esse é só o coeficiente. Multiplique pelo z da amostra.", "That is only the coefficient. Multiply by the sample's z."),
                      (3.4, "Você somou coeficiente e z. A contribuição é o produto.", "You added the coefficient and z. The contribution is the product."),
                      (1.3, "Essa é a pontuação total (todas as contribuições mais o intercepto). A pergunta é só a da chuva.", "That is the total score (all contributions plus the intercept). The question is only about rain.")]),
        escolha(("Nina treinou o modelo **sem padronizar**: o coeficiente da salinidade (em g/L) deu 0.9 e o da chuva (em mm) deu 0.05. Ela concluiu que a salinidade importa 18 vezes mais. Onde está o erro?",
                 "Nina trained the model **without standardising**: the salinity coefficient (in g/L) came out 0.9 and the rain one (in mm) 0.05. She concluded salinity matters 18 times more. Where is the mistake?"), [
            op("O coeficiente depende da unidade; só dá para comparar depois de padronizar", "Coefficients depend on units; compare them only after standardising", "Isso. Chuva varia dezenas de mm; um coeficiente pequeno vezes um número grande pode pesar muito.", "Yes. Rain varies by tens of mm; a small coefficient times a large number can weigh a lot.", True),
            op("Coeficientes de regressão logística nunca podem ser lidos como importância de nenhum tipo", "Logistic regression coefficients can never be read as importance of any kind", "Podem, com cuidado: na mesma escala, o tamanho do coeficiente diz quanto o atributo pesa.", "They can, with care: on the same scale, a coefficient's size says how much the feature weighs."),
            op("Ela deveria comparar o sinal dos coeficientes, que é o que mede o tamanho do efeito", "She should compare the signs of the coefficients, which is what measures effect size", "O sinal diz a direção (a favor ou contra o alerta), não o tamanho.", "The sign gives the direction (for or against the alert), not the size."),
            op("O certo é comparar os valores brutos dos atributos, sem olhar para o modelo", "The right way is to compare the raw feature values, without looking at the model", "Valores brutos não dizem quanto o modelo usa cada atributo.", "Raw values do not say how much the model uses each feature.")],
            [("Se a chuva fosse medida em metros, o coeficiente mudaria?", "If rain were measured in metres, would the coefficient change?"),
             ("Coeficiente × valor é o que pesa; o coeficiente sozinho carrega a unidade do atributo.", "Coefficient × value is what weighs; the coefficient alone carries the feature's unit."),
             ("Preço de casa: 0.002 por m² parece pouco, mas uma casa tem 100 m² a mais que outra.", "House price: 0.002 per m² looks tiny, but one house has 100 m² more than another.")],
            ("Para comparar coeficientes, padronize os atributos antes: aí todos falam a mesma língua.", "To compare coefficients, standardise the features first: then they all speak the same language.")),
        escolha(("O pescador quer uma frase, não uma tabela. Qual explica o alerta de ontem com honestidade?", "The fisher wants a sentence, not a table. Which one explains yesterday's alert honestly?"), [
            op("Choveu muito em 48 h, e isso pesou mais que os coliformes baixos", "Heavy rain in 48 h weighed more than the low coliforms", "Isso: diz o que mais pesou, na língua de quem recebe o alerta, sem prometer causa.", "Yes: it says what weighed most, in the language of whoever gets the alert, without claiming cause.", True),
            op("O modelo calculou uma probabilidade alta, então as ostras com certeza estão contaminadas", "The model computed a high probability, so the oysters are certainly contaminated", "Probabilidade alta não é certeza, e a frase não explica nada do porquê.", "High probability is not certainty, and the sentence explains nothing about why."),
            op("Os coliformes estavam altos e foram eles que dispararam o alerta desta vez", "Coliforms were high and they were what triggered the alert this time", "Os coliformes estavam abaixo da média e empurraram contra o alerta (-0.8).", "Coliforms were below average and pushed against the alert (-0.8)."),
            op("A chuva provou que existe esgoto chegando ao banco de ostras da Ponta", "The rain proved that sewage is reaching the Ponta oyster bed", "O modelo achou uma associação. Provar a origem pede outra investigação.", "The model found an association. Proving the source takes another investigation.")],
            [("Qual contribuição foi a maior, e qual empurrou contra?", "Which contribution was the largest, and which pushed against?"),
             ("Explicação honesta: o que pesou, em palavras simples, sem virar prova de causa.", "An honest explanation: what weighed, in plain words, without becoming proof of cause."),
             ("“O cartão foi bloqueado porque a compra foi de madrugada e em outro país” explica sem acusar ninguém.", "“The card was blocked because the purchase was at night and abroad” explains without accusing anyone.")],
            ("Explique com as maiores contribuições, em palavras de quem recebe a decisão, e não transforme associação em causa.", "Explain with the largest contributions, in the words of whoever receives the decision, and do not turn association into cause.")),
    ], ("Num modelo linear com atributos padronizados, **contribuição = coeficiente × z**. Ela explica o que pesou no modelo, não o que causou o fato.", "In a linear model with standardised features, **contribution = coefficient × z**. It explains what weighed in the model, not what caused the event.")),

    licao(("O que pesa no modelo inteiro", "What weighs across the whole model"), 5, [
        ideia(("Duas réguas de importância", "Two importance rulers"), [
            ("Uma floresta traz pronta a `feature_importances_`: quanto cada atributo reduziu a impureza (o Gini) nos cortes, **medido no treino**. É rápida, mas favorece atributos com muitos valores diferentes, até ruído puro, como o número da ficha.",
             "A forest ships with `feature_importances_`: how much each feature reduced impurity (Gini) in its splits, **measured on training data**. It is fast, but it favours features with many distinct values, even pure noise, like the record number."),
            ("A **importância por permutação** embaralha uma coluna na **validação** e mede quanto o desempenho cai. Se embaralhar não muda nada, o modelo não precisa daquele atributo para prever dado novo.",
             "**Permutation importance** shuffles one column on the **validation** set and measures how much the score drops. If shuffling changes nothing, the model does not need that feature to predict new data.")],
            termo=(("Importância por permutação", "Permutation importance"), ("A queda no desempenho quando uma coluna é embaralhada em dados que o modelo não viu.", "The drop in score when one column is shuffled in data the model has not seen."))),
        ideia(("A curva de um atributo", "One feature's curve"), [
            ("E se eu quiser ver **como** a chuva mexe na previsão? Faço a chuva variar de 0 a 80 mm em todas as amostras, deixo o resto como está e tiro a média das previsões. Isso é a **dependência parcial**.",
             "And what if I want to see **how** rain moves the prediction? I make rain go from 0 to 80 mm in every sample, keep the rest as it is and average the predictions. That is **partial dependence**."),
            ("A curva mostra o comportamento do modelo. Ela continua sendo associação: o modelo só sabe o que os dados mostraram juntos.",
             "The curve shows the model's behaviour. It is still association: the model only knows what the data showed together.")], quem="nina",
            termo=(("Dependência parcial", "Partial dependence"), ("A previsão média do modelo quando um atributo varia e os outros ficam como estão.", "The model's average prediction as one feature varies and the others stay as they are."))),
    ], [
        banca(("Ponha em ordem os passos da importância por permutação de um atributo.", "Put the steps of one feature's permutation importance in order."),
              {"tipo": "ordenar", "cartoes": [
                  {"texto": P("Treinar o modelo só com o treino", "Train the model on the training set only"), "fb": P("Primeiro o modelo, aprendido sem ver a validação.", "First the model, learned without seeing validation.")},
                  {"texto": P("Medir o desempenho na validação, com tudo intacto", "Measure the score on validation, with everything intact"), "fb": P("Essa é a referência para comparar.", "This is the reference to compare against.")},
                  {"texto": P("Embaralhar só a coluna do atributo na validação", "Shuffle only that feature's column on validation"), "fb": P("Embaralhar quebra a ligação do atributo com o alvo e mantém o resto.", "Shuffling breaks the feature's link to the target and keeps the rest.")},
                  {"texto": P("Medir de novo e calcular a queda", "Measure again and compute the drop"), "fb": P("A queda é a importância daquele atributo.", "The drop is that feature's importance.")},
                  {"texto": P("Repetir o sorteio várias vezes e tirar a média", "Repeat the shuffle several times and average"), "fb": P("Um sorteio só pode dar sorte ou azar; a média é estável.", "A single shuffle can be lucky or unlucky; the average is stable.")}]},
              [("Antes de medir uma queda, o que você precisa ter medido?", "Before measuring a drop, what do you need to have measured?"),
               ("Modelo treinado, referência na validação, embaralha, mede de novo, repete.", "Trained model, reference on validation, shuffle, measure again, repeat."),
               ("Para saber quanto um jogador faz falta: placar com ele, placar sem ele, vários jogos.", "To know how much a player is missed: score with them, score without them, several games.")],
              ("A importância por permutação é uma comparação: desempenho com o atributo intacto contra desempenho com ele embaralhado, em dados novos.", "Permutation importance is a comparison: score with the feature intact versus score with it shuffled, on new data."),
              previsao=(("O número da ficha é só um contador. Embaralhar essa coluna na validação deve derrubar o desempenho…", "The record number is just a counter. Shuffling that column on validation should drop the score…"),
                        [("quase nada", "almost nothing"), ("bastante, porque a floresta usou a ficha em vários cortes", "a lot, because the forest used it in many splits"), ("para zero", "to zero")], 0,
                        ("Ficha não carrega informação sobre contaminação; embaralhar não deveria fazer falta em dados novos.", "The record number carries no information about contamination; shuffling it should not be missed on new data."))),
        codigo(("Compare as duas réguas: a floresta já calculou a importância por impureza. Calcule a por permutação **na validação**.", "Compare the two rulers: the forest already computed impurity importance. Compute permutation importance **on validation**."),
               '''import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(15)
n = 240
dados = pd.DataFrame({
    "coliformes": rng.normal(50, 20, n).round(1),
    "chuva": rng.gamma(2, 10, n).round(1),
    "salinidade": rng.normal(30, 4, n).round(1),
    "ficha": rng.permutation(n),  # número da ficha: não deveria importar || record number: should not matter
})
risco = 0.07 * (dados["coliformes"] - 50) + 0.08 * (dados["chuva"] - 20)
dados["contaminada"] = (risco + rng.normal(0, 0.8, n) > 0.5).astype(int)

x = dados.drop(columns="contaminada")
y = dados["contaminada"]
x_treino, x_val, y_treino, y_val = train_test_split(x, y, test_size=0.3, random_state=0, stratify=y)
modelo = RandomForestClassifier(n_estimators=50, random_state=0).fit(x_treino, y_treino)

impureza = modelo.feature_importances_
perm = permutation_importance(modelo, ___, ___, n_repeats=10, random_state=0)
for nome, a, b in zip(x.columns, impureza, perm.importances_mean):
    print(f"{nome:11s} impureza={a:.3f}  «permutação|permutation»={b:.3f}")
plotar(list(x.columns), perm.importances_mean, tipo="barras", nome="«permutação|permutation»")''',
               '''import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(15)
n = 240
dados = pd.DataFrame({
    "coliformes": rng.normal(50, 20, n).round(1),
    "chuva": rng.gamma(2, 10, n).round(1),
    "salinidade": rng.normal(30, 4, n).round(1),
    "ficha": rng.permutation(n),  # número da ficha: não deveria importar || record number: should not matter
})
risco = 0.07 * (dados["coliformes"] - 50) + 0.08 * (dados["chuva"] - 20)
dados["contaminada"] = (risco + rng.normal(0, 0.8, n) > 0.5).astype(int)

x = dados.drop(columns="contaminada")
y = dados["contaminada"]
x_treino, x_val, y_treino, y_val = train_test_split(x, y, test_size=0.3, random_state=0, stratify=y)
modelo = RandomForestClassifier(n_estimators=50, random_state=0).fit(x_treino, y_treino)

impureza = modelo.feature_importances_
perm = permutation_importance(modelo, x_val, y_val, n_repeats=10, random_state=0)
for nome, a, b in zip(x.columns, impureza, perm.importances_mean):
    print(f"{nome:11s} impureza={a:.3f}  «permutação|permutation»={b:.3f}")
plotar(list(x.columns), perm.importances_mean, tipo="barras", nome="«permutação|permutation»")''',
               [('_usa(_codigo, "permutation_importance")', "Use `permutation_importance(modelo, X, y, ...)` e guarde o resultado em `perm`.", "Use `permutation_importance(model, X, y, ...)` and store the result in `perm`."),
                ('not _perto(perm.importances_mean[1], 0.152, 0.05)', "Esses números saíram do treino, onde a floresta já decorou tudo. Passe `x_val, y_val`.", "These numbers came from the training set, which the forest already memorised. Pass `X_val, y_val`."),
                ('_perto(perm.importances_mean[0], 0.226, 0.05)', "A permutação precisa ser medida na validação: `permutation_importance(modelo, x_val, y_val, ...)`.", "Permutation must be measured on validation: `permutation_importance(model, X_val, y_val, ...)`."),
                ('abs(perm.importances_mean[3]) < 0.02', "A importância da ficha na validação deveria ficar perto de zero.", "The record number's importance on validation should be close to zero."),
                ('len(_camadas) == 1', "Deixe o gráfico de barras na prancha.", "Keep the bar chart on the board.")],
               [("Qual parte dos dados o modelo nunca viu?", "Which part of the data has the model never seen?"),
                ("`permutation_importance(modelo, X, y, n_repeats=10, random_state=0)`: o X e o y são os da validação.", "`permutation_importance(model, X, y, n_repeats=10, random_state=0)`: X and y are the validation ones."),
                ("Num caso parecido: `permutation_importance(arvore, x_teste_final, y_teste_final, ...)` mediria no teste.", "In a similar case: `permutation_importance(tree, X_holdout, y_holdout, ...)` would measure on a holdout.")],
               ("Pela impureza, a ficha pesa quase tanto quanto a salinidade (0.12). Pela permutação, ela vale zero: a floresta usou a ficha para decorar o treino, e isso não serve para dado novo.",
                "By impurity, the record number weighs almost as much as salinity (0.12). By permutation it is worth zero: the forest used it to memorise the training set, which is useless for new data."),
               pacotes=["sklearn"], pecas=["x_val, y_val", "x_treino, y_treino", "x, y", "n_repeats=10"],
               painel={"eixos": {"x": P("atributo", "feature"), "y": P("queda na acurácia", "accuracy drop")}}),
        escolha(("A curva de dependência parcial da salinidade desce: água mais salgada, menos alerta. Nina propõe jogar sal no banco de ostras. O que você responde?",
                 "The salinity partial dependence curve goes down: saltier water, fewer alerts. Nina suggests throwing salt into the oyster bed. What do you answer?"), [
            op("A curva mostra o que o modelo associa, não o que causa", "The curve shows what the model associates, not what causes", "Isso. Água salgada costuma vir com maré cheia, que dilui o esgoto. O sal não limpa nada sozinho.", "Yes. Salty water usually comes with high tide, which dilutes sewage. Salt cleans nothing on its own.", True),
            op("Boa ideia, desde que a curva tenha sido calculada na validação e não no treino", "Good idea, as long as the curve was computed on validation and not training", "Validação mede o modelo melhor, mas não transforma associação em causa.", "Validation measures the model better, but it does not turn association into cause."),
            op("Boa ideia, porque a dependência parcial isola o efeito de um atributo de todos os outros", "Good idea, because partial dependence isolates one feature's effect from all others", "Ela mexe num atributo dentro do modelo. Isso não é um experimento no manguezal.", "It moves one feature inside the model. That is not an experiment in the mangrove."),
            op("Só se o coeficiente da salinidade também for negativo na regressão logística", "Only if the salinity coefficient is also negative in the logistic regression", "Dois modelos concordando continuam mostrando associação, não causa.", "Two models agreeing still show association, not cause.")],
            [("O modelo aprendeu com dados observados ou com um experimento em que alguém mexeu no sal?", "Did the model learn from observed data or from an experiment where someone changed the salt?"),
             ("Modelo preditivo aprende o que vem junto. Para saber o que causa, é preciso intervir ou desenhar um estudo.", "A predictive model learns what comes together. To know what causes, you need to intervene or design a study."),
             ("Quem leva guarda-chuva costuma pegar chuva. Esconder os guarda-chuvas não faz parar de chover.", "People carrying umbrellas tend to get rained on. Hiding the umbrellas will not stop the rain.")],
            ("Importância, coeficiente e dependência parcial descrevem o modelo. Nenhum deles prova causa no mundo.", "Importance, coefficients and partial dependence describe the model. None of them proves cause in the world.")),
    ], ("Importância por impureza vem do treino e infla ruído com muitos valores; **permutação na validação** mede o que serve para dado novo. Dependência parcial mostra o comportamento do modelo, não causa.",
        "Impurity importance comes from training and inflates noisy many-valued features; **permutation on validation** measures what helps on new data. Partial dependence shows model behaviour, not cause.")),

    licao(("Erra mais para quem?", "Who does it fail more?"), 6, [
        ideia(("A mesma acurácia, erros diferentes", "Same accuracy, different errors"), [
            ("A associação da Ponta da Barra reclamou: “o alerta nunca toca quando devia”. Quero o erro **separado por comunidade**, e o erro que machuca: ostra contaminada que o modelo deixou passar.",
             "The Ponta da Barra association complained: “the alert never goes off when it should”. I want the error **split by community**, and the error that hurts: contaminated oysters the model let through."),
            ("Um modelo pode ter a mesma acurácia geral para dois grupos e, mesmo assim, perder muito mais casos de um deles. Causas comuns: poucos exemplos do grupo, sensores diferentes, rótulos de pior qualidade.",
             "A model can have the same overall accuracy for two groups and still miss far more cases in one of them. Common causes: few examples from the group, different sensors, poorer labels.")], quem="tavares",
            termo=(("Taxa de falsos negativos", "False negative rate"), ("Dos casos positivos de verdade, a fração que o modelo deixou passar. É 1 menos o recall.", "Of the truly positive cases, the share the model missed. It is 1 minus recall."))),
        ideia(("Medir por grupo e escrever os limites", "Measure per group and write down the limits"), [
            ("Com o pandas é uma linha: `groupby` no grupo e média do erro. Para os falsos negativos, filtre antes só as amostras contaminadas.",
             "With pandas it is one line: `groupby` on the group and average the error. For false negatives, first keep only the contaminated samples."),
            ("Depois, escreva os **limites**: de onde vieram os dados, onde o modelo erra mais, que ele mostra associação e não causa, e para que ele **não** deve ser usado.",
             "Then write down the **limits**: where the data came from, where the model fails more, that it shows association and not cause, and what it must **not** be used for.")],
            trecho=P('resultados["errou"] = resultados["real"] != resultados["previsto"]\nresultados.groupby("comunidade")["errou"].mean()',
                     'results["wrong"] = results["real"] != results["predicted"]\nresults.groupby("community")["wrong"].mean()')),
    ], [
        numero(("Na Ponta da Barra, das **4** amostras contaminadas, o modelo deixou passar **2**. Na Vila do Rio, de **8**, deixou passar **1**. Qual é a taxa de falsos negativos da Ponta, em %?",
                "At Ponta da Barra, of the **4** contaminated samples, the model missed **2**. At Vila do Rio, of **8**, it missed **1**. What is the false negative rate at Ponta, in %?"), 50,
               [("Falso negativo: estava contaminada e o modelo disse que não.", "False negative: it was contaminated and the model said no."),
                ("Divida as perdidas pelo total de contaminadas **do mesmo grupo**.", "Divide the missed ones by the contaminated total **of the same group**."),
                ("Se de 10 doentes o exame não achou 3, a taxa de falsos negativos é 30%.", "If a test missed 3 of 10 sick patients, the false negative rate is 30%.")],
               ("2 de 4: 50%. Na Vila, 1 de 8: 12,5%. Quatro vezes mais ostras contaminadas passam despercebidas na Ponta.", "2 of 4: 50%. At Vila, 1 of 8: 12.5%. Four times as many contaminated oysters slip through at Ponta."), tol=0.5, unidade=("%", "%"),
               erros=[(12.5, "Essa é a taxa da Vila do Rio. A pergunta é sobre a Ponta da Barra.", "That is Vila do Rio's rate. The question is about Ponta da Barra."),
                      (25, "Você dividiu pelas contaminadas da Vila. Use as 4 da própria Ponta.", "You divided by Vila's contaminated samples. Use Ponta's own 4."),
                      (0.5, "Certo como fração. Escreva em porcentagem: 50.", "Right as a fraction. Write it as a percentage: 50.")]),
        codigo(("O teste tem 24 amostras, 12 de cada comunidade. Calcule a taxa de erro geral e a taxa de contaminadas perdidas **por comunidade**.", "The test has 24 samples, 12 from each community. Compute the overall error rate and the rate of missed contaminated samples **per community**."),
               '''import pandas as pd

resultados = pd.DataFrame({
    "comunidade": ["Vila do Rio"] * 12 + ["Ponta da Barra"] * 12,
    "real":     [1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0,   1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    "previsto": [1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0,   1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
})
resultados["errou"] = resultados["real"] != resultados["previsto"]
taxa_erro = resultados.groupby("comunidade")["errou"].mean()

contaminadas = resultados[resultados["real"] == ___]
taxa_perdidas = contaminadas.groupby(___)["errou"].mean()
print("«erro geral|overall error»:", taxa_erro.round(3).to_dict())
print("«contaminadas perdidas|missed contaminated»:", taxa_perdidas.round(3).to_dict())
plotar(list(taxa_perdidas.index), taxa_perdidas.values, tipo="barras", tinta="vermelho", nome="«perdidas|missed»")''',
               '''import pandas as pd

resultados = pd.DataFrame({
    "comunidade": ["Vila do Rio"] * 12 + ["Ponta da Barra"] * 12,
    "real":     [1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0,   1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    "previsto": [1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 0, 0,   1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
})
resultados["errou"] = resultados["real"] != resultados["previsto"]
taxa_erro = resultados.groupby("comunidade")["errou"].mean()

contaminadas = resultados[resultados["real"] == 1]
taxa_perdidas = contaminadas.groupby("comunidade")["errou"].mean()
print("«erro geral|overall error»:", taxa_erro.round(3).to_dict())
print("«contaminadas perdidas|missed contaminated»:", taxa_perdidas.round(3).to_dict())
plotar(list(taxa_perdidas.index), taxa_perdidas.values, tipo="barras", tinta="vermelho", nome="«perdidas|missed»")''',
               [('len(contaminadas) == 12', "Filtre só as contaminadas de verdade: `resultados[\"real\"] == 1`.", "Keep only the truly contaminated: `results[\"real\"] == 1`."),
                ('list(taxa_perdidas.index) == ["Ponta da Barra", "Vila do Rio"]', "Agrupe as contaminadas por comunidade: `groupby(\"comunidade\")`.", "Group the contaminated samples by community: `groupby(\"community\")`."),
                ('_perto(taxa_perdidas["Ponta da Barra"], 0.5) and _perto(taxa_perdidas["Vila do Rio"], 0.125)', "As taxas deveriam ser 0.5 na Ponta e 0.125 na Vila.", "The rates should be 0.5 at Ponta and 0.125 at Vila."),
                ('len(_camadas) == 1', "Deixe as barras na prancha.", "Keep the bars on the board.")],
               [("Entre as contaminadas, “errou” quer dizer o quê?", "Among the contaminated samples, what does “wrong” mean?"),
                ("Contaminada é `real == 1`. Entre elas, errar é deixar passar: a média de `errou` é a taxa de falsos negativos.", "Contaminated is `real == 1`. Among them, being wrong means missing it: the mean of `wrong` is the false negative rate."),
                ("Para a taxa de erro geral, o código já fez `resultados.groupby(\"comunidade\")[\"errou\"].mean()`. É o mesmo molde.", "For the overall error rate, the code already did `results.groupby(\"community\")[\"wrong\"].mean()`. Same pattern.")],
               ("Erro geral igual: 0.167 nas duas. Mas a Ponta perde metade das contaminadas, e a Vila só uma em oito. A acurácia sozinha escondia isso.", "Same overall error: 0.167 for both. But Ponta misses half of the contaminated samples, and Vila only one in eight. Accuracy alone was hiding it."),
               pacotes=["pandas"], pecas=["1", "0", '"comunidade"', '"previsto"'],
               painel={"eixos": {"x": P("comunidade", "community"), "y": P("contaminadas perdidas", "missed contaminated")}}),
        banca(("O relatório de limites vai para as duas comunidades. Separe o que o relatório **pode afirmar** do que ele **não pode**.", "The limits report goes to both communities. Sort what the report **can claim** from what it **cannot**."),
              {"tipo": "classificar", "categorias": [{"id": "pode", "texto": P("Pode afirmar", "Can claim")}, {"id": "nao", "texto": P("Não pode afirmar", "Cannot claim")}], "itens": [
                  {"texto": P("No teste, o modelo deixou passar metade das contaminadas da Ponta da Barra", "On the test, the model missed half of Ponta da Barra's contaminated samples"), "certa": "pode", "fb": P("É uma medida feita, com número e lugar. Pode e deve entrar.", "It is a measurement, with a number and a place. It can and must go in.")},
                  {"texto": P("No alerta de ontem, a chuva foi o atributo que mais pesou", "In yesterday's alert, rain was the feature that weighed most"), "certa": "pode", "fb": P("É o que as contribuições mostram sobre o modelo.", "That is what the contributions show about the model.")},
                  {"texto": P("A chuva causa a contaminação das ostras", "Rain causes the oyster contamination"), "certa": "nao", "fb": P("O modelo achou associação. Causa pede outro tipo de estudo.", "The model found an association. Cause needs another kind of study.")},
                  {"texto": P("O modelo funciona igual em qualquer manguezal do Brasil", "The model works the same in any mangrove in Brazil"), "certa": "nao", "fb": P("Ele só foi testado em duas comunidades daqui, e já erra diferente entre elas.", "It was only tested in two communities here, and it already fails differently between them.")},
                  {"texto": P("Quando o modelo fica quieto na Ponta, as ostras estão seguras", "When the model stays quiet at Ponta, the oysters are safe"), "certa": "nao", "fb": P("Com 50% de falsos negativos lá, o silêncio não garante nada.", "With 50% false negatives there, silence guarantees nothing.")}]},
              [("A frase é uma medida que você fez, ou uma promessa sobre algo que você não mediu?", "Is the sentence a measurement you made, or a promise about something you did not measure?"),
               ("Pode: números medidos, com o lugar e o grupo. Não pode: causa, lugares não testados, garantia.", "Can: measured numbers, with place and group. Cannot: cause, untested places, guarantees."),
               ("“O remédio baixou a febre em 80% dos adultos testados” pode; “funciona em crianças” não, se nenhuma criança foi testada.", "“The drug lowered fever in 80% of tested adults” can; “it works in children” cannot, if no child was tested.")],
              ("Um relatório de limites só afirma o que foi medido, diz onde o modelo erra mais e deixa claro o que ele não sabe.", "A limits report only claims what was measured, says where the model fails more and makes clear what it does not know.")),
    ], ("Meça o erro **por grupo**, inclusive o erro que machuca (falsos negativos). Acurácia geral igual pode esconder um grupo esquecido. Escreva os limites: só o que foi medido.",
        "Measure the error **per group**, including the error that hurts (false negatives). Equal overall accuracy can hide a neglected group. Write the limits: only what was measured.")),
]

DESAFIO = licao(("O alerta da Ponta da Barra", "The Ponta da Barra alert"), 9, [
    ideia(("Duas perguntas, dois números", "Two questions, two numbers"), [
        ("A associação da Ponta da Barra mandou duas perguntas. Por que o alerta tocou na amostra 212? E por que, em outras semanas, as ostras estavam ruins e o modelo ficou quieto?",
         "The Ponta da Barra association sent two questions. Why did the alert go off for sample 212? And why, in other weeks, were the oysters bad while the model stayed quiet?"),
        ("Quero as duas respostas com números: as contribuições do alerta e a taxa de contaminadas perdidas em cada comunidade, no teste.",
         "I want both answers with numbers: the alert's contributions and the rate of missed contaminated samples in each community, on the test set.")], quem="tavares"),
], [
    codigo(("O modelo é uma regressão logística com os atributos padronizados. Calcule a contribuição de cada atributo para o alerta da amostra 212 e ache o motivo principal.",
            "The model is a logistic regression on standardised features. Compute each feature's contribution to the alert for sample 212 and find the main reason."),
           DADOS + '''
escala, logistica = modelo[0], modelo[1]
alerta = x.loc[[212]]  # a amostra que disparou o alerta na Ponta da Barra || the sample that raised the alert at Ponta da Barra
print("«probabilidade de contaminação|contamination probability»:", modelo.predict_proba(alerta)[0, 1].round(2))

z = escala.transform(alerta)[0]
contribuicao = logistica.coef_[0] * ___
for nome, c in zip(x.columns, contribuicao):
    print(f"{nome:11s} {c:+.2f}")
motivo = x.columns[contribuicao.___()]
print("«motivo principal|main reason»:", motivo)
plotar(list(x.columns), contribuicao, tipo="barras", nome="«contribuição|contribution»")''',
           DADOS + '''
escala, logistica = modelo[0], modelo[1]
alerta = x.loc[[212]]  # a amostra que disparou o alerta na Ponta da Barra || the sample that raised the alert at Ponta da Barra
print("«probabilidade de contaminação|contamination probability»:", modelo.predict_proba(alerta)[0, 1].round(2))

z = escala.transform(alerta)[0]
contribuicao = logistica.coef_[0] * z
for nome, c in zip(x.columns, contribuicao):
    print(f"{nome:11s} {c:+.2f}")
motivo = x.columns[contribuicao.argmax()]
print("«motivo principal|main reason»:", motivo)
plotar(list(x.columns), contribuicao, tipo="barras", nome="«contribuição|contribution»")''',
           [('_perto(contribuicao[1], 2.21, 0.03)', "A contribuição é o coeficiente vezes o valor **padronizado** da amostra: `logistica.coef_[0] * z`.", "The contribution is the coefficient times the sample's **standardised** value: `logistic.coef_[0] * z`."),
            ('motivo == "chuva"', "O motivo principal é o atributo com a **maior** contribuição: `contribuicao.argmax()`.", "The main reason is the feature with the **largest** contribution: `contribution.argmax()`."),
            ('_perto(contribuicao[0], -0.84, 0.03)', "Não mude o modelo nem os dados.", "Do not change the model or the data."),
            ('len(_camadas) == 1', "Deixe as barras de contribuição na prancha.", "Keep the contribution bars on the board.")],
           [("O coeficiente multiplica o valor cru ou o valor depois do `StandardScaler`?", "Does the coefficient multiply the raw value or the value after `StandardScaler`?"),
            ("`z` já é a amostra padronizada. Para achar a posição do maior número de um array: `.argmax()`.", "`z` is already the standardised sample. To find the position of an array's largest number: `.argmax()`."),
            ("Para o menor (o que mais empurrou contra), seria `contribuicao.argmin()`.", "For the smallest (what pushed hardest against), it would be `contribution.argmin()`.")],
           ("Chuva +2.21, coliformes -0.84, salinidade -0.45. O alerta veio da chuva forte, **apesar** de o sensor da Ponta ler poucos coliformes. Guarde esse detalhe do sensor.",
            "Rain +2.21, coliforms -0.84, salinity -0.45. The alert came from heavy rain, **despite** the Ponta sensor reading few coliforms. Keep that sensor detail in mind."),
           pacotes=["sklearn"], pecas=["z", "alerta", "argmax", "argmin"],
           painel={"eixos": {"x": P("atributo", "feature"), "y": P("contribuição", "contribution")}}),
    codigo(("Agora a segunda pergunta: no teste, compare a taxa de erro geral e a taxa de contaminadas perdidas de cada comunidade.",
            "Now the second question: on the test set, compare the overall error rate and the rate of missed contaminated samples in each community."),
           DADOS + '''
resultados = pd.DataFrame({"comunidade": g_teste.values, "real": y_teste.values, "previsto": modelo.predict(x_teste)})
resultados["errou"] = resultados["real"] != resultados["previsto"]
taxa_erro = resultados.groupby("comunidade")["errou"].mean()

contaminadas = resultados[___]
taxa_perdidas = contaminadas.groupby("comunidade")["errou"].mean()
print("«erro geral|overall error»:", taxa_erro.round(3).to_dict())
print("«contaminadas perdidas|missed contaminated»:", taxa_perdidas.round(3).to_dict())
plotar(list(taxa_erro.index), taxa_erro.values, tipo="barras", tinta="cinza", nome="«erro geral|overall error»")
plotar(list(taxa_perdidas.index), taxa_perdidas.values, tipo="barras", tinta="vermelho", nome="«perdidas|missed»")''',
           DADOS + '''
resultados = pd.DataFrame({"comunidade": g_teste.values, "real": y_teste.values, "previsto": modelo.predict(x_teste)})
resultados["errou"] = resultados["real"] != resultados["previsto"]
taxa_erro = resultados.groupby("comunidade")["errou"].mean()

contaminadas = resultados[resultados["real"] == 1]
taxa_perdidas = contaminadas.groupby("comunidade")["errou"].mean()
print("«erro geral|overall error»:", taxa_erro.round(3).to_dict())
print("«contaminadas perdidas|missed contaminated»:", taxa_perdidas.round(3).to_dict())
plotar(list(taxa_erro.index), taxa_erro.values, tipo="barras", tinta="cinza", nome="«erro geral|overall error»")
plotar(list(taxa_perdidas.index), taxa_perdidas.values, tipo="barras", tinta="vermelho", nome="«perdidas|missed»")''',
           [('len(contaminadas) == 51', "Filtre só as amostras contaminadas de verdade: `resultados[\"real\"] == 1`.", "Keep only the truly contaminated samples: `results[\"real\"] == 1`."),
            ('_perto(taxa_perdidas["Ponta da Barra"], 0.4375) and _perto(taxa_perdidas["Vila do Rio"], 0.0571, 0.02)', "As taxas de perdidas deveriam dar 0.438 na Ponta e 0.057 na Vila.", "The miss rates should come out 0.438 at Ponta and 0.057 at Vila."),
            ('len(_camadas) == 2', "Deixe as duas camadas de barras na prancha.", "Keep both bar layers on the board.")],
           [("Quais amostras podem ser “deixadas passar”?", "Which samples can be “missed”?"),
            ("Só as que estavam contaminadas: o filtro é uma condição sobre a coluna `real`.", "Only the ones that were contaminated: the filter is a condition on the `real` column."),
            ("Na lição, o filtro foi `resultados[resultados[\"real\"] == 1]`.", "In the lesson, the filter was `results[results[\"real\"] == 1]`.")],
           ("Erro geral parecido (0.175 na Ponta, 0.138 na Vila), mas a Ponta perde 44% das contaminadas e a Vila, 6%. O sensor da Ponta fica longe da saída do esgoto e lê menos coliformes: o modelo aprendeu com a Vila e fica cego lá.",
            "Similar overall error (0.175 at Ponta, 0.138 at Vila), but Ponta misses 44% of contaminated samples and Vila 6%. Ponta's sensor sits far from the sewage outlet and reads fewer coliforms: the model learned from Vila and is blind there."),
           pacotes=["sklearn"], pecas=['resultados["real"] == 1', 'resultados["previsto"] == 1', 'resultados["errou"]'],
           painel={"eixos": {"x": P("comunidade", "community"), "y": P("taxa", "rate")}}),
    escolha(("O que a estação deve responder à associação da Ponta da Barra?", "What should the station reply to the Ponta da Barra association?"), [
        op("O alerta veio da chuva; e o silêncio na Ponta não é confiável: perde 44% das contaminadas", "The alert came from rain; silence at Ponta is unreliable: it misses 44%", "Responde às duas perguntas com números e diz o limite que importa para quem come a ostra.", "It answers both questions with numbers and states the limit that matters to whoever eats the oyster.", True),
        op("O modelo é justo, porque a taxa de erro geral das duas comunidades é parecida no teste", "The model is fair, because both communities have a similar overall error rate on the test", "Erro geral parecido escondia 44% contra 6% de contaminadas perdidas.", "Similar overall error was hiding 44% versus 6% of missed contaminated samples."),
        op("Basta tirar a coluna comunidade do modelo para que ele passe a tratar todos da mesma forma", "Just drop the community column from the model so it starts treating everyone the same", "O modelo nem usa essa coluna. O problema vem do sensor que lê menos coliformes na Ponta.", "The model does not even use that column. The problem comes from the sensor reading fewer coliforms at Ponta."),
        op("A chuva causa a contaminação, então a Ponta deve suspender a coleta sempre que chover", "Rain causes contamination, so Ponta should stop harvesting whenever it rains", "O modelo mostra associação, não causa, e a resposta ignora o problema do silêncio.", "The model shows association, not cause, and the reply ignores the silence problem.")],
        [("Foram duas perguntas. A resposta cobre as duas?", "There were two questions. Does the reply cover both?"),
         ("Bom relatório: explicação do alerta, erro por grupo que importa, e o limite dito com clareza.", "A good report: the alert explanation, the per-group error that matters, and the limit stated clearly."),
         ("Um detector de fumaça que falha mais num andar do prédio precisa de aviso nesse andar, não de uma média do prédio.", "A smoke detector that fails more on one floor needs a warning on that floor, not a building average.")],
        ("Explicar é dizer o que pesou; checar equidade é medir o erro que machuca em cada grupo; e o limite vai escrito, com número.", "Explaining is saying what weighed; checking fairness is measuring the harmful error in each group; and the limit is written down, with a number.")),
], ("Cada alerta sai com as contribuições que mais pesaram. O relatório traz o erro por grupo, inclusive os falsos negativos, e os limites ditos com clareza.", "Every alert ships with the contributions that weighed most. The report shows error per group, false negatives included, and states the limits clearly."))
DESAFIO["entrega"] = P("Cada alerta agora sai com os três atributos que mais pesaram, e o relatório mostra as contaminadas perdidas por comunidade. A Ponta da Barra vai ganhar sensores novos, perto da saída do esgoto.",
                       "Every alert now ships with the three features that weighed most, and the report shows missed contaminated samples per community. Ponta da Barra is getting new sensors, close to the sewage outlet.")
