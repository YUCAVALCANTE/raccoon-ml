"""Mundo 16 · Forecast: validar no tempo, construir lags só com o passado e ganhar da baseline sazonal."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"consumo": "usage", "serie": "series", "padrao": "pattern", "semanas": "weeks", "semana": "week", "cortes": "splits",
           "ingenuo": "naive", "erros_modelo": "model_errors", "erros_ingenuo": "naive_errors", "mae_modelo": "model_mae", "mae_ingenuo": "naive_mae",
           "completa": "full", "atributos": "features", "dobra": "fold", "dobras": "folds", "sazonal": "seasonal"})

MUNDO = {"numero": "16", "nome": "Forecast", "lugar": "m16", "ato": 4,
         "titulo": P("O futuro não entra no treino", "The future stays out of training"),
         "abertura": P("Prever a semana que vem parece fácil até a gente perceber quantos jeitos existem de espiar o futuro sem querer.",
                       "Forecasting next week looks easy until you notice how many ways there are to peek at the future by accident."),
         "competencia": P("Validar no tempo, criar lags só com o passado e comparar com a baseline sazonal", "Validate over time, build lags from the past only and compare with the seasonal baseline")}

# Consumo diário de energia da estação: 14 semanas inventadas, dias úteis mais altos, fim de semana mais baixo.
SERIE = '''rng = np.random.default_rng(6)
semanas = 14
padrao = np.array([62, 64, 63, 65, 60, 44, 41])  # seg a dom, em kWh || Mon to Sun, in kWh
consumo = np.tile(padrao, semanas) + 0.15 * np.arange(7 * semanas) + rng.normal(0, 2.5, 7 * semanas)
serie = pd.DataFrame({"consumo": consumo.round(1)})'''

LICOES = [
    licao(("O tempo tem direção", "Time has a direction"), 4, [
        ideia(("Os 1.2 kWh da Nina", "Nina's 1.2 kWh"), [
            ("Fiz a previsão do consumo de energia da estação! Separei treino e teste com `train_test_split`, e o erro médio deu só **1.2 kWh** por dia.",
             "I built the station's energy usage forecast! I split train and test with `train_test_split`, and the mean error was only **1.2 kWh** a day."),
            ("O `train_test_split` embaralha os dias. Para prever uma sexta do teste, o modelo treinou com a quinta e o sábado em volta dela. Na vida real, no domingo, ninguém conhece o sábado seguinte.",
             "`train_test_split` shuffles the days. To predict a Friday in the test set, the model trained on the Thursday and Saturday around it. In real life, on Sunday, nobody knows next Saturday.")], quem="nina",
            termo=(("Série temporal", "Time series"), ("Dados em que a ordem importa: cada linha é um momento, e o passado ajuda a prever o que vem depois.", "Data where order matters: each row is a moment, and the past helps predict what comes next."))),
        ideia(("Validação que anda para a frente", "Validation that moves forward"), [
            ("Valide como o modelo vai ser usado: **treine no passado, teste no que vem depois**. Nunca embaralhe o tempo.",
             "Validate the way the model will be used: **train on the past, test on what comes after**. Never shuffle time."),
            ("O `TimeSeriesSplit` faz isso em várias dobras: o treino cresce, e a validação é sempre o bloco seguinte.",
             "`TimeSeriesSplit` does this over several folds: training grows, and validation is always the next block.")],
            termo=(("TimeSeriesSplit", "TimeSeriesSplit"), ("Validação cruzada para séries: em cada dobra, todo dia de treino vem antes de todo dia de validação.", "Cross-validation for series: in each fold, every training day comes before every validation day.")),
            tabela={"colunas": [P("dobra", "fold"), P("treino (dias)", "train (days)"), P("validação (dias)", "validation (days)")],
                    "linhas": [[1, "1–20", "21–36"], [2, "1–36", "37–52"], [3, "1–52", "53–68"], [4, "1–68", "69–84"]],
                    "legenda": P("TimeSeriesSplit com 4 dobras em 84 dias", "TimeSeriesSplit with 4 folds over 84 days")}),
    ], [
        banca(("Cada jeito de validar a previsão de consumo respeita o tempo ou usa o futuro?", "Does each way of validating the usage forecast respect time or use the future?"),
              {"tipo": "classificar", "categorias": [{"id": "ok", "texto": P("Respeita o tempo", "Respects time")}, {"id": "fut", "texto": P("Usa o futuro", "Uses the future")}], "itens": [
                  {"texto": P("`KFold(shuffle=True)` nos dias da série", "`KFold(shuffle=True)` over the days of the series"), "certa": "fut", "fb": P("Embaralhado, o treino tem dias depois da validação.", "Shuffled, training contains days after validation.")},
                  {"texto": P("Treinar de janeiro a setembro e testar de outubro a dezembro", "Train January to September and test October to December"), "certa": "ok", "fb": P("Passado no treino, futuro no teste: igual ao uso real.", "Past in training, future in testing: just like real use.")},
                  {"texto": P("`TimeSeriesSplit(n_splits=4)` para escolher o modelo", "`TimeSeriesSplit(n_splits=4)` to choose the model"), "certa": "ok", "fb": P("Cada dobra valida em dias que vêm depois do treino.", "Each fold validates on days that come after training.")},
                  {"texto": P("Padronizar com a média da série inteira antes de separar", "Standardise with the mean of the whole series before splitting"), "certa": "fut", "fb": P("A média inclui os dias do teste: informação do futuro vazou para o treino.", "The mean includes test days: information from the future leaked into training.")},
                  {"texto": P("Uma média móvel centrada: 3 dias antes, o dia e 3 dias depois", "A centred moving average: 3 days before, the day and 3 days after"), "certa": "fut", "fb": P("Os 3 dias depois ainda não aconteceram quando a previsão é feita.", "The 3 days after have not happened yet when the forecast is made.")}]},
              [("No momento da previsão, essa informação já existiria?", "At forecast time, would this information already exist?"),
               ("Respeita o tempo: tudo o que o modelo usa vem antes do que ele prevê. Usa o futuro: embaralhar, estatística da série inteira, janelas que olham para a frente.", "Respects time: everything the model uses comes before what it predicts. Uses the future: shuffling, whole-series statistics, windows that look ahead."),
               ("Prever o placar de um jogo lendo o jornal do dia seguinte dá 100% de acerto, e não serve para nada.", "Predicting a match score by reading the next day's paper gives 100% accuracy, and is useless.")],
              ("Em série temporal, o vazamento quase sempre vem do futuro: embaralhar, normalizar com tudo, ou janelas que olham para a frente.", "In time series, leakage almost always comes from the future: shuffling, normalising with everything, or windows that look ahead."),
              previsao=(("Com os dias embaralhados, o erro medido pela Nina tende a ficar…", "With shuffled days, the error Nina measured tends to be…"),
                        [("menor do que o erro real, no uso", "smaller than the real error, in use"), ("igual ao erro real", "the same as the real error"), ("maior do que o erro real", "larger than the real error")], 0,
                        ("Com vizinhos do futuro no treino, prever fica fácil demais. No uso, o erro sobe.", "With future neighbours in training, predicting gets too easy. In use, the error goes up."))),
        escolha(("Com `TimeSeriesSplit`, o erro da Nina subiu de 1.2 para 2.9 kWh. Qual número vai para o relatório?", "With `TimeSeriesSplit`, Nina's error went from 1.2 to 2.9 kWh. Which number goes in the report?"), [
            op("2.9 kWh, porque é medido como a previsão vai ser usada", "2.9 kWh, because it is measured the way the forecast will be used", "Isso. O 1.2 era otimista: o modelo via os dias em volta do que previa.", "Yes. The 1.2 was optimistic: the model saw the days around what it predicted.", True),
            op("1.2 kWh, porque a validação com mais embaralhamento usa mais dados", "1.2 kWh, because the more shuffled validation uses more data", "Mais dados do futuro não ajudam: só deixam a prova fácil demais.", "More data from the future does not help: it just makes the exam too easy."),
            op("A média dos dois, 2.05 kWh, para equilibrar o otimismo e o pessimismo", "The average of both, 2.05 kWh, to balance optimism and pessimism", "Misturar uma medida errada com uma certa não gera uma medida melhor.", "Mixing a wrong measurement with a right one does not make a better one."),
            op("Nenhum dos dois; é preciso testar no teste final antes de dizer qualquer coisa", "Neither; you must check the final test before saying anything", "O teste final vem no fim, uma vez. A validação temporal já é o número honesto até lá.", "The final test comes at the end, once. Time-based validation is already the honest number until then.")],
            [("Qual das duas validações parece com domingo à noite, prevendo a semana?", "Which validation looks like Sunday night, forecasting the week?"),
             ("Reporte a validação que imita o uso: passado no treino, futuro na validação.", "Report the validation that mimics use: past in training, future in validation."),
             ("Simulado com o gabarito ao lado dá nota alta, mas a prova de verdade não vem com gabarito.", "A mock exam with the answer key beside it gives a high score, but the real exam has no key.")],
            ("O erro que importa é o medido do jeito que o modelo vai trabalhar. Em série temporal, isso quer dizer validar para a frente.", "The error that matters is the one measured the way the model will work. In time series, that means validating forward.")),
        numero(("Com 84 dias e `TimeSeriesSplit(n_splits=4)`, cada bloco de validação tem 84 // 5 = 16 dias. Quantos dias tem o **treino da última dobra**?", "With 84 days and `TimeSeriesSplit(n_splits=4)`, each validation block has 84 // 5 = 16 days. How many days are in the **last fold's training**?"), 68,
               [("A última dobra valida nos 16 dias finais. O que sobra antes deles?", "The last fold validates on the final 16 days. What is left before them?"),
                ("Treino da última dobra = total menos o último bloco de validação.", "Last fold's training = total minus the last validation block."),
                ("Com 50 dias e blocos de 10, a última dobra treina em 40 dias e valida nos 10 finais.", "With 50 days and blocks of 10, the last fold trains on 40 days and validates on the final 10.")],
               ("84 − 16 = 68 dias, como na tabela. A primeira dobra treina só em 20: o treino cresce a cada dobra.", "84 − 16 = 68 days, as in the table. The first fold trains on only 20: training grows each fold."), unidade=("dias", "days"),
               erros=[(20, "Esse é o treino da primeira dobra. A pergunta é a última.", "That is the first fold's training. The question is about the last one."),
                      (16, "Esse é o tamanho de cada bloco de validação.", "That is the size of each validation block."),
                      (64, "Você tirou 4 × 5 dias. Tire só o último bloco, de 16 dias.", "You subtracted 4 × 5 days. Subtract only the last block, 16 days.")]),
    ], ("Em série temporal, **nunca embaralhe**: treine no passado e valide no que vem depois. O `TimeSeriesSplit` faz isso em dobras que andam para a frente.", "In time series, **never shuffle**: train on the past and validate on what comes after. `TimeSeriesSplit` does it in folds that move forward.")),

    licao(("Quem só repete a semana passada", "Whoever just repeats last week"), 4, [
        ideia(("As baselines do tempo", "Time's baselines"), [
            ("Antes de qualquer modelo: quanto erra quem chuta? Em série, há dois chutes clássicos. O **ingênuo**: amanhã igual a hoje. O **ingênuo sazonal**: a próxima segunda igual à segunda passada.",
             "Before any model: how wrong is a plain guess? For a series there are two classic guesses. **Naive**: tomorrow equals today. **Seasonal naive**: next Monday equals last Monday."),
            ("O consumo da estação cai no fim de semana, quando os laboratórios fecham. Com um padrão semanal assim, a régua é o ingênuo sazonal.",
             "The station's usage drops at the weekend, when the labs close. With a weekly pattern like that, the bar is the seasonal naive.")],
            termo=(("Ingênuo sazonal", "Seasonal naive"), ("Baseline que repete o valor do mesmo ponto do ciclo anterior: a mesma hora de ontem, o mesmo dia da semana passada.", "A baseline that repeats the value from the same point in the previous cycle: same hour yesterday, same weekday last week."))),
        ideia(("Lags: atributos feitos de passado", "Lags: features made of the past"), [
            ("Um **lag** é o valor de k dias atrás, usado como atributo. `lag_7` de uma terça é o consumo da terça anterior. O ingênuo sazonal é só prever o `lag_7`.",
             "A **lag** is the value from k days ago, used as a feature. A Tuesday's `lag_7` is the previous Tuesday's usage. Seasonal naive is just predicting `lag_7`."),
            ("Um modelo com vários lags pode juntar a semana passada, a retrasada e a tendência, e assim ganhar do chute.",
             "A model with several lags can combine last week, the week before and the trend, and so beat the guess.")], quem="tavares",
            tabela={"colunas": [P("dia", "day"), P("semana 1 (kWh)", "week 1 (kWh)"), P("semana 2 (kWh)", "week 2 (kWh)")],
                    "linhas": [[P("seg", "Mon"), 62, 63], [P("ter", "Tue"), 65, 64], [P("qua", "Wed"), 63, 66], [P("qui", "Thu"), 66, 65], [P("sex", "Fri"), 60, 61], [P("sáb", "Sat"), 45, 43], [P("dom", "Sun"), 41, 40]],
                    "legenda": P("Consumo de duas semanas (dados inventados)", "Two weeks of usage (made-up data)")}),
    ], [
        numero(("Pela tabela, o que o **ingênuo sazonal** prevê para o sábado da semana 3?", "From the table, what does the **seasonal naive** predict for Saturday of week 3?"), 43,
               [("Qual dia da tabela é “o mesmo ponto do ciclo anterior”?", "Which day in the table is “the same point of the previous cycle”?"),
                ("Ingênuo sazonal semanal: repete o mesmo dia da semana anterior.", "Weekly seasonal naive: repeat the same weekday from the week before."),
                ("Para a quarta da semana 3, ele preveria 66, a quarta da semana 2.", "For Wednesday of week 3, it would predict 66, Wednesday of week 2.")],
               ("43 kWh, o sábado da semana 2. Repare que o ingênuo simples (o último dia, domingo) diria 40.", "43 kWh, Saturday of week 2. Notice the plain naive (the last day, Sunday) would say 40."), unidade=("kWh", "kWh"),
               erros=[(40, "Esse é o ingênuo simples: o último dia observado. O sazonal repete o mesmo dia da semana.", "That is the plain naive: the last observed day. The seasonal one repeats the same weekday."),
                      (45, "Esse é o sábado da semana 1. Use o ciclo mais recente, a semana 2.", "That is Saturday of week 1. Use the most recent cycle, week 2."),
                      (44, "Essa é a média dos dois sábados. O ingênuo sazonal só repete o último.", "That is the average of both Saturdays. Seasonal naive only repeats the last one.")]),
        numero(("Numa validação, o ingênuo sazonal previu 60, 64 e 42 kWh; o consumo real foi 63, 61 e 44. Qual é o **MAE** do ingênuo sazonal?", "On a validation block, the seasonal naive predicted 60, 64 and 42 kWh; actual usage was 63, 61 and 44. What is the seasonal naive's **MAE**?"), 2.67,
               [("O MAE ignora o sinal do erro. Qual é o tamanho de cada erro?", "MAE ignores the sign of the error. How big is each error?"),
                ("MAE = média de |real − previsto|.", "MAE = mean of |actual − predicted|."),
                ("Erros de 1, −2 e 3 dão MAE = (1 + 2 + 3) / 3 = 2.", "Errors of 1, −2 and 3 give MAE = (1 + 2 + 3) / 3 = 2.")],
               ("|3| + |−3| + |2| = 8, dividido por 3: 2.67 kWh. Essa é a régua que um modelo precisa vencer.", "|3| + |−3| + |2| = 8, divided by 3: 2.67 kWh. That is the bar a model has to beat."), tol=0.03, unidade=("kWh", "kWh"),
               erros=[(0.67, "Você deixou os sinais se cancelarem. Use o valor absoluto de cada erro.", "You let the signs cancel. Use the absolute value of each error."),
                      (8, "Essa é a soma. Divida pelos 3 dias.", "That is the sum. Divide by the 3 days.")]),
        escolha(("Domingo à noite, a estação prevê **a semana inteira** que vem. Para a sexta-feira, qual atributo ainda pode entrar?", "On Sunday night, the station forecasts **the whole** coming week. For Friday, which feature can still be used?"), [
            op("O consumo da sexta passada (lag 7)", "Last Friday's usage (lag 7)", "Isso. No domingo, a sexta passada já aconteceu.", "Yes. On Sunday, last Friday has already happened.", True),
            op("O consumo da quinta da semana que vem, o dia anterior (lag 1)", "Next week's Thursday usage, the day before (lag 1)", "No domingo, essa quinta ainda não aconteceu. O lag 1 só serve para prever um dia à frente.", "On Sunday, that Thursday has not happened yet. Lag 1 only works one day ahead."),
            op("A média de consumo da semana que vem, que mostra bem o nível", "Next week's average usage, which shows the level well", "É exatamente o que se quer prever. Usar isso é colar a resposta.", "It is exactly what we want to predict. Using it is copying the answer."),
            op("A temperatura medida na própria sexta, que explica o ar-condicionado", "The temperature measured on that Friday, which explains air conditioning", "Medida na sexta, ela não existe no domingo. No máximo, a previsão do tempo.", "Measured on Friday, it does not exist on Sunday. At most, the weather forecast.")],
            [("No domingo à noite, quais dias já têm consumo medido?", "On Sunday night, which days already have usage measured?"),
             ("Para prever h dias à frente, só valem lags de h dias ou mais.", "To forecast h days ahead, only lags of h days or more are valid."),
             ("Para prever o trânsito de daqui a 3 horas, o trânsito de agora vale; o de daqui a 2 horas, não.", "To forecast traffic 3 hours ahead, current traffic is fine; traffic 2 hours from now is not.")],
            ("O horizonte decide os lags: prevendo até 7 dias à frente, o lag 7 é o mais recente que existe para todos os dias.", "The horizon decides the lags: forecasting up to 7 days ahead, lag 7 is the most recent one that exists for every day.")),
    ], ("A régua de uma série com ciclo semanal é o **ingênuo sazonal** (repetir a semana passada). Lags são atributos feitos só de passado, e o horizonte decide quais existem.", "The bar for a series with a weekly cycle is the **seasonal naive** (repeat last week). Lags are features made only of the past, and the horizon decides which exist.")),

    licao(("Lags e validação no tempo em Python", "Lags and time validation in Python"), 6, [
        ideia(("shift e rolling", "shift and rolling"), [
            ("No pandas, `shift(k)` empurra a coluna k linhas para baixo: cada dia recebe o valor de k dias atrás. É o lag.",
             "In pandas, `shift(k)` pushes the column k rows down: each day gets the value from k days ago. That is the lag."),
            ("Uma média móvel com `rolling(7).mean()` **inclui o próprio dia**. Para usar só o passado, empurre antes: `shift(1).rolling(7).mean()`.",
             "A moving average with `rolling(7).mean()` **includes the day itself**. To use only the past, push first: `shift(1).rolling(7).mean()`.")],
            trecho=P('serie["lag_7"] = serie["consumo"].shift(7)\nserie["media_7"] = serie["consumo"].shift(1).rolling(7).mean()',
                     'series["lag_7"] = series["usage"].shift(7)\nseries["mean_7"] = series["usage"].shift(1).rolling(7).mean()')),
        ideia(("O laço das dobras", "The fold loop"), [
            ("O `TimeSeriesSplit` devolve, a cada dobra, as posições de treino e de validação. Em cada uma, treino o modelo e meço o MAE dele e o do ingênuo sazonal, lado a lado.",
             "`TimeSeriesSplit` returns, for each fold, the training and validation positions. In each one, I train the model and measure its MAE and the seasonal naive's, side by side."),
            ("Se o modelo não ganha do ingênuo na maioria das dobras, ele ainda não merece o gerador da estação.", "If the model does not beat the naive in most folds, it does not deserve the station's generator yet.")], quem="tavares",
            trecho=P('for treino_idx, val_idx in TimeSeriesSplit(n_splits=4).split(x):\n    modelo.fit(x.iloc[treino_idx], y.iloc[treino_idx])',
                     'for train_idx, val_idx in TimeSeriesSplit(n_splits=4).split(x):\n    model.fit(x.iloc[train_idx], y.iloc[train_idx])')),
    ], [
        codigo(("Crie o lag de 1 dia e uma média dos 7 dias **anteriores** (sem o próprio dia).", "Create the 1-day lag and a mean of the **previous** 7 days (without the day itself)."),
               '''import numpy as np
import pandas as pd

''' + SERIE + '''
serie["lag_1"] = serie["consumo"].shift(___)
serie["lag_7"] = serie["consumo"].shift(7)
serie["media_7"] = serie["consumo"].___.rolling(7).mean()
print(serie.head(9))

dias = np.arange(len(serie))
plotar(dias, serie["consumo"], tipo="linha", nome="«consumo|usage»")
plotar(dias[7:], serie["media_7"][7:], tipo="linha", tinta="ambar", nome="«média dos 7 anteriores|mean of previous 7»")''',
               '''import numpy as np
import pandas as pd

''' + SERIE + '''
serie["lag_1"] = serie["consumo"].shift(1)
serie["lag_7"] = serie["consumo"].shift(7)
serie["media_7"] = serie["consumo"].shift(1).rolling(7).mean()
print(serie.head(9))

dias = np.arange(len(serie))
plotar(dias, serie["consumo"], tipo="linha", nome="«consumo|usage»")
plotar(dias[7:], serie["media_7"][7:], tipo="linha", tinta="ambar", nome="«média dos 7 anteriores|mean of previous 7»")''',
               [('serie["lag_1"].iloc[1] == serie["consumo"].iloc[0]', "O lag de 1 dia é o consumo de ontem: `shift(1)`.", "The 1-day lag is yesterday's usage: `shift(1)`."),
                ('not _perto(serie["media_7"].iloc[7], serie["consumo"].iloc[1:8].mean(), 0.0001)', "Essa média inclui o próprio dia: o dia ainda não terminou quando a previsão é feita. Empurre um dia antes de tirar a média.", "That mean includes the day itself: the day has not finished when the forecast is made. Push by one day before averaging."),
                ('_perto(serie["media_7"].iloc[7], serie["consumo"].iloc[0:7].mean(), 0.0001)', "A média do dia 7 deveria ser a dos dias 0 a 6: `shift(1).rolling(7).mean()`.", "Day 7's mean should be that of days 0 to 6: `shift(1).rolling(7).mean()`."),
                ('len(_camadas) == 2', "Deixe as duas linhas na prancha.", "Keep both lines on the board.")],
               [("Para olhar só para trás, a coluna precisa andar para baixo ou para cima?", "To look only backwards, should the column move down or up?"),
                ("`shift(1)` dá o valor de ontem; `shift(-1)` daria o de amanhã, que é vazamento.", "`shift(1)` gives yesterday's value; `shift(-1)` would give tomorrow's, which is leakage."),
                ("Para uma média dos 3 dias anteriores: `serie[\"consumo\"].shift(1).rolling(3).mean()`.", "For a mean of the previous 3 days: `series[\"usage\"].shift(1).rolling(3).mean()`.")],
               ("Cada linha agora só carrega passado. Na prancha, a média móvel acompanha a série com um dia de atraso, e não enxerga o fim de semana chegando.", "Each row now carries only the past. On the board, the moving average follows the series one day behind, and does not see the weekend coming."),
               pacotes=["pandas"], pecas=["1", "-1", "shift(1)", "shift(-1)"],
               painel={"eixos": {"x": P("dia", "day"), "y": P("consumo (kWh)", "usage (kWh)")}}),
        codigo(("Valide no tempo: use o `TimeSeriesSplit` e compare, em cada dobra, o MAE do modelo com o do ingênuo sazonal (o `lag_7`).", "Validate over time: use `TimeSeriesSplit` and compare, in each fold, the model's MAE with the seasonal naive's (`lag_7`)."),
               '''import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import KFold, TimeSeriesSplit

''' + SERIE + '''
serie["lag_7"] = serie["consumo"].shift(7)
serie["lag_14"] = serie["consumo"].shift(14)
serie["t"] = np.arange(len(serie))
completa = serie.dropna()
x = completa[["lag_7", "lag_14", "t"]]
y = completa["consumo"]

cortes = ___(n_splits=4)
erros_modelo, erros_ingenuo = [], []
for treino_idx, val_idx in cortes.split(x):
    modelo = LinearRegression().fit(x.iloc[treino_idx], y.iloc[treino_idx])
    erros_modelo.append(mean_absolute_error(y.iloc[val_idx], modelo.predict(x.iloc[val_idx])))
    erros_ingenuo.append(mean_absolute_error(y.iloc[val_idx], x["___"].iloc[val_idx]))

print("modelo:", np.round(erros_modelo, 2), "«média|mean»", round(np.mean(erros_modelo), 2))
print("«ingênuo sazonal|seasonal naive»:", np.round(erros_ingenuo, 2), "«média|mean»", round(np.mean(erros_ingenuo), 2))
plotar([1, 2, 3, 4], erros_modelo, tipo="linha", nome="modelo")
plotar([1, 2, 3, 4], erros_ingenuo, tipo="linha", tinta="ambar", nome="«ingênuo sazonal|seasonal naive»")''',
               '''import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import KFold, TimeSeriesSplit

''' + SERIE + '''
serie["lag_7"] = serie["consumo"].shift(7)
serie["lag_14"] = serie["consumo"].shift(14)
serie["t"] = np.arange(len(serie))
completa = serie.dropna()
x = completa[["lag_7", "lag_14", "t"]]
y = completa["consumo"]

cortes = TimeSeriesSplit(n_splits=4)
erros_modelo, erros_ingenuo = [], []
for treino_idx, val_idx in cortes.split(x):
    modelo = LinearRegression().fit(x.iloc[treino_idx], y.iloc[treino_idx])
    erros_modelo.append(mean_absolute_error(y.iloc[val_idx], modelo.predict(x.iloc[val_idx])))
    erros_ingenuo.append(mean_absolute_error(y.iloc[val_idx], x["lag_7"].iloc[val_idx]))

print("modelo:", np.round(erros_modelo, 2), "«média|mean»", round(np.mean(erros_modelo), 2))
print("«ingênuo sazonal|seasonal naive»:", np.round(erros_ingenuo, 2), "«média|mean»", round(np.mean(erros_ingenuo), 2))
plotar([1, 2, 3, 4], erros_modelo, tipo="linha", nome="modelo")
plotar([1, 2, 3, 4], erros_ingenuo, tipo="linha", tinta="ambar", nome="«ingênuo sazonal|seasonal naive»")''',
               [('isinstance(cortes, TimeSeriesSplit)', "Para série temporal, as dobras precisam andar para a frente: `TimeSeriesSplit(n_splits=4)`.", "For a time series, folds must move forward: `TimeSeriesSplit(n_splits=4)`."),
                ('_perto(np.mean(erros_ingenuo), 2.88, 0.02)', "O ingênuo sazonal prevê o consumo da semana passada: a coluna `\"lag_7\"`.", "Seasonal naive predicts last week's usage: the `\"lag_7\"` column."),
                ('_perto(np.mean(erros_modelo), 2.29, 0.02)', "Não mude o modelo nem os atributos.", "Do not change the model or the features."),
                ('len(_camadas) == 2', "Deixe as duas linhas na prancha.", "Keep both lines on the board.")],
               [("Das duas classes importadas, qual nunca põe o futuro no treino?", "Of the two imported classes, which never puts the future in training?"),
                ("O divisor é `TimeSeriesSplit`. O ingênuo sazonal não aprende nada: a previsão dele é a própria coluna do lag de 7 dias.", "The splitter is `TimeSeriesSplit`. Seasonal naive learns nothing: its prediction is the 7-day lag column itself."),
                ("Para um ciclo diário em dados por hora, o ingênuo sazonal seria `x[\"lag_24\"]`.", "For a daily cycle in hourly data, the seasonal naive would be `x[\"lag_24\"]`.")],
               ("O modelo erra 2.29 kWh contra 2.88 do ingênuo sazonal, e ganha nas 4 dobras. Agora sim dá para levar ao Dr. Tavares.", "The model errs by 2.29 kWh against the seasonal naive's 2.88, and wins in all 4 folds. Now it can go to Dr. Tavares."),
               pacotes=["sklearn"], pecas=["TimeSeriesSplit", "KFold", '"lag_7"', '"lag_14"'],
               painel={"eixos": {"x": P("dobra", "fold"), "y": P("MAE (kWh)", "MAE (kWh)")}}),
        escolha(("Nina trocou a média dos 7 anteriores por `consumo.rolling(7).mean()`, sem o `shift`. O MAE caiu de 2.3 para 1.4 kWh. O que aconteceu?", "Nina swapped the previous-7 mean for `usage.rolling(7).mean()`, without `shift`. The MAE fell from 2.3 to 1.4 kWh. What happened?"), [
            op("A média passou a incluir o próprio dia que se quer prever", "The mean now includes the very day being predicted", "Isso. Um sétimo da resposta entrou no atributo: vazamento.", "Yes. A seventh of the answer went into the feature: leakage.", True),
            op("A janela ficou mais longa e por isso captura melhor o padrão da semana", "The window got longer and therefore captures the weekly pattern better", "A janela continua com 7 dias. O que mudou foi quais dias entram nela.", "The window still has 7 days. What changed is which days go in."),
            op("O modelo ficou mais simples, e modelos simples generalizam melhor", "The model got simpler, and simple models generalise better", "O modelo é o mesmo. A queda veio de um atributo que espia a resposta.", "The model is the same. The drop came from a feature that peeks at the answer."),
            op("Foi sorte de uma dobra só, e com mais dobras o erro voltaria a 2.3", "It was luck in one fold, and with more folds the error would go back to 2.3", "Não é sorte: em toda dobra o atributo carrega o valor do próprio dia.", "It is not luck: in every fold the feature carries the day's own value.")],
            [("No dia 10, `rolling(7)` usa quais dias?", "On day 10, which days does `rolling(7)` use?"),
             ("`rolling(7)` termina no dia atual. Sem `shift(1)`, o alvo entra no atributo.", "`rolling(7)` ends at the current day. Without `shift(1)`, the target goes into the feature."),
             ("Prever a nota final de um aluno usando a média que já inclui a nota final.", "Predicting a student's final grade using an average that already includes the final grade.")],
            ("Melhora grande demais depois de mudar um atributo pede desconfiança: confira se ele usa só o passado.", "A suspiciously large improvement after changing a feature calls for doubt: check that it uses only the past.")),
    ], ("`shift(k)` cria lags; `shift(1).rolling(7).mean()` faz a média só do passado. Valide com `TimeSeriesSplit` e compare sempre com o ingênuo sazonal.", "`shift(k)` creates lags; `shift(1).rolling(7).mean()` averages only the past. Validate with `TimeSeriesSplit` and always compare with the seasonal naive.")),
]

DESAFIO = licao(("A próxima semana", "Next week"), 9, [
    ideia(("O diesel de domingo", "Sunday's diesel"), [
        ("Domingo à noite eu encomendo o diesel do gerador para a semana inteira. Quero a previsão dos 7 dias, feita só com o que se sabe no domingo, e o ingênuo sazonal ao lado.",
         "On Sunday night I order the generator's diesel for the whole week. I want the 7-day forecast, made only with what is known on Sunday, with the seasonal naive beside it."),
        ("Para conferir, a última semana da série fica de fora: treine em tudo antes dela e preveja os 7 dias como se fosse domingo.",
         "To check, the last week of the series is held out: train on everything before it and forecast the 7 days as if it were Sunday.")], quem="tavares"),
], [
    banca(("Domingo à noite, prevendo de segunda a domingo: quais atributos estão disponíveis para **todos** os 7 dias?", "Sunday night, forecasting Monday to Sunday: which features are available for **all** 7 days?"),
          {"tipo": "classificar", "categorias": [{"id": "sim", "texto": P("Disponível", "Available")}, {"id": "nao", "texto": P("Não disponível", "Not available")}], "itens": [
              {"texto": P("`lag_7`: o mesmo dia da semana passada", "`lag_7`: the same weekday last week"), "certa": "sim", "fb": P("Para qualquer dia da semana que vem, ele já aconteceu.", "For any day next week, it has already happened.")},
              {"texto": P("`lag_14`: o mesmo dia de duas semanas atrás", "`lag_14`: the same weekday two weeks ago"), "certa": "sim", "fb": P("Mais antigo ainda, então disponível.", "Even older, so available.")},
              {"texto": P("`t`: o número do dia, para a tendência", "`t`: the day number, for the trend"), "certa": "sim", "fb": P("O calendário é conhecido de antemão.", "The calendar is known in advance.")},
              {"texto": P("`lag_1`: o consumo do dia anterior", "`lag_1`: the previous day's usage"), "certa": "nao", "fb": P("Para a terça em diante, o dia anterior ainda não aconteceu no domingo.", "From Tuesday on, the previous day has not happened yet on Sunday.")},
              {"texto": P("A temperatura medida em cada dia da semana que vem", "The temperature measured on each day next week"), "certa": "nao", "fb": P("Medição do futuro. No domingo, só existe a previsão do tempo.", "A measurement from the future. On Sunday, only the weather forecast exists.")}]},
          [("Para a sexta que vem, esse valor já existe no domingo à noite?", "For next Friday, does this value already exist on Sunday night?"),
           ("Com horizonte de até 7 dias, só lags de 7 ou mais, e o que é conhecido de antemão (calendário).", "With a horizon up to 7 days, only lags of 7 or more, plus what is known in advance (calendar)."),
           ("Prevendo as vendas do mês que vem, vale a venda do mesmo mês do ano passado; a venda da semana que vem, não.", "Forecasting next month's sales, the same month last year is fine; next week's sales are not.")],
          ("Para prever a semana inteira de uma vez, use lags de pelo menos 7 dias e o que o calendário já sabe.", "To forecast the whole week at once, use lags of at least 7 days and what the calendar already knows.")),
    codigo(("Monte a previsão de domingo: lags de 7 e 14 dias, treino com tudo **menos a última semana**, e MAE do modelo contra o ingênuo sazonal nessa semana.",
            "Build Sunday's forecast: 7- and 14-day lags, training on everything **except the last week**, and the model's MAE against the seasonal naive on that week."),
           '''import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

''' + SERIE + '''
serie["lag_7"] = serie["consumo"].shift(___)
serie["lag_14"] = serie["consumo"].shift(14)
serie["t"] = np.arange(len(serie))
completa = serie.dropna()

treino = completa.iloc[___]  # tudo antes da última semana || everything before the last week
teste = completa.iloc[-7:]   # a semana a prever || the week to forecast
atributos = ["lag_7", "lag_14", "t"]
modelo = LinearRegression().fit(treino[atributos], treino["consumo"])
previsao = modelo.predict(teste[atributos])

mae_modelo = mean_absolute_error(teste["consumo"], previsao)
mae_ingenuo = mean_absolute_error(teste["consumo"], teste["lag_7"])
print("«MAE do modelo|model MAE»:", round(mae_modelo, 2), "| «MAE do ingênuo sazonal|seasonal naive MAE»:", round(mae_ingenuo, 2))
plotar(serie["t"][-28:], serie["consumo"][-28:], tipo="linha", tinta="cinza", nome="«consumo real|actual usage»")
plotar(teste["t"], previsao, tipo="linha", nome="«previsão|forecast»")
plotar(teste["t"], teste["lag_7"], tipo="linha", tinta="ambar", nome="«ingênuo sazonal|seasonal naive»")''',
           '''import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

''' + SERIE + '''
serie["lag_7"] = serie["consumo"].shift(7)
serie["lag_14"] = serie["consumo"].shift(14)
serie["t"] = np.arange(len(serie))
completa = serie.dropna()

treino = completa.iloc[:-7]  # tudo antes da última semana || everything before the last week
teste = completa.iloc[-7:]   # a semana a prever || the week to forecast
atributos = ["lag_7", "lag_14", "t"]
modelo = LinearRegression().fit(treino[atributos], treino["consumo"])
previsao = modelo.predict(teste[atributos])

mae_modelo = mean_absolute_error(teste["consumo"], previsao)
mae_ingenuo = mean_absolute_error(teste["consumo"], teste["lag_7"])
print("«MAE do modelo|model MAE»:", round(mae_modelo, 2), "| «MAE do ingênuo sazonal|seasonal naive MAE»:", round(mae_ingenuo, 2))
plotar(serie["t"][-28:], serie["consumo"][-28:], tipo="linha", tinta="cinza", nome="«consumo real|actual usage»")
plotar(teste["t"], previsao, tipo="linha", nome="«previsão|forecast»")
plotar(teste["t"], teste["lag_7"], tipo="linha", tinta="ambar", nome="«ingênuo sazonal|seasonal naive»")''',
           [('serie["lag_7"].iloc[10] == serie["consumo"].iloc[3]', "O lag da semana passada é `shift(7)`: no domingo, é o dia mais recente que existe para todos os 7 dias.", "Last week's lag is `shift(7)`: on Sunday, it is the most recent day that exists for all 7 days."),
            ('len(teste) == 7 and len(treino) == len(completa) - 7', "O treino é tudo menos os 7 últimos dias: `completa.iloc[:-7]`.", "Training is everything except the last 7 days: `full.iloc[:-7]`."),
            ('treino["t"].max() < teste["t"].min()', "Todo dia de treino precisa vir antes da semana prevista.", "Every training day must come before the forecast week."),
            ('_perto(mae_modelo, 2.49, 0.02) and _perto(mae_ingenuo, 2.90, 0.02)', "O MAE do modelo deveria dar 2.49 e o do ingênuo, 2.90. Não mude o resto.", "The model's MAE should be 2.49 and the naive's 2.90. Do not change the rest."),
            ('len(_camadas) == 3', "Deixe as três linhas na prancha.", "Keep the three lines on the board.")],
           [("Qual lag existe no domingo para a sexta que vem? E como pegar todas as linhas menos as 7 últimas?", "Which lag exists on Sunday for next Friday? And how do you take every row except the last 7?"),
            ("O lag é `shift(7)`. Fatiar até 7 linhas antes do fim: `iloc[:-7]`.", "The lag is `shift(7)`. Slicing up to 7 rows before the end: `iloc[:-7]`."),
            ("Para deixar o último mês de fora numa série diária: `iloc[:-30]` no treino e `iloc[-30:]` no teste.", "To hold out the last month in a daily series: `iloc[:-30]` for training and `iloc[-30:]` for testing.")],
           ("MAE de 2.49 kWh contra 2.90 do ingênuo sazonal, sem nenhum dia do futuro no treino. Na prancha, a previsão acompanha a queda do fim de semana.", "MAE of 2.49 kWh against the seasonal naive's 2.90, with no future day in training. On the board, the forecast follows the weekend drop."),
           pacotes=["sklearn"], pecas=["7", "1", ":-7", "-7:"],
           painel={"eixos": {"x": P("dia", "day"), "y": P("consumo (kWh)", "usage (kWh)")}}),
    escolha(("O método passou na semana de conferência. E para o próximo domingo, de verdade?", "The method passed on the check week. What about next Sunday, for real?"), [
        op("Retreinar com todas as semanas, inclusive a de conferência, e prever a próxima", "Retrain on every week, including the check week, then forecast the next", "Isso: o método foi validado; agora ele aprende com tudo o que já aconteceu, que continua sendo passado.", "Yes: the method was validated; now it learns from everything that has happened, which is still the past.", True),
        op("Usar o modelo já treinado sem a última semana, para não contaminar o resultado", "Use the model already trained without the last week, so as not to taint the result", "A semana de conferência já é passado. Deixar de usá-la só joga informação fora.", "The check week is already the past. Leaving it out only throws information away."),
        op("Embaralhar todas as semanas e treinar de novo, agora que o método está validado", "Shuffle all the weeks and train again, now that the method is validated", "Embaralhar não muda o ajuste final, mas é o hábito errado, e os lags dependem da ordem.", "Shuffling does not change the final fit, but it is the wrong habit, and lags depend on order."),
        op("Trocar para o ingênuo sazonal, que é mais simples e quase tão bom quanto o modelo", "Switch to the seasonal naive, which is simpler and nearly as good as the model", "O modelo ganhou em todas as dobras e na conferência. Simplicidade conta, mas aqui ele vale a pena.", "The model won in every fold and on the check. Simplicity counts, but here it is worth it.")],
        [("A semana de conferência é passado ou futuro para o próximo domingo?", "Is the check week the past or the future for next Sunday?"),
         ("Validar decide o método. Para usar, retreine o mesmo método com todo o passado disponível.", "Validation decides the method. To use it, retrain the same method on all the past available."),
         ("Depois de testar a receita num bolo pequeno, você faz o bolo grande com todos os ingredientes que tem.", "After testing the recipe on a small cake, you bake the big cake with all the ingredients you have.")],
        ("Validação no tempo escolhe e confere o método; na hora de prever de verdade, ele treina com todo o passado, sem nunca usar o futuro.", "Time-based validation chooses and checks the method; when forecasting for real, it trains on all the past, never using the future.")),
], ("Previsão honesta: lags que existem no momento da previsão, validação que anda para a frente e o ingênuo sazonal ao lado.", "An honest forecast: lags that exist at forecast time, validation that moves forward and the seasonal naive beside it."))
DESAFIO["entrega"] = P("Todo domingo a estação prevê a semana com lags de 7 e 14 dias e mostra o ingênuo sazonal ao lado. O diesel chega na medida certa.",
                       "Every Sunday the station forecasts the week with 7- and 14-day lags and shows the seasonal naive beside it. The diesel arrives in the right amount.")
