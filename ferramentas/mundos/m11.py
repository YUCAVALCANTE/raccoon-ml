"""Mundo 11 · Metrics: escolher a métrica pelo custo do erro (MAE, RMSE, precisão, recall, F1, matriz de confusão, AUC)."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"mare": "tide", "previsto": "predicted", "precisao": "precision", "floracao": "bloom", "risco": "risk",
           "previsao_a": "prediction_a", "previsao_b": "prediction_b", "doente": "sick"})

MUNDO = {"numero": "11", "nome": "Metrics", "lugar": "m11", "ato": 3,
         "titulo": P("A régua certa", "The right ruler"),
         "abertura": P("Um número bonito pode esconder o erro que mais importa. Cada erro custa diferente, e a métrica precisa medir esse custo.", "A pretty number can hide the error that matters most. Each error costs something different, and the metric has to measure that cost."),
         "competencia": P("Escolher a métrica pelo custo do erro: MAE, RMSE, precisão, recall, F1, matriz de confusão e AUC", "Choose the metric by the cost of the error: MAE, RMSE, precision, recall, F1, confusion matrix and AUC")}

LICOES = [
    licao(("Quanto erra, em centímetros?", "How far off, in centimetres?"), 4, [
        ideia(("O erro médio absoluto", "The mean absolute error"), [
            ("A estação prevê a altura da maré todo dia. Para saber se a previsão presta, olho o **erro** de cada dia: real menos previsto. Uns são positivos, outros negativos.",
             "The station forecasts the tide height every day. To know if the forecast is any good, I look at each day's **error**: actual minus forecast. Some are positive, some negative."),
            ("O **MAE** tira o sinal (valor absoluto) e faz a média. Ele fica na mesma unidade do alvo: “erramos, em média, 3 cm”.",
             "**MAE** drops the sign (absolute value) and takes the mean. It stays in the target's unit: “on average, we are off by 3 cm”.")],
            termo=(("MAE (erro médio absoluto)", "MAE (mean absolute error)"), ("Média dos erros sem sinal. Em inglês, mean absolute error. Cada centímetro de erro pesa igual.", "The mean of the errors without their sign. Every centimetre of error weighs the same."))),
        ideia(("Quando o erro grande dói mais", "When a big error hurts more"), [
            ("O **RMSE** eleva cada erro ao quadrado, tira a média e depois a raiz. Um erro de 10 vira 100 antes da média: os erros grandes pesam muito mais.",
             "**RMSE** squares each error, takes the mean and then the square root. An error of 10 becomes 100 before the mean: big errors weigh much more."),
            ("Errar a maré por 30 cm num dia de ressaca alaga o depósito. Se um erro grande é muito pior que vários pequenos, o RMSE conta melhor essa história.",
             "Missing the tide by 30 cm on a storm-surge day floods the storeroom. If one big error is much worse than several small ones, RMSE tells that story better.")], quem="tavares",
            termo=(("RMSE (raiz do erro quadrático médio)", "RMSE (root mean squared error)"), ("Raiz da média dos erros ao quadrado. Em inglês, root mean squared error. Está na unidade do alvo e pune erros grandes.", "The square root of the mean squared error. It is in the target's unit and punishes big errors."))),
    ], [
        numero(("A previsão da maré errou por +2, −4, +1 e −3 cm em quatro dias. Qual é o **MAE**, em cm?", "The tide forecast was off by +2, −4, +1 and −3 cm over four days. What is the **MAE**, in cm?"), 2.5,
               [("O sinal importa para o MAE?", "Does the sign matter for MAE?"), ("Tire o sinal de cada erro, some e divida pelo número de dias.", "Drop the sign of each error, add them up and divide by the number of days."), ("Erros de +3 e −5 dão MAE (3 + 5) / 2 = 4.", "Errors of +3 and −5 give MAE (3 + 5) / 2 = 4.")],
               ("(2 + 4 + 1 + 3) / 4 = 2,5 cm. Sem o valor absoluto, os erros se cancelam e parece que a previsão é perfeita.", "(2 + 4 + 1 + 3) / 4 = 2.5 cm. Without the absolute value, the errors cancel out and the forecast looks perfect."), tol=0.01, unidade=("cm", "cm"),
               erros=[(-1, "Você somou com sinal: os erros se cancelaram. O MAE usa o valor absoluto.", "You added with signs: the errors cancelled out. MAE uses the absolute value."), (10, "Essa é a soma dos erros. Falta dividir pelos 4 dias.", "That is the sum of the errors. Divide by the 4 days."), (4, "Esse é o maior erro, não a média.", "That is the largest error, not the mean.")]),
        numero(("Outra previsão errou por 1, 1, 1, 1 e 4 cm. O MAE dá 1,6 cm. Qual é o **RMSE**, em cm?", "Another forecast was off by 1, 1, 1, 1 and 4 cm. Its MAE is 1.6 cm. What is the **RMSE**, in cm?"), 2,
               [("Eleve cada erro ao quadrado antes da média.", "Square each error before taking the mean."), ("RMSE = raiz((1 + 1 + 1 + 1 + 16) / 5).", "RMSE = root((1 + 1 + 1 + 1 + 16) / 5)."), ("Para erros 3 e 3, os quadrados dão 9 e 9, a média é 9 e a raiz é 3.", "For errors 3 and 3, the squares are 9 and 9, the mean is 9 and the root is 3.")],
               ("A média dos quadrados é 20 / 5 = 4, e a raiz é 2 cm. O único erro de 4 cm puxou o RMSE para longe do MAE.", "The mean of the squares is 20 / 5 = 4, and the root is 2 cm. The single 4 cm error pulled RMSE away from MAE."), tol=0.01, unidade=("cm", "cm"),
               erros=[(4, "Essa é a média dos quadrados. Falta tirar a raiz.", "That is the mean of the squares. Take the square root."), (1.6, "Esse é o MAE. O RMSE eleva os erros ao quadrado.", "That is the MAE. RMSE squares the errors first."), (20, "Essa é a soma dos quadrados. Divida por 5 e tire a raiz.", "That is the sum of the squares. Divide by 5 and take the root.")]),
        escolha(("Dois modelos de maré têm o mesmo MAE de 2 cm. O A erra 2 cm todo dia. O B acerta quase sempre, mas uma vez errou por 10 cm. A estação teme alagamentos. Qual métrica decide, e quem ganha?", "Two tide models have the same MAE of 2 cm. A is off by 2 cm every day. B is almost always right, but once missed by 10 cm. The station fears flooding. Which metric decides, and who wins?"), [
            op("O RMSE, e o A ganha: nunca dá um erro grande", "RMSE, and A wins: it never makes a big error", "Isso. O RMSE de B fica perto de 4,5 cm, o de A fica em 2 cm. Se o erro grande alaga, ele pesa mais.", "Yes. B's RMSE is close to 4.5 cm, A's stays at 2 cm. If the big error floods, it weighs more.", True),
            op("O MAE mesmo, e dá empate: os dois modelos são igualmente úteis aqui", "MAE itself, and it is a tie: both models are equally useful here", "O MAE empata justamente porque trata o erro de 10 cm como cinco erros de 2 cm. Para alagamento, não são iguais.", "MAE ties precisely because it treats one 10 cm error like five 2 cm errors. For flooding, they are not the same."),
            op("O RMSE, e o B ganha, porque acerta quase todos os dias", "RMSE, and B wins, because it is right almost every day", "O RMSE faz o contrário: o erro de 10 cm vira 100 no quadrado e derruba o B.", "RMSE does the opposite: the 10 cm error becomes 100 when squared and sinks B."),
            op("A acurácia, contando os dias em que cada modelo acertou em cheio", "Accuracy, counting the days each model was spot on", "Acurácia é para classes. Num alvo numérico, quase nunca se acerta em cheio, e o tamanho do erro some.", "Accuracy is for classes. With a numeric target, you almost never hit it exactly, and the error size disappears.")],
            [("O que acontece com um erro de 10 quando ele é elevado ao quadrado?", "What happens to an error of 10 when it is squared?"), ("Se um erro grande é muito pior que vários pequenos, use a métrica que pune erros grandes.", "If one big error is much worse than several small ones, use the metric that punishes big errors."), ("Erros 3, 3, 3, 3 e 0, 0, 0, 12 têm MAE 3, mas RMSE 3 e 6.", "Errors 3, 3, 3, 3 and 0, 0, 0, 12 have MAE 3, but RMSE 3 and 6.")],
            ("MAE trata todo centímetro igual. RMSE pune o erro grande. A escolha depende do que o erro grande causa.", "MAE treats every centimetre the same. RMSE punishes the big error. The choice depends on what the big error causes.")),
    ], ("**MAE**: erro médio, na unidade do alvo, cada erro pesa igual. **RMSE**: eleva ao quadrado, então pune os erros grandes. Escolha pelo que o erro grande custa.", "**MAE**: mean error, in the target's unit, every error weighs the same. **RMSE**: squares first, so it punishes big errors. Choose by what a big error costs.")),

    licao(("Achou quantos? Errou quantos?", "Found how many? Missed how many?"), 5, [
        ideia(("A matriz de confusão", "The confusion matrix"), [
            ("Num classificador de caranguejos doentes, cada previsão cai numa de quatro caixas. **Verdadeiro positivo**: disse doente e estava. **Falso positivo**: disse doente e não estava. **Falso negativo**: disse saudável e estava doente. **Verdadeiro negativo**: disse saudável e estava.",
             "In a sick-crab classifier, each prediction lands in one of four boxes. **True positive**: said sick and it was. **False positive**: said sick and it was not. **False negative**: said healthy but it was sick. **True negative**: said healthy and it was."),
            ("A acurácia junta tudo num número só. A matriz mostra **onde** o modelo erra.", "Accuracy squeezes everything into one number. The matrix shows **where** the model goes wrong.")],
            tabela={"colunas": ["", P("previu doente", "predicted sick"), P("previu saudável", "predicted healthy")],
                    "linhas": [[P("é doente", "is sick"), P("VP = 8", "TP = 8"), P("FN = 12", "FN = 12")], [P("é saudável", "is healthy"), P("FP = 2", "FP = 2"), P("VN = 178", "TN = 178")]],
                    "legenda": P("200 caranguejos: as quatro caixas da matriz de confusão", "200 crabs: the four boxes of the confusion matrix")},
            termo=(("Matriz de confusão", "Confusion matrix"), ("Tabela que cruza o real com o previsto. Em inglês, confusion matrix.", "A table that crosses actual with predicted classes."))),
        ideia(("Precisão, recall e F1", "Precision, recall and F1"), [
            ("**Precisão**: dos que o modelo chamou de doentes, quantos eram? VP / (VP + FP). **Recall**: dos doentes que existiam, quantos ele achou? VP / (VP + FN).",
             "**Precision**: of those the model called sick, how many were? TP / (TP + FP). **Recall**: of the sick ones that existed, how many did it find? TP / (TP + FN)."),
            ("Alarme falso caro pede precisão. Caso perdido caro pede recall. O **F1** junta os dois numa média harmônica, que só fica alta se os dois forem altos.",
             "Costly false alarms call for precision. Costly misses call for recall. **F1** combines both in a harmonic mean, which is only high if both are high.")], quem="nina",
            termo=(("Recall (revocação, sensibilidade)", "Recall (sensitivity)"), ("Fração dos positivos reais que o modelo encontrou: VP / (VP + FN).", "The fraction of actual positives the model found: TP / (TP + FN)."))),
    ], [
        banca(("Coloque cada caso do detector de caranguejos doentes na caixa certa da matriz.", "Put each case from the sick-crab detector in the right box of the matrix."),
              {"tipo": "classificar", "categorias": [{"id": "vp", "texto": P("Verdadeiro positivo", "True positive")}, {"id": "fp", "texto": P("Falso positivo", "False positive")}, {"id": "fn", "texto": P("Falso negativo", "False negative")}, {"id": "vn", "texto": P("Verdadeiro negativo", "True negative")}], "itens": [
                  {"texto": P("O modelo disse **doente**, e o exame confirmou a doença", "The model said **sick**, and the lab test confirmed it"), "certa": "vp", "fb": P("Previu positivo e era positivo: verdadeiro positivo.", "Predicted positive and it was positive: true positive.")},
                  {"texto": P("O modelo disse **doente**, mas o caranguejo estava saudável", "The model said **sick**, but the crab was healthy"), "certa": "fp", "fb": P("Alarme sem motivo: falso positivo.", "An alarm for nothing: false positive.")},
                  {"texto": P("O modelo disse **saudável**, e o caranguejo adoeceu a colônia toda", "The model said **healthy**, and the crab infected the whole colony"), "certa": "fn", "fb": P("Um doente que passou despercebido: falso negativo.", "A sick one that slipped through: false negative.")},
                  {"texto": P("O modelo disse **saudável**, e o caranguejo estava saudável", "The model said **healthy**, and the crab was healthy"), "certa": "vn", "fb": P("Previu negativo e era negativo: verdadeiro negativo.", "Predicted negative and it was negative: true negative.")},
                  {"texto": P("O modelo disse **doente** para um caranguejo que só tinha a carapaça suja de lama", "The model said **sick** for a crab whose shell was just muddy"), "certa": "fp", "fb": P("Parecia doente, não era: outro falso positivo.", "It looked sick, it was not: another false positive.")}]},
              [("Duas perguntas: o que o modelo disse? E o que era de verdade?", "Two questions: what did the model say? And what was true?"), ("“Positivo/negativo” é o que o modelo disse; “verdadeiro/falso” é se ele acertou.", "“Positive/negative” is what the model said; “true/false” is whether it was right."), ("Um teste de gravidez que dá positivo para quem não está grávida é um falso positivo.", "A pregnancy test that says positive for someone who is not pregnant is a false positive.")],
              ("O nome tem duas partes: o que o modelo disse (positivo/negativo) e se acertou (verdadeiro/falso).", "The name has two parts: what the model said (positive/negative) and whether it was right (true/false).")),
        numero(("Na matriz do cartão (VP = 8, FP = 2, FN = 12, VN = 178), qual é o **recall**, em %?", "In the card's matrix (TP = 8, FP = 2, FN = 12, TN = 178), what is the **recall**, in %?"), 40,
               [("Quantos doentes existiam ao todo?", "How many sick crabs were there in total?"), ("Recall = VP / (VP + FN): os achados sobre todos os doentes reais.", "Recall = TP / (TP + FN): the ones found over all actual sick ones."), ("Com VP = 3 e FN = 1, o recall é 3 / 4 = 75%.", "With TP = 3 and FN = 1, recall is 3 / 4 = 75%.")],
               ("8 / (8 + 12) = 40%. A precisão é 80% e a acurácia é 93%, mas o modelo deixa passar 6 de cada 10 doentes.", "8 / (8 + 12) = 40%. Precision is 80% and accuracy is 93%, but the model lets 6 in 10 sick crabs slip by."), tol=0.5, unidade=("%", "%"),
               erros=[(80, "Essa é a precisão, VP / (VP + FP). O recall divide pelos doentes reais: VP + FN.", "That is precision, TP / (TP + FP). Recall divides by the actual sick ones: TP + FN."), (93, "Essa é a acurácia: (8 + 178) / 200. A pergunta é quantos doentes ele achou.", "That is accuracy: (8 + 178) / 200. The question is how many sick ones it found."), (0.4, "Certo como fração. Escreva em porcentagem: 40.", "Right as a fraction. Write it as a percentage: 40.")]),
        escolha(("O detector A tem precisão 0,95 e recall 0,10. A média simples dá 0,53, mas o **F1** dá só 0,18. Por quê?", "Detector A has precision 0.95 and recall 0.10. The plain average is 0.53, but **F1** is only 0.18. Why?"), [
            op("A média harmônica é puxada pelo menor valor: F1 alto exige os dois altos", "The harmonic mean is pulled toward the smaller value: high F1 needs both high", "Isso. O F1 não deixa uma precisão ótima esconder um recall péssimo.", "Yes. F1 does not let great precision hide terrible recall.", True),
            op("O F1 desconta a acurácia do modelo, que fica baixa quando a classe positiva é rara", "F1 subtracts the model's accuracy, which drops when the positive class is rare", "O F1 não usa a acurácia nem os verdadeiros negativos. Ele só combina precisão e recall.", "F1 does not use accuracy or true negatives. It only combines precision and recall."),
            op("O F1 dá mais peso à precisão, porque alarme falso custa mais que caso perdido", "F1 gives more weight to precision, because a false alarm costs more than a miss", "O F1 trata os dois igualmente. Se a precisão pesasse mais, o F1 de A seria alto.", "F1 treats both equally. If precision weighed more, A's F1 would be high."),
            op("Foi erro de conta: a média de 0,95 e 0,10 sempre vale 0,53, em qualquer métrica", "It is a calculation mistake: the mean of 0.95 and 0.10 is always 0.53, in any metric", "A conta está certa. O F1 é 2·P·R / (P + R), uma média diferente da simples.", "The calculation is right. F1 is 2·P·R / (P + R), a different mean from the plain one.")],
            [("Faça a conta: 2 · 0,95 · 0,10 / (0,95 + 0,10).", "Do the maths: 2 · 0.95 · 0.10 / (0.95 + 0.10)."), ("Na média harmônica, um valor pequeno derruba o resultado.", "In a harmonic mean, one small value drags the result down."), ("Ir a 100 km/h na ida e 10 km/h na volta dá média de velocidade de 18 km/h, não 55.", "Going 100 km/h out and 10 km/h back averages 18 km/h overall, not 55.")],
            ("O F1 é alto só quando precisão e recall são altos ao mesmo tempo.", "F1 is high only when precision and recall are both high.")),
    ], ("**Precisão** = VP / (VP + FP): dos alarmes, quantos eram reais. **Recall** = VP / (VP + FN): dos casos reais, quantos achei. **F1** só sobe com os dois.", "**Precision** = TP / (TP + FP): of the alarms, how many were real. **Recall** = TP / (TP + FN): of the real cases, how many I found. **F1** only rises with both.")),

    licao(("Métricas em Python", "Metrics in Python"), 6, [
        ideia(("Tudo em sklearn.metrics", "All in sklearn.metrics"), [
            ("Cada métrica é uma função que recebe o **real** e o **previsto**, nessa ordem.", "Each metric is a function that takes the **actual** and the **predicted** values, in that order."),
            ("Regressão: `mean_absolute_error` e `root_mean_squared_error`. Classificação: `confusion_matrix`, `precision_score`, `recall_score` e `f1_score`.", "Regression: `mean_absolute_error` and `root_mean_squared_error`. Classification: `confusion_matrix`, `precision_score`, `recall_score` and `f1_score`.")],
            trecho=P('from sklearn.metrics import recall_score\n\nrecall = recall_score(y_real, y_previsto)', 'from sklearn.metrics import recall_score\n\nrecall = recall_score(y_true, y_pred)')),
        ideia(("A curva ROC e o AUC", "The ROC curve and AUC"), [
            ("Muitos modelos dão uma **nota** (probabilidade) antes de decidir. Com limiar 0,5 sai uma matriz; com 0,3 sai outra. A curva **ROC** desenha todas elas: recall contra taxa de falsos positivos.",
             "Many models give a **score** (probability) before deciding. A 0.5 threshold gives one matrix; 0.3 gives another. The **ROC** curve draws them all: recall against false positive rate."),
            ("O **AUC** é a área sob essa curva: a chance de um doente sorteado ganhar nota maior que um saudável sorteado. 0,5 é moeda; 1 é perfeito. Ele **não depende do limiar**, por isso recebe as notas, não as previsões 0/1.",
             "**AUC** is the area under that curve: the chance that a random sick crab gets a higher score than a random healthy one. 0.5 is a coin flip; 1 is perfect. It **does not depend on the threshold**, so it takes the scores, not the 0/1 predictions.")], quem="tavares",
            termo=(("AUC (área sob a curva ROC)", "AUC (area under the ROC curve)"), ("Mede o quanto as notas do modelo ordenam positivos acima de negativos, sem escolher limiar.", "Measures how well the model's scores rank positives above negatives, without picking a threshold."))),
    ], [
        codigo(("Dois modelos preveem a maré de 8 dias. O A já está calculado. Complete o MAE e o RMSE do B e compare na prancha.", "Two models forecast the tide for 8 days. A is already done. Fill in B's MAE and RMSE and compare them on the board."),
               '''from sklearn.metrics import mean_absolute_error, root_mean_squared_error

mare_real = [120, 135, 150, 142, 128, 160, 155, 138]
previsao_a = [124, 131, 153, 139, 132, 156, 158, 135]
previsao_b = [120, 136, 149, 142, 129, 160, 154, 162]

mae_a = mean_absolute_error(mare_real, previsao_a)
rmse_a = root_mean_squared_error(mare_real, previsao_a)
mae_b = ___(mare_real, previsao_b)
rmse_b = ___(mare_real, previsao_b)
print("A: MAE", round(mae_a, 2), "| RMSE", round(rmse_a, 2))
print("B: MAE", round(mae_b, 2), "| RMSE", round(rmse_b, 2))

plotar(["MAE A", "MAE B", "RMSE A", "RMSE B"], [mae_a, mae_b, rmse_a, rmse_b], tipo="barras", tinta="indigo")''',
               '''from sklearn.metrics import mean_absolute_error, root_mean_squared_error

mare_real = [120, 135, 150, 142, 128, 160, 155, 138]
previsao_a = [124, 131, 153, 139, 132, 156, 158, 135]
previsao_b = [120, 136, 149, 142, 129, 160, 154, 162]

mae_a = mean_absolute_error(mare_real, previsao_a)
rmse_a = root_mean_squared_error(mare_real, previsao_a)
mae_b = mean_absolute_error(mare_real, previsao_b)
rmse_b = root_mean_squared_error(mare_real, previsao_b)
print("A: MAE", round(mae_a, 2), "| RMSE", round(rmse_a, 2))
print("B: MAE", round(mae_b, 2), "| RMSE", round(rmse_b, 2))

plotar(["MAE A", "MAE B", "RMSE A", "RMSE B"], [mae_a, mae_b, rmse_a, rmse_b], tipo="barras", tinta="indigo")''',
               [('_perto(mae_b, 3.5)', "O MAE do B deveria dar 3.5 cm. Use `mean_absolute_error` com o real primeiro.", "B's MAE should be 3.5 cm. Use `mean_absolute_error` with the actual values first."),
                ('_perto(rmse_b, 8.5147)', "O RMSE do B deveria dar cerca de 8.51 cm. Use `root_mean_squared_error`.", "B's RMSE should be about 8.51 cm. Use `root_mean_squared_error`."),
                ('len(_camadas) == 1', "Não apague o `plotar` do fim: a prancha mostra as quatro barras.", "Do not delete the `plot` at the end: the board shows the four bars.")],
               [("Qual das duas funções importadas mede o erro médio absoluto?", "Which of the two imported functions measures the mean absolute error?"), ("É igual às linhas do A, trocando `previsao_a` por `previsao_b`.", "It is like A's lines, swapping `prediction_a` for `prediction_b`."), ("`mean_absolute_error(real, previsto)` devolve o MAE; `root_mean_squared_error(real, previsto)` devolve o RMSE.", "`mean_absolute_error(actual, predicted)` returns the MAE; `root_mean_squared_error(actual, predicted)` returns the RMSE.")],
               ("Mesmo MAE, 3,5 cm. Mas o RMSE do B é 8,5 cm contra 3,5 do A: aquele único erro de 24 cm no último dia pesa muito no quadrado.", "Same MAE, 3.5 cm. But B's RMSE is 8.5 cm against A's 3.5: that single 24 cm miss on the last day weighs a lot once squared."),
               pacotes=["sklearn"], pecas=["mean_absolute_error", "root_mean_squared_error", "accuracy_score"], painel={"eixos": {"x": P("métrica", "metric"), "y": P("erro (cm)", "error (cm)")}}),
        codigo(("O detector de caranguejos deu uma nota para 20 caranguejos. Complete o recall (com as previsões 0/1) e o AUC (com as notas).", "The crab detector scored 20 crabs. Fill in the recall (with the 0/1 predictions) and the AUC (with the scores)."),
               '''from sklearn.metrics import confusion_matrix, precision_score, recall_score, roc_auc_score

# 1 = caranguejo doente || 1 = sick crab
doente = [1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0]
prob = [.9, .2, .1, .4, .3, .6, .1, .8, .2, .1, .35, .05, .2, .7, .1, .15, .55, .3, .1, .2]
previsto = [1 if p >= 0.5 else 0 for p in prob]

print(confusion_matrix(doente, previsto))
precisao = precision_score(doente, previsto)
recall = ___(doente, previsto)
auc = roc_auc_score(doente, ___)
print("«precisão|precision»:", precisao, "| recall:", recall, "| AUC:", round(auc, 3))''',
               '''from sklearn.metrics import confusion_matrix, precision_score, recall_score, roc_auc_score

# 1 = caranguejo doente || 1 = sick crab
doente = [1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0]
prob = [.9, .2, .1, .4, .3, .6, .1, .8, .2, .1, .35, .05, .2, .7, .1, .15, .55, .3, .1, .2]
previsto = [1 if p >= 0.5 else 0 for p in prob]

print(confusion_matrix(doente, previsto))
precisao = precision_score(doente, previsto)
recall = recall_score(doente, previsto)
auc = roc_auc_score(doente, prob)
print("«precisão|precision»:", precisao, "| recall:", recall, "| AUC:", round(auc, 3))''',
               [('_perto(recall, 0.6)', "O recall deveria dar 0.6: 3 dos 5 doentes. Use `recall_score(doente, previsto)`.", "Recall should be 0.6: 3 of the 5 sick crabs. Use `recall_score(sick, predicted)`."),
                ('not _perto(auc, 0.7333)', "Esse AUC usou as previsões 0/1. O AUC precisa das **notas** (`prob`), para olhar todos os limiares.", "That AUC used the 0/1 predictions. AUC needs the **scores** (`prob`), to look at every threshold."),
                ('_perto(auc, 0.92)', "O AUC com as notas deveria dar 0.92. Passe `prob` como segundo argumento.", "The AUC with the scores should be 0.92. Pass `prob` as the second argument."),
                ('"AUC" in _saida', "Mantenha o `print` do fim.", "Keep the `print` at the end.")],
               [("Qual função importada mede quantos doentes foram achados?", "Which imported function measures how many sick crabs were found?"), ("Recall usa as previsões 0/1. AUC usa as notas, porque varre todos os limiares.", "Recall uses the 0/1 predictions. AUC uses the scores, because it sweeps every threshold."), ("Num detector de spam: `recall_score(spam, decidiu)` e `roc_auc_score(spam, nota_spam)`.", "In a spam detector: `recall_score(spam, decided)` and `roc_auc_score(spam, spam_score)`.")],
               ("Precisão 0,6, recall 0,6, e AUC 0,92: as notas ordenam bem os doentes. Com outro limiar, o mesmo modelo acharia mais deles.", "Precision 0.6, recall 0.6, and AUC 0.92: the scores rank the sick crabs well. With a different threshold, the same model would find more of them."),
               pacotes=["sklearn"], pecas=["recall_score", "prob", "previsto", "precision_score"], semPrancha=True),
        escolha(("O modelo X tem AUC 0,90 e o Y tem AUC 0,62. O que dá para dizer **sem escolher limiar**?", "Model X has AUC 0.90 and Y has AUC 0.62. What can you say **without picking a threshold**?"), [
            op("As notas de X separam melhor doentes e saudáveis do que as de Y", "X's scores separate sick and healthy crabs better than Y's", "Isso. O AUC mede a ordem das notas, qualquer que seja o limiar escolhido depois.", "Yes. AUC measures how the scores are ordered, whatever threshold is picked later.", True),
            op("X acerta 90% dos caranguejos e Y acerta 62%, com o limiar padrão de 0,5", "X gets 90% of crabs right and Y gets 62%, with the default threshold of 0.5", "AUC não é acurácia. A acurácia depende do limiar; o AUC não.", "AUC is not accuracy. Accuracy depends on the threshold; AUC does not."),
            op("X tem recall de 0,90 em qualquer limiar, e Y nunca passa de 0,62", "X has a recall of 0.90 at any threshold, and Y never goes above 0.62", "O recall muda com o limiar. Com limiar baixo, até Y chega a recall 1.", "Recall changes with the threshold. With a low threshold, even Y reaches recall 1."),
            op("Y é quase inútil, porque qualquer AUC abaixo de 0,70 é pior que jogar moeda", "Y is nearly useless, because any AUC below 0.70 is worse than a coin flip", "A moeda dá AUC 0,5. Y é fraco, mas ainda ordena um pouco melhor que o acaso.", "A coin gives AUC 0.5. Y is weak, but it still ranks a bit better than chance.")],
            [("O AUC olha uma matriz só ou todas?", "Does AUC look at one matrix or all of them?"), ("AUC é a chance de um positivo sorteado ter nota maior que um negativo sorteado.", "AUC is the chance that a random positive scores higher than a random negative."), ("Um AUC de 0,75 quer dizer: em 3 de 4 pares doente/saudável, o doente recebe a nota maior.", "An AUC of 0.75 means: in 3 of 4 sick/healthy pairs, the sick one gets the higher score.")],
            ("O AUC compara a ordem das notas. Depois, para usar o modelo, ainda falta escolher o limiar.", "AUC compares how the scores are ordered. To actually use the model, you still have to pick a threshold.")),
    ], ("As métricas recebem **(real, previsto)**. Recall, precisão e F1 usam as previsões 0/1; o **AUC** usa as notas e não depende do limiar.", "Metrics take **(actual, predicted)**. Recall, precision and F1 use the 0/1 predictions; **AUC** uses the scores and does not depend on the threshold.")),
]

DESAFIO = licao(("Os 97% do fornecedor", "The vendor's 97%"), 8, [
    ideia(("Uma proposta brilhante demais", "A proposal that shines too much"), [
        ("Uma empresa quer vender à estação um sensor que avisa sobre **floração de algas tóxicas**. O folheto diz: “97% de acurácia”. Nos nossos testes, de 300 amostras de água, só 9 tinham floração.",
         "A company wants to sell the station a sensor that warns about **toxic algae blooms**. The brochure says: “97% accuracy”. In our trials, of 300 water samples, only 9 had a bloom."),
        ("Antes de assinar qualquer coisa, quero a baseline, o recall e o AUC na mesa. E uma frase honesta sobre o que esse sensor vale. Os dados são inventados, mas o truque do folheto é bem real.",
         "Before signing anything, I want the baseline, the recall and the AUC on the table. And one honest sentence about what this sensor is worth. The data is made up, but the brochure's trick is very real.")], quem="tavares"),
], [
    codigo(("Calcule a acurácia da baseline, o recall do sensor (com as previsões) e o AUC (com as notas de risco).", "Compute the baseline accuracy, the sensor's recall (with the predictions) and the AUC (with the risk scores)."),
           '''import numpy as np
from sklearn.metrics import accuracy_score, recall_score, roc_auc_score

rng = np.random.default_rng(11)
# 300 amostras de água; 1 = floração de algas tóxicas (só 9) || 300 water samples; 1 = toxic algae bloom (only 9)
floracao = np.zeros(300, dtype=int)
floracao[:9] = 1
rng.shuffle(floracao)

# o sensor dá uma nota de risco e alarma a partir de 0.5 || the sensor gives a risk score and alarms from 0.5 up
risco = np.where(floracao == 1, rng.uniform(0.25, 0.48, 300), rng.uniform(0.0, 0.42, 300))
previsto = (risco >= 0.5).astype(int)

acuracia = accuracy_score(floracao, previsto)
# baseline: dizer 0 (sem floração) para todas || baseline: say 0 (no bloom) for all
acuracia_base = ___
recall = recall_score(floracao, ___)
auc = roc_auc_score(floracao, ___)
print("«acurácia|accuracy»:", acuracia, "| baseline:", acuracia_base, "| recall:", recall, "| AUC:", round(auc, 3))

plotar(list(range(300)), risco, classes=floracao, nome="«amostras|samples»")
plotar([0, 299], [0.5, 0.5], tipo="linha", tinta="vermelho", nome="«limiar 0,5|threshold 0.5»")''',
           '''import numpy as np
from sklearn.metrics import accuracy_score, recall_score, roc_auc_score

rng = np.random.default_rng(11)
# 300 amostras de água; 1 = floração de algas tóxicas (só 9) || 300 water samples; 1 = toxic algae bloom (only 9)
floracao = np.zeros(300, dtype=int)
floracao[:9] = 1
rng.shuffle(floracao)

# o sensor dá uma nota de risco e alarma a partir de 0.5 || the sensor gives a risk score and alarms from 0.5 up
risco = np.where(floracao == 1, rng.uniform(0.25, 0.48, 300), rng.uniform(0.0, 0.42, 300))
previsto = (risco >= 0.5).astype(int)

acuracia = accuracy_score(floracao, previsto)
# baseline: dizer 0 (sem floração) para todas || baseline: say 0 (no bloom) for all
acuracia_base = (floracao == 0).mean()
recall = recall_score(floracao, previsto)
auc = roc_auc_score(floracao, risco)
print("«acurácia|accuracy»:", acuracia, "| baseline:", acuracia_base, "| recall:", recall, "| AUC:", round(auc, 3))

plotar(list(range(300)), risco, classes=floracao, nome="«amostras|samples»")
plotar([0, 299], [0.5, 0.5], tipo="linha", tinta="vermelho", nome="«limiar 0,5|threshold 0.5»")''',
           [('_perto(acuracia_base, 0.97)', "A baseline acerta todas as amostras sem floração: 291 de 300. Tente `(floracao == 0).mean()`.", "The baseline gets every no-bloom sample right: 291 of 300. Try `(bloom == 0).mean()`."),
            ('recall == 0', "O recall usa as previsões 0/1 do sensor: `recall_score(floracao, previsto)`.", "Recall uses the sensor's 0/1 predictions: `recall_score(bloom, predicted)`."),
            ('_perto(auc, 0.8797)', "O AUC usa as notas, não as previsões: `roc_auc_score(floracao, risco)`.", "AUC uses the scores, not the predictions: `roc_auc_score(bloom, risk)`."),
            ('len(_camadas) == 2', "Mantenha os dois `plotar` do fim.", "Keep both `plot` calls at the end.")],
           [("Quantas amostras a baseline acerta dizendo sempre 0?", "How many samples does the baseline get right by always saying 0?"), ("Baseline: fração de zeros. Recall: previsões. AUC: notas.", "Baseline: share of zeros. Recall: predictions. AUC: scores."), ("Num caso com 5 positivos em 100, a baseline dá `(y == 0).mean()` = 0.95.", "In a case with 5 positives in 100, the baseline gives `(y == 0).mean()` = 0.95.")],
           ("97% de acurácia, igual à baseline, e recall zero: o sensor nunca alarmou. Mas o AUC de 0,88 mostra que as notas sobem nas florações. O limiar 0,5 está alto demais, e todas ficam abaixo da linha vermelha.", "97% accuracy, the same as the baseline, and zero recall: the sensor never alarmed. But the AUC of 0.88 shows the scores do rise on blooms. The 0.5 threshold is too high, and every bloom sits below the red line."),
           pacotes=["sklearn"], pecas=["(floracao == 0).mean()", "previsto", "risco", "floracao.mean()"], painel={"eixos": {"x": P("amostra", "sample"), "y": P("nota de risco", "risk score")}}),
    escolha(("Qual frase o Dr. Tavares deve mandar ao fornecedor?", "Which sentence should Dr. Tavares send to the vendor?"), [
        op("Do jeito que está, não vale nada: empata com a baseline e não acha floração. O AUC de 0,88 sugere baixar o limiar.", "As it stands, it is worthless: it ties the baseline and finds no bloom. The 0.88 AUC suggests lowering the threshold.", "Isso: diz por que os 97% não valem nada e onde há esperança, sem exagerar.", "Yes: it says why the 97% is worthless and where there is hope, without overselling.", True),
        op("Ótimo produto: 97% de acurácia e AUC de 0,88 mostram que o sensor está pronto para alarmar as florações na estação.", "Great product: 97% accuracy and a 0.88 AUC show the sensor is ready to alarm on blooms at the station.", "Pronto, não: com o limiar atual ele nunca alarmou. Os 97% são só a maioria sem floração.", "Not ready: with the current threshold it never alarmed. The 97% is just the no-bloom majority."),
        op("Inútil para sempre: um recall de zero prova que as notas de risco não têm informação alguma sobre florações.", "Useless forever: a recall of zero proves the risk scores carry no information at all about blooms.", "O AUC de 0,88 mostra o contrário: as notas ordenam bem. O problema está no limiar.", "The 0.88 AUC shows the opposite: the scores rank well. The problem is the threshold."),
        op("Aceitável: o RMSE das notas de risco é baixo, então os erros do sensor são pequenos e raramente graves.", "Acceptable: the RMSE of the risk scores is low, so the sensor's errors are small and rarely serious.", "RMSE é para alvo numérico. Aqui o erro grave é perder uma floração, e ele perdeu todas.", "RMSE is for numeric targets. Here the serious error is missing a bloom, and it missed them all.")],
        [("Quantas florações o sensor achou?", "How many blooms did the sensor find?"), ("Junte as três pistas: acurácia contra baseline, recall e AUC.", "Put the three clues together: accuracy against baseline, recall and AUC."), ("Um alarme de incêndio com sensor bom e volume no zero: o problema não é o sensor, é o ajuste.", "A fire alarm with a good sensor and the volume at zero: the problem is not the sensor, it is the setting.")],
        ("Acurácia igual à baseline e recall zero: não vale nada assim. O AUC diz que vale a pena procurar outro limiar.", "Accuracy equal to the baseline and zero recall: worthless as it is. The AUC says another threshold is worth looking for.")),
], ("Numa classe rara, acurácia alta pode ser só a maioria. Mostre a **baseline**, o **recall** e o **AUC**: o AUC diz se as notas prestam, o limiar decide se o modelo alarma.", "With a rare class, high accuracy can be just the majority. Show the **baseline**, the **recall** and the **AUC**: AUC says whether the scores are any good, the threshold decides whether the model alarms."))
DESAFIO["entrega"] = P("O folheto dos 97% voltou com um parecer: igual à baseline, recall zero, AUC 0,88. A estação agora pede baseline, recall e AUC em todo relatório.", "The 97% brochure went back with a verdict: same as the baseline, zero recall, AUC 0.88. The station now asks for baseline, recall and AUC in every report.")
