"""Mundo 14 · Imbalance: classes raras, limiar de decisão, custos e class_weight, decididos na validação."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"vibracao": "vibration", "corrente": "current", "falha": "failure", "desgaste": "wear", "comum": "plain", "pesado": "weighted",
           "prev": "pred", "custo": "cost", "custos": "costs", "limiares": "thresholds", "x_resto": "X_rest", "y_resto": "y_rest",
           "precisao": "precision", "previsto": "predicted"})

MUNDO = {"numero": "14", "nome": "Imbalance", "lugar": "m14", "ato": 3,
         "titulo": P("Raro, mas caro", "Rare, but costly"),
         "abertura": P("As falhas raras são justamente as que importam. Aqui você decide onde cortar, olhando quanto custa cada tipo de erro.", "Rare failures are exactly the ones that matter. Here you decide where to cut, looking at what each kind of error costs."),
         "competencia": P("Tratar classes raras com limiar, custos e class_weight, decididos na validação", "Handle rare classes with thresholds, costs and class_weight, decided on validation")}

LICOES = [
    licao(("O limiar não é sagrado", "The threshold is not sacred"), 4, [
        ideia(("A bomba que avisa tarde", "The pump that warns too late"), [
            ("O modelo das bombas d'água da estação dá uma **probabilidade** de falha para cada leitura. O `predict` corta em 0,5: acima disso, alarme.",
             "The model for the station's water pumps gives a **probability** of failure for each reading. `predict` cuts at 0.5: above that, alarm."),
            ("Só que a bomba queimou duas vezes este mês, e as duas leituras estavam em 0,4. O modelo desconfiou, mas o corte não deixou alarmar!",
             "But the pump burnt out twice this month, and both readings were at 0.4. The model was suspicious, but the cut-off did not let it alarm!")], quem="nina"),
        ideia(("Mover o limiar", "Moving the threshold"), [
            ("O 0,5 é só um padrão. **Baixar o limiar** gera mais alarmes: o recall sobe e a precisão costuma cair. **Subir** faz o contrário.",
             "0.5 is just a default. **Lowering the threshold** makes more alarms: recall goes up and precision usually drops. **Raising** it does the opposite."),
            ("O limiar é uma decisão, não um parâmetro do modelo. Decida com os dados de **validação**, nunca com o teste.",
             "The threshold is a decision, not a model parameter. Decide it with the **validation** data, never with the test set.")],
            termo=(("Limiar de decisão", "Decision threshold"), ("A probabilidade a partir da qual o modelo diz “positivo”. Em inglês, threshold.", "The probability from which the model says “positive”."))),
    ], [
        banca(("O Dr. Tavares quer achar **pelo menos 4 das 5 falhas** destas 20 leituras de validação. Escolha o limiar e veja o que acontece com a precisão.", "Dr. Tavares wants to catch **at least 4 of the 5 failures** in these 20 validation readings. Choose the threshold and see what happens to precision."),
              {"tipo": "limiar", "itens": [[0.91, 1], [0.72, 1], [0.58, 1], [0.41, 1], [0.18, 1], [0.66, 0], [0.47, 0], [0.38, 0], [0.33, 0], [0.29, 0], [0.24, 0], [0.21, 0], [0.16, 0], [0.13, 0], [0.11, 0], [0.08, 0], [0.07, 0], [0.04, 0], [0.03, 0], [0.02, 0]],
               "inicial": 0.5, "passo": 0.05, "rotulos": {"pos": P("falha", "failure"), "neg": P("normal", "normal")}, "meta": {"recall_min": 0.8}},
              [("Com 0,5, quantas falhas ficam abaixo do corte?", "At 0.5, how many failures sit below the cut-off?"), ("Para pegar a falha de 0,41, o limiar precisa ficar em 0,40 ou menos.", "To catch the 0.41 failure, the threshold has to be 0.40 or lower."), ("Num detector de fumaça, baixar a sensibilidade mínima faz ele apitar com menos fumaça: pega mais incêndios e mais torradas.", "In a smoke detector, lowering the trigger level makes it beep with less smoke: it catches more fires and more toast.")],
              ("Em 0,40 o recall chega a 0,8 (4 de 5) e a precisão fica em 0,67: dois alarmes falsos. Descer mais pega a última falha, mas os alarmes falsos sobem rápido.", "At 0.40 recall reaches 0.8 (4 of 5) and precision is 0.67: two false alarms. Going lower catches the last failure, but false alarms climb fast."),
              previsao=(("Para achar mais falhas, o limiar deve…", "To catch more failures, the threshold should…"), [("subir acima de 0,5", "go above 0.5"), ("descer abaixo de 0,5", "go below 0.5"), ("ficar em 0,5 e o modelo ser retreinado", "stay at 0.5 and the model be retrained")], 1,
                        ("Limiar mais baixo: mais leituras passam a ser alarme, inclusive as falhas com probabilidade média.", "A lower threshold: more readings become alarms, including failures with a middling probability."))),
        escolha(("O limiar desce de 0,5 para 0,2. O que acontece, em geral?", "The threshold drops from 0.5 to 0.2. What generally happens?"), [
            op("Mais alarmes: o recall sobe ou fica igual, e a precisão tende a cair", "More alarms: recall rises or stays the same, and precision tends to fall", "Isso. Mais leituras viram alarme: entram falhas reais e também alarmes falsos.", "Yes. More readings become alarms: real failures get in, and so do false alarms.", True),
            op("O modelo é retreinado com o novo corte e passa a errar menos nas duas classes", "The model is retrained with the new cut-off and starts making fewer errors in both classes", "Nada é retreinado. O limiar só muda como as mesmas probabilidades viram decisões.", "Nothing is retrained. The threshold only changes how the same probabilities become decisions."),
            op("A acurácia sobe, porque o modelo passa a acertar muito mais as falhas raras", "Accuracy goes up, because the model now gets many more of the rare failures right", "Com classe rara, os alarmes falsos novos costumam superar as falhas novas: a acurácia tende a cair.", "With a rare class, the new false alarms usually outnumber the new failures: accuracy tends to drop."),
            op("O AUC sobe, porque mais casos positivos passam a ser encontrados pelo modelo", "AUC goes up, because the model now finds more of the positive cases", "O AUC não depende do limiar. Ele olha a ordem das probabilidades, que não mudou.", "AUC does not depend on the threshold. It looks at the order of the probabilities, which did not change.")],
            [("As probabilidades mudaram, ou só o corte?", "Did the probabilities change, or only the cut-off?"), ("Corte mais baixo = mais positivos previstos = mais VP e mais FP.", "Lower cut-off = more predicted positives = more TP and more FP."), ("Uma peneira de furo maior deixa passar mais areia e mais pedrinhas também.", "A sieve with bigger holes lets through more sand and more pebbles too.")],
            ("Mover o limiar troca precisão por recall. O modelo e o AUC continuam os mesmos.", "Moving the threshold trades precision for recall. The model and the AUC stay the same.")),
        numero(("Em 1000 leituras com 10 falhas, um limiar pega 8 falhas e dispara **40 alarmes** no total. Qual é a **precisão**, em %?", "In 1000 readings with 10 failures, a threshold catches 8 failures and fires **40 alarms** in total. What is the **precision**, in %?"), 20,
               [("Dos 40 alarmes, quantos eram falhas de verdade?", "Of the 40 alarms, how many were real failures?"), ("Precisão = VP / alarmes = VP / (VP + FP).", "Precision = TP / alarms = TP / (TP + FP)."), ("Se 3 de 12 alarmes são reais, a precisão é 3 / 12 = 25%.", "If 3 of 12 alarms are real, precision is 3 / 12 = 25%.")],
               ("8 / 40 = 20%. O recall é ótimo (80%), mas 4 de cada 5 alarmes são falsos. Se vale a pena, depende do custo de cada erro.", "8 / 40 = 20%. Recall is great (80%), but 4 in 5 alarms are false. Whether that is worth it depends on the cost of each error."), tol=0.5, unidade=("%", "%"),
               erros=[(80, "Esse é o recall: 8 das 10 falhas. A precisão divide pelos alarmes.", "That is recall: 8 of the 10 failures. Precision divides by the alarms."), (0.2, "Certo como fração. Escreva em porcentagem: 20.", "Right as a fraction. Write it as a percentage: 20."), (4, "Essa é a fração de leituras com alarme. A precisão olha só dentro dos alarmes.", "That is the share of readings with an alarm. Precision only looks inside the alarms.")]),
    ], ("O **limiar** transforma probabilidade em decisão. Mais baixo: mais recall, menos precisão. Escolha na **validação**.", "The **threshold** turns probability into a decision. Lower: more recall, less precision. Choose it on **validation**.")),

    licao(("Quanto custa cada erro", "What each error costs"), 5, [
        ideia(("A matriz de custos", "The cost matrix"), [
            ("Perder uma falha (falso negativo) é uma bomba queimada e a estação sem água. Um alarme falso (falso positivo) é um técnico que desce à casa de máquinas à toa. Não custam o mesmo.",
             "Missing a failure (false negative) means a burnt pump and the station without water. A false alarm (false positive) means a technician walking down to the engine room for nothing. They do not cost the same."),
            ("Custo total = FN × custo de perder + FP × custo do alarme. Calcule para cada limiar na validação e fique com o **menor custo**.",
             "Total cost = FN × cost of a miss + FP × cost of an alarm. Compute it for each threshold on validation and keep the **lowest cost**.")], quem="tavares",
            tabela={"colunas": ["", P("alarmou", "alarmed"), P("não alarmou", "did not alarm")],
                    "linhas": [[P("falhou", "failed"), P("custo 0 (salvou a bomba)", "cost 0 (pump saved)"), P("custo 10 (bomba queimada)", "cost 10 (burnt pump)")], [P("não falhou", "did not fail"), P("custo 1 (visita à toa)", "cost 1 (wasted visit)"), P("custo 0", "cost 0")]],
                    "legenda": P("Custos inventados, em unidades de “visita do técnico”", "Made-up costs, in units of “technician visit”")},
            termo=(("Matriz de custos", "Cost matrix"), ("Quanto custa cada caixa da matriz de confusão. Ela decide o limiar, não a acurácia.", "What each box of the confusion matrix costs. It decides the threshold, not accuracy."))),
        ideia(("Pesos, reamostragem e o que não se mexe", "Weights, resampling and what you leave alone"), [
            ("Outra saída é mexer no treino: `class_weight=\"balanced\"` faz cada erro na classe rara pesar mais, e reamostrar (copiar falhas ou descartar normais) faz algo parecido.",
             "Another way out is to change training: `class_weight=\"balanced\"` makes each error on the rare class weigh more, and resampling (copying failures or dropping normal readings) does something similar."),
            ("Mas só no **treino**. Validação e teste ficam como o mundo real, com as falhas raras. Senão, precisão e custo medidos viram ficção.",
             "But only on **training**. Validation and test stay like the real world, with failures rare. Otherwise, the measured precision and cost become fiction.")]),
    ], [
        banca(("Agora com custos: perder uma falha custa **10**, um alarme falso custa **1**. Ache um limiar com custo total de **no máximo 15** nestas 24 leituras de validação.", "Now with costs: missing a failure costs **10**, a false alarm costs **1**. Find a threshold with a total cost of **at most 15** on these 24 validation readings."),
              {"tipo": "limiar", "itens": [[0.88, 1], [0.69, 1], [0.52, 1], [0.36, 1], [0.27, 1], [0.12, 1], [0.81, 0], [0.61, 0], [0.48, 0], [0.44, 0], [0.39, 0], [0.33, 0], [0.31, 0], [0.26, 0], [0.22, 0], [0.19, 0], [0.17, 0], [0.14, 0], [0.09, 0], [0.07, 0], [0.06, 0], [0.04, 0], [0.03, 0], [0.02, 0]],
               "inicial": 0.5, "passo": 0.05, "rotulos": {"pos": P("falha", "failure"), "neg": P("normal", "normal")}, "meta": {"custo": {"fn": 10, "fp": 1}, "custo_max": 15}},
              [("Em 0,5, quantas falhas ficam de fora, e quanto isso custa?", "At 0.5, how many failures are left out, and how much does that cost?"), ("Cada falha perdida vale 10 alarmes falsos. Desça enquanto o custo cair.", "Each missed failure is worth 10 false alarms. Go down while the cost keeps falling."), ("Se perder custa 5 e alarmar custa 1, trocar 1 falha perdida por 4 alarmes falsos ainda economiza 1.", "If a miss costs 5 and an alarm costs 1, trading 1 missed failure for 4 false alarms still saves 1.")],
              ("Em 0,5 o custo é 32 (3 falhas perdidas e 2 alarmes falsos). Em 0,10 cai para 12: todas as falhas achadas, com 12 alarmes falsos. Quando perder custa 10 vezes mais, o limiar certo fica bem abaixo de 0,5.", "At 0.5 the cost is 32 (3 missed failures and 2 false alarms). At 0.10 it drops to 12: every failure found, with 12 false alarms. When a miss costs 10 times more, the right threshold sits well below 0.5."),
              previsao=(("Com perder custando 10 vezes mais que alarmar, o melhor limiar fica…", "With a miss costing 10 times more than an alarm, the best threshold sits…"), [("bem acima de 0,5", "well above 0.5"), ("perto de 0,5", "close to 0.5"), ("bem abaixo de 0,5", "well below 0.5")], 2,
                        ("Se o falso negativo é caro, vale aceitar muitos alarmes falsos para não perder falhas.", "If false negatives are expensive, it is worth accepting many false alarms so as not to miss failures."))),
        numero(("Perder uma falha custa 50 e um alarme falso custa 2. O limiar A perde 3 falhas e dá 10 alarmes falsos (custo 170). O limiar B perde 1 falha e dá **40 alarmes falsos**. Qual é o custo de B?", "A missed failure costs 50 and a false alarm costs 2. Threshold A misses 3 failures and gives 10 false alarms (cost 170). Threshold B misses 1 failure and gives **40 false alarms**. What is B's cost?"), 130,
               [("Quanto custam a falha perdida e os alarmes de B, separadamente?", "How much do B's missed failure and alarms cost, separately?"), ("Custo = FN × 50 + FP × 2.", "Cost = FN × 50 + FP × 2."), ("Com 2 falhas perdidas e 15 alarmes falsos: 2 × 50 + 15 × 2 = 130.", "With 2 missed failures and 15 false alarms: 2 × 50 + 15 × 2 = 130.")],
               ("1 × 50 + 40 × 2 = 130, menos que os 170 de A. Quatro vezes mais alarmes, e mesmo assim B sai mais barato.", "1 × 50 + 40 × 2 = 130, less than A's 170. Four times as many alarms, and B still comes out cheaper."), tol=0,
               erros=[(90, "Você contou cada alarme falso como 1. Ele custa 2.", "You counted each false alarm as 1. It costs 2."), (170, "Esse é o custo de A. Faça a conta para B.", "That is A's cost. Do the calculation for B."), (80, "Faltou somar a falha perdida, que custa 50.", "You left out the missed failure, which costs 50.")]),
        escolha(("A Nina quer **balancear o conjunto de teste**, copiando as falhas até ficarem metade das linhas, “para a avaliação ser justa”. O que responder?", "Nina wants to **balance the test set**, copying failures until they make up half the rows, “so the evaluation is fair”. What do you answer?"), [
            op("Não: o teste deve ter a raridade real, senão precisão e custo saem irreais", "No: the test set must keep the real rarity, or precision and cost come out unreal", "Isso. Com metade de falhas, cada alarme parece muito mais certeiro do que vai ser na casa de máquinas.", "Yes. With half failures, each alarm looks much more accurate than it will be in the engine room.", True),
            op("Pode, porque com as classes do mesmo tamanho a acurácia volta a ser uma métrica confiável", "Fine, because with equal-sized classes accuracy becomes a reliable metric again", "A acurácia ficaria confiável para um mundo que não existe. Nas bombas, falha continua rara.", "Accuracy would be reliable for a world that does not exist. At the pumps, failure is still rare."),
            op("Pode, desde que ela faça o mesmo na validação, para limiar e teste ficarem coerentes entre si", "Fine, as long as she does the same on validation, so threshold and test stay consistent", "Aí o limiar seria escolhido num mundo falso também. Reamostrar só vale no treino.", "Then the threshold would be chosen in a fake world too. Resampling only belongs in training."),
            op("Pode, mas só copiando falhas; descartar leituras normais é que estragaria a avaliação", "Fine, but only by copying failures; dropping normal readings is what would spoil the evaluation", "Copiar ou descartar, os dois mudam a proporção. O problema é mexer no teste.", "Copying or dropping, both change the proportion. The problem is touching the test set at all.")],
            [("Na casa de máquinas, quantas leituras são falha?", "In the engine room, how many readings are failures?"), ("Validação e teste imitam o uso real. Reamostragem e pesos ficam no treino.", "Validation and test mimic real use. Resampling and weights stay in training."), ("Testar um alarme de incêndio só em dias de incêndio faz qualquer alarme parecer preciso.", "Testing a fire alarm only on days with a fire makes any alarm look precise.")],
            ("Pesos e reamostragem mudam o treino. Validação e teste guardam a proporção real.", "Weights and resampling change training. Validation and test keep the real proportion.")),
    ], ("Custo total = **FN × custo de perder + FP × custo do alarme**. O menor custo na validação escolhe o limiar. Reamostrar, só no treino.", "Total cost = **FN × cost of a miss + FP × cost of an alarm**. The lowest cost on validation picks the threshold. Resample on training only.")),

    licao(("Pesos e limiares em Python", "Weights and thresholds in Python"), 6, [
        ideia(("class_weight", "class_weight"), [
            ("`LogisticRegression(class_weight=\"balanced\")` pesa cada exemplo pelo inverso da frequência da sua classe. Com 7% de falhas, cada falha pesa mais de 10 vezes uma leitura normal.",
             "`LogisticRegression(class_weight=\"balanced\")` weights each example by the inverse of its class frequency. With 7% failures, each failure weighs more than 10 times a normal reading."),
            ("Árvores e florestas também aceitam `class_weight`.", "Trees and forests accept `class_weight` too.")],
            trecho=P('modelo = LogisticRegression(class_weight="balanced", max_iter=1000)\nmodelo.fit(x_treino, y_treino)', 'model = LogisticRegression(class_weight="balanced", max_iter=1000)\nmodel.fit(X_train, y_train)')),
        ideia(("Seu próprio limiar", "Your own threshold"), [
            ("`predict_proba(X)[:, 1]` dá a probabilidade da classe 1. Para decidir com outro limiar: `(proba >= limiar).astype(int)`.",
             "`predict_proba(X)[:, 1]` gives the probability of class 1. To decide with another threshold: `(proba >= threshold).astype(int)`."),
            ("Varra vários limiares na validação, calcule o custo de cada um e guarde o menor.", "Sweep several thresholds on validation, compute each one's cost and keep the lowest.")], quem="tavares",
            trecho=P('proba = modelo.predict_proba(x_val)[:, 1]\nprevisto = (proba >= 0.2).astype(int)', 'proba = model.predict_proba(X_val)[:, 1]\npredicted = (proba >= 0.2).astype(int)')),
    ], [
        codigo(("Compare na validação a regressão logística comum com a de `class_weight=\"balanced\"`. Complete o peso e o recall da versão pesada.", "Compare, on validation, plain logistic regression with the `class_weight=\"balanced\"` one. Fill in the weight and the recall of the weighted version."),
               '''import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score, precision_score

rng = np.random.default_rng(7)
# 500 leituras de bomba; falha = 1 em cerca de 7% || 500 pump readings; failure = 1 in about 7%
vibracao = rng.gamma(2, 1.0, 500)
temperatura = rng.normal(60, 6, 500)
desgaste = 1.2 * (vibracao - 2) + 0.2 * (temperatura - 60) + rng.normal(0, 1, 500)
falha = (desgaste > 3.0).astype(int)
X = np.column_stack([vibracao, temperatura])
x_treino, x_val, y_treino, y_val = train_test_split(X, falha, test_size=0.3, stratify=falha, random_state=0)

modelo_comum = LogisticRegression(max_iter=1000).fit(x_treino, y_treino)
modelo_pesado = LogisticRegression(class_weight=___, max_iter=1000).fit(x_treino, y_treino)
prev_comum = modelo_comum.predict(x_val)
prev_pesado = modelo_pesado.predict(x_val)

recall_comum = recall_score(y_val, prev_comum)
recall_pesado = ___(y_val, prev_pesado)
precisao_comum = precision_score(y_val, prev_comum)
precisao_pesado = precision_score(y_val, prev_pesado)
print("«comum|plain»: recall", round(recall_comum, 2), "| «precisão|precision»", round(precisao_comum, 2))
print("balanced: recall", round(recall_pesado, 2), "| «precisão|precision»", round(precisao_pesado, 2))

plotar(["recall «comum|plain»", "recall balanced", "«precisão comum|precision plain»", "«precisão|precision» balanced"], [recall_comum, recall_pesado, precisao_comum, precisao_pesado], tipo="barras", tinta="ambar")''',
               '''import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score, precision_score

rng = np.random.default_rng(7)
# 500 leituras de bomba; falha = 1 em cerca de 7% || 500 pump readings; failure = 1 in about 7%
vibracao = rng.gamma(2, 1.0, 500)
temperatura = rng.normal(60, 6, 500)
desgaste = 1.2 * (vibracao - 2) + 0.2 * (temperatura - 60) + rng.normal(0, 1, 500)
falha = (desgaste > 3.0).astype(int)
X = np.column_stack([vibracao, temperatura])
x_treino, x_val, y_treino, y_val = train_test_split(X, falha, test_size=0.3, stratify=falha, random_state=0)

modelo_comum = LogisticRegression(max_iter=1000).fit(x_treino, y_treino)
modelo_pesado = LogisticRegression(class_weight="balanced", max_iter=1000).fit(x_treino, y_treino)
prev_comum = modelo_comum.predict(x_val)
prev_pesado = modelo_pesado.predict(x_val)

recall_comum = recall_score(y_val, prev_comum)
recall_pesado = recall_score(y_val, prev_pesado)
precisao_comum = precision_score(y_val, prev_comum)
precisao_pesado = precision_score(y_val, prev_pesado)
print("«comum|plain»: recall", round(recall_comum, 2), "| «precisão|precision»", round(precisao_comum, 2))
print("balanced: recall", round(recall_pesado, 2), "| «precisão|precision»", round(precisao_pesado, 2))

plotar(["recall «comum|plain»", "recall balanced", "«precisão comum|precision plain»", "«precisão|precision» balanced"], [recall_comum, recall_pesado, precisao_comum, precisao_pesado], tipo="barras", tinta="ambar")''',
               [('modelo_pesado.class_weight == "balanced"', "Use `class_weight=\"balanced\"` no segundo modelo.", "Use `class_weight=\"balanced\"` in the second model."),
                ('_perto(recall_pesado, 1.0)', "O recall da versão pesada usa `recall_score(y_val, prev_pesado)`.", "The weighted version's recall uses `recall_score(y_val, pred_weighted)`."),
                ('_perto(precisao_pesado, 0.3226)', "Não mude a conta da precisão.", "Do not change the precision calculation."),
                ('len(_camadas) == 1', "Mantenha o `plotar` do fim.", "Keep the `plot` at the end.")],
               [("Qual valor de `class_weight` compensa a classe rara sozinho?", "Which `class_weight` value compensates for the rare class by itself?"), ("`class_weight=\"balanced\"`; o recall é `recall_score(real, previsto)`.", "`class_weight=\"balanced\"`; recall is `recall_score(actual, predicted)`."), ("Numa árvore: `DecisionTreeClassifier(class_weight=\"balanced\")`, e depois `recall_score(y_val, arvore.predict(x_val))`.", "For a tree: `DecisionTreeClassifier(class_weight=\"balanced\")`, then `recall_score(y_val, tree.predict(X_val))`.")],
               ("Comum: recall 0,70 e precisão 0,88. Pesada: recall 1,00 e precisão 0,32. O peso fez o modelo alarmar muito mais: achou todas as falhas e pagou com alarmes falsos.", "Plain: recall 0.70 and precision 0.88. Weighted: recall 1.00 and precision 0.32. The weight made the model alarm much more: it found every failure and paid with false alarms."),
               pacotes=["sklearn"], pecas=['"balanced"', "None", "recall_score", "precision_score"], painel={"eixos": {"x": P("métrica", "metric"), "y": P("valor na validação", "validation value")}}),
        codigo(("Estas são as 24 leituras de validação da bancada. Varra os limiares, calcule o custo (perder = 10, alarme falso = 1) e guarde o melhor.", "These are the bench's 24 validation readings. Sweep the thresholds, compute the cost (miss = 10, false alarm = 1) and keep the best one."),
               '''import numpy as np

# 1 = a bomba falhou de verdade || 1 = the pump really failed
falha = np.array([1, 1, 1, 1, 1, 1] + [0] * 18)
proba = np.array([.88, .69, .52, .36, .27, .12, .81, .61, .48, .44, .39, .33, .31, .26, .22, .19, .17, .14, .09, .07, .06, .04, .03, .02])
custo_fn, custo_fp = 10, 1

limiares = np.round(np.arange(0.05, 1.0, 0.05), 2)
custos = []
for limiar in limiares:
    previsto = (proba >= ___).astype(int)
    fn = int(((previsto == 0) & (falha == 1)).sum())
    fp = int(((previsto == 1) & (falha == 0)).sum())
    custos.append(___)

melhor_limiar = limiares[int(np.argmin(custos))]
print("«melhor limiar|best threshold»:", melhor_limiar, "| «custo|cost»:", min(custos), "| «custo em 0,5|cost at 0.5»:", custos[9])
plotar(limiares, custos, tipo="linha", tinta="vermelho", nome="«custo total|total cost»")''',
               '''import numpy as np

# 1 = a bomba falhou de verdade || 1 = the pump really failed
falha = np.array([1, 1, 1, 1, 1, 1] + [0] * 18)
proba = np.array([.88, .69, .52, .36, .27, .12, .81, .61, .48, .44, .39, .33, .31, .26, .22, .19, .17, .14, .09, .07, .06, .04, .03, .02])
custo_fn, custo_fp = 10, 1

limiares = np.round(np.arange(0.05, 1.0, 0.05), 2)
custos = []
for limiar in limiares:
    previsto = (proba >= limiar).astype(int)
    fn = int(((previsto == 0) & (falha == 1)).sum())
    fp = int(((previsto == 1) & (falha == 0)).sum())
    custos.append(fn * custo_fn + fp * custo_fp)

melhor_limiar = limiares[int(np.argmin(custos))]
print("«melhor limiar|best threshold»:", melhor_limiar, "| «custo|cost»:", min(custos), "| «custo em 0,5|cost at 0.5»:", custos[9])
plotar(limiares, custos, tipo="linha", tinta="vermelho", nome="«custo total|total cost»")''',
               [('len(custos) == 19', "Deve sair um custo para cada um dos 19 limiares.", "There should be one cost for each of the 19 thresholds."),
                ('custos[9] == 32', "Em 0.5 o custo deveria ser 32. Compare `proba` com o `limiar` da volta e use `fn * custo_fn + fp * custo_fp`.", "At 0.5 the cost should be 32. Compare `proba` with the loop's `threshold` and use `fn * cost_fn + fp * cost_fp`."),
                ('_perto(melhor_limiar, 0.1) and min(custos) == 12', "O melhor limiar deveria ser 0.1, com custo 12.", "The best threshold should be 0.1, with cost 12."),
                ('len(_camadas) == 1', "Mantenha o `plotar` do fim.", "Keep the `plot` at the end.")],
               [("Com que número cada probabilidade é comparada, em cada volta?", "What number is each probability compared with, on each loop?"), ("Previsto = `proba >= limiar`. Custo = falhas perdidas × 10 + alarmes falsos × 1.", "Predicted = `proba >= threshold`. Cost = missed failures × 10 + false alarms × 1."), ("Com custos 5 e 2: `custos.append(fn * 5 + fp * 2)`.", "With costs 5 and 2: `costs.append(fn * 5 + fp * 2)`.")],
               ("Limiar 0,10, custo 12, contra 32 em 0,5. A curva desce enquanto falhas perdidas viram alarmes falsos baratos, e sobe quando sobram só alarmes falsos.", "Threshold 0.10, cost 12, against 32 at 0.5. The curve falls while missed failures turn into cheap false alarms, and rises when only false alarms are left."),
               pacotes=["sklearn"], pecas=["limiar", "0.5", "fn * custo_fn + fp * custo_fp", "fn + fp"], painel={"eixos": {"x": P("limiar", "threshold"), "y": P("custo total", "total cost")}}),
        escolha(("Comum: recall 0,70, precisão 0,88. Com `class_weight=\"balanced\"`: recall 1,00, precisão 0,32. Qual é melhor?", "Plain: recall 0.70, precision 0.88. With `class_weight=\"balanced\"`: recall 1.00, precision 0.32. Which is better?"), [
            op("Depende do custo de cada erro: calcule o custo dos dois na validação", "It depends on each error's cost: compute both costs on validation", "Isso. Com perder muito caro, ganha o pesado; com alarme caro, o comum. Quem decide é o custo.", "Yes. With very costly misses, the weighted one wins; with costly alarms, the plain one. Cost decides.", True),
            op("O balanceado, porque recall 1,00 quer dizer que ele é perfeito e não erra nenhuma leitura", "The balanced one, because recall 1.00 means it is perfect and gets no reading wrong", "Recall 1 só diz que não perdeu falha. Com precisão 0,32, dois em cada três alarmes são falsos.", "Recall 1 only says it missed no failure. With precision 0.32, two in three alarms are false."),
            op("O comum, porque a precisão alta mostra que o modelo sem pesos aprendeu melhor os dados", "The plain one, because its high precision shows the unweighted model learned the data better", "Os dois aprenderam dos mesmos dados; o peso só mudou onde eles erram. Precisão alta não é “aprender melhor”.", "Both learned from the same data; the weight only changed where they err. High precision is not “learning better”."),
            op("Nenhum: o certo é escolher o modelo de maior acurácia e depois ajustar o limiar no teste", "Neither: the right move is to pick the most accurate model and then tune the threshold on the test set", "Acurácia esconde a classe rara, e o teste não serve para ajustar nada.", "Accuracy hides the rare class, and the test set is not for tuning anything.")],
            [("O que custa mais na estação: perder uma falha ou um alarme à toa?", "What costs more at the station: a missed failure or a wasted alarm?"), ("Precisão e recall trocam um pelo outro. O custo diz qual troca vale a pena.", "Precision and recall trade against each other. Cost says which trade is worth it."), ("Num exame de triagem barato, prefere-se recall alto: um falso positivo só pede um segundo exame.", "In a cheap screening test, high recall is preferred: a false positive only calls for a second test.")],
            ("`class_weight` e limiar movem o mesmo equilíbrio entre recall e precisão. O custo, medido na validação, decide.", "`class_weight` and the threshold move the same balance between recall and precision. Cost, measured on validation, decides.")),
    ], ("`class_weight=\"balanced\"` muda o treino; `(proba >= limiar)` muda a decisão. Os dois trocam precisão por recall, e o **custo na validação** escolhe.", "`class_weight=\"balanced\"` changes training; `(proba >= threshold)` changes the decision. Both trade precision for recall, and **cost on validation** chooses.")),
]

DESAFIO = licao(("Falhas raras na casa de máquinas", "Rare failures in the engine room"), 9, [
    ideia(("O pedido do Dr. Tavares", "Dr. Tavares's request"), [
        ("Temos 1200 leituras dos sensores das bombas: vibração, temperatura e corrente. Em cerca de 5% delas a bomba quebrou na semana seguinte. Dados inventados, mas a proporção é a de verdade.",
         "We have 1200 readings from the pump sensors: vibration, temperature and current. In about 5% of them, the pump broke down the following week. Made-up data, but the proportion is realistic."),
        ("Perder uma falha custa **20** visitas do técnico. Escolha o limiar na **validação**, pelo menor custo. O teste é usado **uma vez**, com o limiar já escolhido. E quero ouvir o seu raciocínio no fim.",
         "Missing a failure costs **20** technician visits. Choose the threshold on **validation**, by the lowest cost. The test set is used **once**, with the threshold already chosen. And I want to hear your reasoning at the end.")], quem="tavares"),
], [
    codigo(("Complete: as probabilidades da **validação** para escolher o limiar, e o limiar escolhido para decidir no teste.", "Fill in: the **validation** probabilities to choose the threshold, and the chosen threshold to decide on the test set."),
           '''import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score

rng = np.random.default_rng(20)
vibracao = rng.gamma(2, 1.0, 1200)
temperatura = rng.normal(60, 6, 1200)
corrente = rng.normal(10, 1.5, 1200)
desgaste = 1.1 * (vibracao - 2) + 0.15 * (temperatura - 60) + 0.5 * (corrente - 10) + rng.normal(0, 1, 1200)
falha = (desgaste > 3.4).astype(int)
X = np.column_stack([vibracao, temperatura, corrente])

# treino 60%, validação 20%, teste 20%, todos com a proporção real de falhas || train 60%, validation 20%, test 20%, all with the real share of failures
x_resto, x_teste, y_resto, y_teste = train_test_split(X, falha, test_size=0.2, stratify=falha, random_state=0)
x_treino, x_val, y_treino, y_val = train_test_split(x_resto, y_resto, test_size=0.25, stratify=y_resto, random_state=0)
modelo = LogisticRegression(max_iter=1000).fit(x_treino, y_treino)

def custo(y, previsto):
    fn = int(((previsto == 0) & (y == 1)).sum())
    fp = int(((previsto == 1) & (y == 0)).sum())
    return 20 * fn + 1 * fp

# 1) escolher o limiar na validação || 1) choose the threshold on validation
proba_val = modelo.predict_proba(___)[:, 1]
limiares = np.round(np.arange(0.05, 1.0, 0.05), 2)
custos = [custo(y_val, (proba_val >= t).astype(int)) for t in limiares]
melhor_limiar = limiares[int(np.argmin(custos))]
print("«limiar|threshold»:", melhor_limiar, "| «custo na validação|validation cost»:", min(custos), "| «com 0,5|at 0.5»:", custos[9])

# 2) o teste, uma vez, com o limiar escolhido || 2) the test set, once, with the chosen threshold
proba_teste = modelo.predict_proba(x_teste)[:, 1]
previsto_teste = (proba_teste >= ___).astype(int)
print("«teste|test»: recall", round(recall_score(y_teste, previsto_teste), 2), "| «custo|cost»:", custo(y_teste, previsto_teste), "| «alarmes|alarms»:", previsto_teste.sum())

plotar(limiares, custos, tipo="linha", tinta="vermelho", nome="«custo na validação|validation cost»")''',
           '''import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score

rng = np.random.default_rng(20)
vibracao = rng.gamma(2, 1.0, 1200)
temperatura = rng.normal(60, 6, 1200)
corrente = rng.normal(10, 1.5, 1200)
desgaste = 1.1 * (vibracao - 2) + 0.15 * (temperatura - 60) + 0.5 * (corrente - 10) + rng.normal(0, 1, 1200)
falha = (desgaste > 3.4).astype(int)
X = np.column_stack([vibracao, temperatura, corrente])

# treino 60%, validação 20%, teste 20%, todos com a proporção real de falhas || train 60%, validation 20%, test 20%, all with the real share of failures
x_resto, x_teste, y_resto, y_teste = train_test_split(X, falha, test_size=0.2, stratify=falha, random_state=0)
x_treino, x_val, y_treino, y_val = train_test_split(x_resto, y_resto, test_size=0.25, stratify=y_resto, random_state=0)
modelo = LogisticRegression(max_iter=1000).fit(x_treino, y_treino)

def custo(y, previsto):
    fn = int(((previsto == 0) & (y == 1)).sum())
    fp = int(((previsto == 1) & (y == 0)).sum())
    return 20 * fn + 1 * fp

# 1) escolher o limiar na validação || 1) choose the threshold on validation
proba_val = modelo.predict_proba(x_val)[:, 1]
limiares = np.round(np.arange(0.05, 1.0, 0.05), 2)
custos = [custo(y_val, (proba_val >= t).astype(int)) for t in limiares]
melhor_limiar = limiares[int(np.argmin(custos))]
print("«limiar|threshold»:", melhor_limiar, "| «custo na validação|validation cost»:", min(custos), "| «com 0,5|at 0.5»:", custos[9])

# 2) o teste, uma vez, com o limiar escolhido || 2) the test set, once, with the chosen threshold
proba_teste = modelo.predict_proba(x_teste)[:, 1]
previsto_teste = (proba_teste >= melhor_limiar).astype(int)
print("«teste|test»: recall", round(recall_score(y_teste, previsto_teste), 2), "| «custo|cost»:", custo(y_teste, previsto_teste), "| «alarmes|alarms»:", previsto_teste.sum())

plotar(limiares, custos, tipo="linha", tinta="vermelho", nome="«custo na validação|validation cost»")''',
           [('_perto(melhor_limiar, 0.1)', "O limiar sai das probabilidades da validação: `modelo.predict_proba(x_val)`.", "The threshold comes from the validation probabilities: `model.predict_proba(X_val)`."),
            ('_codigo.count("x_teste") == 2', "O teste aparece só no `train_test_split` e no `predict_proba` do passo 2.", "The test set appears only in `train_test_split` and in step 2's `predict_proba`."),
            ('_perto(recall_score(y_teste, previsto_teste), 1.0)', "No teste, decida com o limiar escolhido: `proba_teste >= melhor_limiar`.", "On the test set, decide with the chosen threshold: `proba_test >= best_threshold`."),
            ('custo(y_teste, previsto_teste) == 18', "O custo no teste deveria ser 18. Não mude a função de custo.", "The test cost should be 18. Do not change the cost function."),
            ('len(_camadas) == 1', "Mantenha o `plotar` do fim.", "Keep the `plot` at the end.")],
           [("Com quais dados se escolhe o limiar? E qual limiar vai para o teste?", "Which data do you choose the threshold with? And which threshold goes to the test set?"), ("Passo 1 usa `x_val`. Passo 2 usa `melhor_limiar`, nunca um número escolhido olhando o teste.", "Step 1 uses `X_val`. Step 2 uses `best_threshold`, never a number chosen by looking at the test set."), ("Num caso parecido: `p = m.predict_proba(x_val)[:, 1]` para escolher, e `(m.predict_proba(x_novo)[:, 1] >= escolhido)` para usar.", "In a similar case: `p = m.predict_proba(X_val)[:, 1]` to choose, and `(m.predict_proba(X_new)[:, 1] >= chosen)` to use.")],
           ("Na validação, o limiar 0,10 custou 30, contra 141 em 0,5. No teste, usado uma vez: as 13 falhas achadas e 18 alarmes falsos, custo 18. A curva mostra o custo explodindo à direita, onde as falhas passam despercebidas.", "On validation, the 0.10 threshold cost 30, against 141 at 0.5. On the test set, used once: all 13 failures found and 18 false alarms, cost 18. The curve shows the cost blowing up on the right, where failures slip through."),
           pacotes=["sklearn"], pecas=["x_val", "x_teste", "melhor_limiar", "0.5"], painel={"eixos": {"x": P("limiar", "threshold"), "y": P("custo na validação", "validation cost")}}),
    escolha(("Fechando o ato: qual explicação descreve melhor o **raciocínio** desta missão?", "Closing the act: which explanation best describes the **reasoning** in this mission?"), [
        op("Perder uma falha custa 20 alarmes; por isso escolhi na validação o limiar de menor custo e usei o teste uma vez, só para confirmar.", "A miss costs 20 alarms; so I picked the lowest-cost threshold on validation and used the test set once, just to confirm.", "Isso: o custo define a meta, a validação escolhe e o teste, intocado, mede. É o ato inteiro numa frase.", "Yes: cost sets the goal, validation chooses and the untouched test set measures. The whole act in one sentence.", True),
        op("Baixei o limiar até o teste mostrar recall 1,0, porque é no teste que aparece o desempenho real das bombas.", "I lowered the threshold until the test set showed recall 1.0, because the test set is where the pumps' real performance shows.", "Escolher olhando o teste o transforma em validação. O recall 1,0 viraria uma nota otimista.", "Choosing by looking at the test set turns it into validation. The 1.0 recall would become an optimistic score."),
        op("Balanceei validação e teste com cópias das falhas, para o limiar ser escolhido com as duas classes do mesmo tamanho.", "I balanced validation and test with copies of the failures, so the threshold is chosen with both classes the same size.", "Validação e teste precisam da raridade real. Com classes iguais, o custo medido não é o da casa de máquinas.", "Validation and test need the real rarity. With equal classes, the measured cost is not the engine room's."),
        op("Fiquei com o limiar de maior acurácia na validação, porque a acurácia resume os acertos de todas as 240 leituras.", "I kept the threshold with the highest validation accuracy, because accuracy sums up the hits over all 240 readings.", "Acurácia trata perder uma falha igual a um alarme falso. Aqui um custa 20 vezes o outro.", "Accuracy treats a missed failure the same as a false alarm. Here one costs 20 times the other.")],
        [("Quem definiu a meta, quem escolheu o limiar e quem mediu o resultado?", "Who set the goal, who chose the threshold and who measured the result?"), ("Custo decide a métrica; validação escolhe; teste, uma vez, confirma; validação e teste mantêm a proporção real.", "Cost decides the metric; validation chooses; the test set, once, confirms; validation and test keep the real proportion."), ("Na missão do mundo 12, os modelos foram comparados na validação cruzada e o teste ficou lacrado. Aqui é o mesmo raciocínio, aplicado ao limiar.", "In world 12's mission, models were compared with cross-validation and the test set stayed sealed. Here it is the same reasoning, applied to the threshold.")],
        ("Métrica pelo custo, escolha na validação, teste uma vez, proporção real preservada: é assim que se investiga sem se enganar.", "Metric by cost, choice on validation, test once, real proportion kept: that is how you investigate without fooling yourself.")),
], ("Classe rara: defina o **custo** de cada erro, escolha o **limiar** (ou o `class_weight`) na **validação** e use o **teste uma vez**. Validação e teste guardam a raridade real.", "Rare class: set the **cost** of each error, choose the **threshold** (or `class_weight`) on **validation** and use the **test set once**. Validation and test keep the real rarity."))
DESAFIO["entrega"] = P("As bombas da estação agora alarmam com limiar 0,10, escolhido pelo custo na validação. No teste, nenhuma falha passou. O Ato 3 está fechado: a estação mede, valida e decide sem se enganar.", "The station's pumps now alarm at a 0.10 threshold, chosen by cost on validation. On the test set, no failure slipped through. Act 3 is closed: the station measures, validates and decides without fooling itself.")
