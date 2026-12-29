"""a11 · Lags e backtest: prever amanhã só com o passado, dia a dia."""
from .pecas import SK, P, escolha, escreva, ex, glossario, ideia, missao, numero, op

glossario({"criar_lags": "make_lags", "erro_semana_passada": "last_week_error", "backtest": "backtest", "lag": "lag", "lags": "lags", "inicio": "start",
           "passado": "past", "tabela_lags": "lag_table", "futuro": "future", "hoje": "today", "amanha": "tomorrow", "visitas": "visits", "semana_": "week_"})

_SERIE = '''import numpy as np
import pandas as pd
gerador = np.random.default_rng(6)
dias = pd.date_range("2026-01-05", periods=140, freq="D")
semana_ = np.array([30, 32, 31, 33, 38, 55, 60])          # sábado e domingo cheios || busy weekends
visitas = pd.Series(semana_[dias.dayofweek] + 0.08 * np.arange(140) + gerador.normal(0, 3, 140), index=dias).round(1)'''

_S1 = '''def criar_lags(serie, lags):
    tabela_lags = pd.DataFrame({f"lag_{k}": serie.shift(k) for k in range(1, lags + 1)})
    return tabela_lags.dropna()

''' + _SERIE + '''
print(criar_lags(visitas, 3).head())'''

_S2 = '''def erro_semana_passada(serie):
    erro = (serie - serie.shift(7)).abs()
    return float(erro.dropna().mean())

''' + _SERIE + '''
print("«repetir a semana passada erra, em média,|repeating last week is off, on average, by»", round(erro_semana_passada(visitas), 2), "«visitas|visits»")'''

_S3 = '''from sklearn.linear_model import LinearRegression

def backtest(serie, inicio):
    tabela_lags = criar_lags(serie, 14)
    alvo = serie.loc[tabela_lags.index]
    erros = []
    for t in range(inicio, len(serie)):
        dia = serie.index[t]
        passado = tabela_lags.index < dia
        modelo = LinearRegression().fit(tabela_lags[passado], alvo[passado])
        previsao = modelo.predict(tabela_lags.loc[[dia]])[0]
        erros.append(abs(serie.iloc[t] - previsao))
    return float(np.mean(erros))

''' + _SERIE + '''
print("«modelo com 14 lags:|model with 14 lags:»", round(backtest(visitas, 98), 2))
print("«semana passada:   |last week:        »", round(erro_semana_passada(visitas.iloc[91:]), 2))'''

_PROVA = '''import numpy as _np, pandas as _pd
def _serie(s, n=100, pico=25):
    g = _np.random.default_rng(s)
    d = _pd.date_range("2025-03-03", periods=n, freq="D")
    w = _np.array([20, 21, 20, 22, 26, 20 + pico, 22 + pico])
    return _pd.Series(w[d.dayofweek] + 0.05 * _np.arange(n) + g.normal(0, 2, n), index=d)
def _tab(d):
    return {c: [round(float(v), 9) for v in d[c]] for c in d.columns} | {"_i": [str(i) for i in d.index]}
'''

MISSAO = missao(("Lags e backtest dia a dia", "Lags and a day-by-day backtest"), 40, "16",
    ("Prever as visitas ao mirante da estação só com o passado: montar as colunas de lag, bater a regra “repete a semana passada” e fazer o backtest dia a dia, sem espiar o futuro.", "Forecast visits to the station's lookout using only the past: build lag columns, beat the “repeat last week” rule and run a day-by-day backtest, without peeking at the future."), [
    ideia(("Quantos vêm amanhã?", "How many come tomorrow?"), [
        ("O mirante da estação recebe visitas todo dia, com fim de semana cheio e um crescimento lento. A estação quer saber, na véspera, quantos guias escalar. No Mundo 16 você viu a regra de ouro: **o futuro não entra no treino**.", "The station's lookout gets visits every day, with busy weekends and slow growth. The station wants to know, the day before, how many guides to roster. In World 16 you saw the golden rule: **the future stays out of training**."),
        ("Um modelo comum não sabe o que é “ontem”. Os **lags** viram o passado em colunas: `lag_1` é o valor de ontem, `lag_7` o do mesmo dia da semana passada. Cada linha só usa o que já tinha acontecido naquele dia.", "An ordinary model does not know what “yesterday” is. **Lags** turn the past into columns: `lag_1` is yesterday's value, `lag_7` the value from the same weekday last week. Each row only uses what had already happened on that day.")], quem="nina"),
    ex(("O shift faz o lag", "shift makes the lag"), [
        ("`serie.shift(1)` empurra tudo um dia para frente: na linha de terça fica o valor de segunda. As primeiras linhas ficam sem passado (`NaN`) e saem da tabela.", "`series.shift(1)` pushes everything one day forward: Tuesday's row gets Monday's value. The first rows have no past (`NaN`) and leave the table."),
        ("Antes de qualquer modelo, a régua: **repetir a semana passada** (`shift(7)`). Se o modelo não bate essa regra, ele não vale o trabalho.", "Before any model, the yardstick: **repeat last week** (`shift(7)`). If the model does not beat that rule, it is not worth the trouble.")],
        '''ontem = visitas.shift(1)
print(pd.DataFrame({"visitas": visitas, "lag_1": ontem}).head(3))
#             visitas  lag_1
# 2026-01-05     33.2    NaN
# 2026-01-06     37.4   33.2
# 2026-01-07     23.5   37.4''', quem="tavares",
        termo=(("Lag", "Lag"), ("O valor da própria série k passos atrás, usado como coluna para prever o valor de agora. lag_1 é ontem; lag_7, o mesmo dia da semana anterior.", "The series' own value k steps back, used as a column to predict the current value. lag_1 is yesterday; lag_7, the same weekday last week."))),
    ideia(("O backtest anda com o calendário", "The backtest walks with the calendar"), [
        ("Para medir o modelo como ele vai ser usado, ande dia a dia: para prever o dia `t`, treine **só com as linhas anteriores a `t`**, preveja `t`, guarde o erro e passe para `t + 1`. É o **backtest** com janela crescente.", "To measure the model as it will be used, walk day by day: to forecast day `t`, train **only on rows before `t`**, forecast `t`, keep the error and move to `t + 1`. That is the **backtest** with an expanding window."),
        ("Embaralhar os dias e fazer validação cruzada comum deixa o modelo treinar com quinta para prever quarta. O número sai bonito e mente.", "Shuffling the days and doing ordinary cross-validation lets the model train on Thursday to forecast Wednesday. The number comes out pretty and lies.")], quem="tavares"),
], [
    escolha(("Por que a validação cruzada comum, com os dias embaralhados, engana numa série de visitas?", "Why does ordinary cross-validation, with the days shuffled, mislead on a visits series?"), [
        op("O modelo treina com dias depois do dia que ele prevê, e o futuro vaza para dentro do treino", "The model trains on days after the one it forecasts, and the future leaks into training", "Na véspera ninguém conhece o dia seguinte. A validação precisa respeitar o calendário.", "The day before, nobody knows the next day. Validation must respect the calendar.", True),
        op("A validação cruzada não funciona com números decimais, como as visitas médias", "Cross-validation does not work with decimal numbers, like the average visits", "Ela funciona com qualquer número. O problema é a ordem dos dias.", "It works with any number. The problem is the order of the days."),
        op("Com os dias embaralhados o modelo erra mais do que erraria no uso, então a nota fica pessimista demais", "With the days shuffled the model errs more than it would in real use, so the score turns out too pessimistic", "É o contrário: ela fica otimista, porque o modelo viu vizinhos do futuro.", "The opposite: it turns out optimistic, because the model saw future neighbours."),
        op("Séries de tempo precisam ter sempre o mesmo número de dias em cada dobra", "Time series must always have the same number of days in every fold", "O tamanho das dobras não é o problema; a direção do tempo é.", "Fold size is not the problem; the direction of time is.")],
        [("Na véspera, o que você já sabe?", "The day before, what do you already know?"), ("Treinar com quinta para prever quarta usa algo que ainda não existia.", "Training on Thursday to forecast Wednesday uses something that did not exist yet."), ("Apostar no jogo de ontem já sabendo o placar.", "Betting on yesterday's match while already knowing the score.")],
        ("Em série de tempo, a validação anda para frente: treino no passado, teste no futuro.", "In a time series, validation moves forward: train on the past, test on the future.")),
    escreva("criar_lags", ("Escreva `criar_lags(serie, lags)`: devolva uma tabela com as colunas **`lag_1` até `lag_{lags}`** (o valor 1, 2... dias antes), com o mesmo índice de datas, **sem as primeiras linhas que ficaram sem passado**.", "Write `make_lags(series, lags)`: return a table with the columns **`lag_1` to `lag_{lags}`** (the value 1, 2... days before), with the same date index, **without the first rows left with no past**."),
        '''def criar_lags(serie, lags):
    pass

''' + _SERIE + '''
print(criar_lags(visitas, 3))''', _S1,
        [('list(criar_lags(_s, 3).columns) == ["lag_1", "lag_2", "lag_3"]', "As colunas se chamam `lag_1`, `lag_2`... nessa ordem.", "The columns are named `lag_1`, `lag_2`... in that order."),
         ('_igual(_tab(criar_lags(_s, 3)), _tab(_ref(_s, 3)))', "`lag_k` na linha de um dia é o valor de k dias antes: `serie.shift(k)`. Tire as linhas com `NaN` no fim (`dropna`).", "`lag_k` on a day's row is the value from k days before: `series.shift(k)`. Drop the rows with `NaN` at the end (`dropna`)."),
         ('_igual(_tab(criar_lags(_s2, 7)), _tab(_ref(_s2, 7)))', "Com outra série e 7 lags algo mudou. Use a série e o número de lags recebidos.", "With another series and 7 lags something changed. Use the series and the number of lags you received.")],
        [("Para trás ou para frente: que sinal vai no `shift`?", "Backwards or forwards: what sign goes in `shift`?"), ("`pd.DataFrame({f'lag_{k}': serie.shift(k) for k in range(1, lags + 1)}).dropna()`.", "`pd.DataFrame({f'lag_{k}': series.shift(k) for k in range(1, lags + 1)}).dropna()`."), ("`shift(-1)` traria o valor de amanhã para hoje: é vazamento.", "`shift(-1)` would bring tomorrow's value to today: that is leakage.")],
        ("Com 3 lags, a primeira linha útil é a do quarto dia. Cada linha conta só o que já tinha acontecido.", "With 3 lags, the first usable row is the fourth day's. Each row tells only what had already happened."),
        provas=_PROVA + '''def _ref(s, k):
    return _pd.DataFrame({f"lag_{i}": s.shift(i) for i in range(1, k + 1)}).dropna()
_s, _s2 = _serie(1, 30), _serie(2, 60)''',
        erradas=[([("serie.shift(k)", "serie.shift(-k)")], 2), ([("return tabela_lags.dropna()", "return tabela_lags")], 2), ([("range(1, lags + 1)", "range(lags)")], 1)],
        outras=['''import pandas as pd
def criar_lags(serie, lags):
    t = pd.concat([serie.shift(k).rename(f"lag_{k}") for k in range(1, lags + 1)], axis=1)
    return t.iloc[lags:]'''], pacotes=("pandas",)),
    escreva("erro_semana_passada", ("Escreva `erro_semana_passada(serie)`: o **erro absoluto médio** de prever cada dia com o valor de **7 dias antes**, contando só os dias que têm uma semana anterior.", "Write `last_week_error(series)`: the **mean absolute error** of forecasting each day with the value from **7 days before**, counting only the days that have a previous week."),
        '''def erro_semana_passada(serie):
    pass

''' + _SERIE + '''
resultado = erro_semana_passada(visitas)
if resultado is not None:
    print("«repetir a semana passada erra, em média,|repeating last week is off, on average, by»", round(resultado, 2), "«visitas|visits»")''', _S2,
        [('_confere(erro_semana_passada, [_pd.Series([1.0, 2, 3, 4, 5, 6, 7, 3, 2])], _ref)', "Exemplo pequeno: o 8º valor (3) é comparado com o 1º (1) e o 9º (2) com o 2º (2). Média dos erros absolutos: 1.", "Small example: the 8th value (3) is compared with the 1st (1) and the 9th (2) with the 2nd (2). Mean of the absolute errors: 1."),
         ('_confere(erro_semana_passada, [_serie(3, 50), _serie(4, 21)], _ref)', "Use `serie.shift(7)`, o erro **absoluto** e só os dias com semana anterior (`dropna`).", "Use `series.shift(7)`, the **absolute** error and only the days with a previous week (`dropna`).")],
        [("Que dia serve de previsão para cada dia?", "Which day serves as the forecast for each day?"), ("`(serie - serie.shift(7)).abs().dropna().mean()`.", "`(series - series.shift(7)).abs().dropna().mean()`."), ("`fillna(0)` em vez de `dropna` inventaria erros enormes na primeira semana.", "`fillna(0)` instead of `dropna` would invent huge errors in the first week.")],
        ("Uma regra de uma linha que já pega o fim de semana cheio. É ela que o modelo precisa bater.", "A one-line rule that already captures the busy weekend. That is what the model has to beat."),
        provas=_PROVA + '''def _ref(s):
    return float((s - s.shift(7)).abs().dropna().mean())''',
        erradas=[([("serie.shift(7)", "serie.shift(1)")], 1), ([("erro.dropna().mean()", "erro.fillna(0).mean()")], 1)],
        outras=['''import numpy as np
def erro_semana_passada(serie):
    v = serie.to_numpy()
    return float(np.mean(np.abs(v[7:] - v[:-7])))'''], pacotes=("pandas",)),
    escreva("backtest", ("Sem ajuda. Escreva `backtest(serie, inicio)`: para cada posição `t` de `inicio` até o fim, treine uma `LinearRegression` nas colunas de **14 lags** **só com as linhas de datas anteriores à de `t`**, preveja o dia `t` e guarde o erro absoluto. Devolva a **média dos erros**. A sua `criar_lags` já está carregada.", "No help this time. Write `backtest(series, start)`: for each position `t` from `start` to the end, train a `LinearRegression` on the **14 lag columns** **using only rows dated before `t`**, forecast day `t` and keep the absolute error. Return the **mean of the errors**. Your `make_lags` is already loaded."),
        '''from sklearn.linear_model import LinearRegression

def backtest(serie, inicio):
    pass

''' + _SERIE + '''
resultado = backtest(visitas, 98)
if resultado is not None:
    print("«modelo com 14 lags:|model with 14 lags:»", round(resultado, 2))
    print("«semana passada:   |last week:        »", round(erro_semana_passada(visitas.iloc[91:]), 2))''', _S3,
        [('_np.ndim(backtest(_s, 60)) == 0', "Devolva um número: a média dos erros absolutos.", "Return a number: the mean of the absolute errors."),
         ('_confere(backtest, [(_s, 60)], _ref, 1e-6)', "O erro não bate. Em cada dia `t`, treine só com linhas de datas **anteriores** a `serie.index[t]` e preveja a linha de `t` (que já tem os 14 lags dela).", "The error does not match. On each day `t`, train only on rows dated **before** `series.index[t]` and forecast `t`'s row (which already holds its 14 lags)."),
         ('_confere(backtest, [(_s2, 40)], _ref, 1e-6)', "Com outra série e outro início algo mudou. Use os valores recebidos.", "With another series and another start something changed. Use the values you received.")],
        [("O que o modelo pode ver para prever o dia `t`?", "What may the model see to forecast day `t`?"), ("`tabela_lags = criar_lags(serie, 14)`, `alvo = serie.loc[tabela_lags.index]` e, a cada `t`, a máscara `tabela_lags.index < serie.index[t]`.", "`lag_table = make_lags(series, 14)`, `target = series.loc[lag_table.index]` and, for each `t`, the mask `lag_table.index < series.index[t]`."), ("`tabela_lags.loc[[dia]]`, com dois colchetes, mantém a linha como tabela para o `predict`.", "`lag_table.loc[[day]]`, with double brackets, keeps the row as a table for `predict`.")],
        ("Com 14 lags (as duas semanas anteriores) o modelo erra uns 20% menos que repetir a semana passada, e o número é honesto: cada previsão só viu o passado, como na vida real.", "With 14 lags (the two previous weeks) the model errs about 20% less than repeating last week, and the number is honest: each forecast saw only the past, as in real life."),
        provas=_PROVA + '''from sklearn.linear_model import LinearRegression as _LR
def _ref(s, ini):
    L = _pd.DataFrame({f"lag_{k}": s.shift(k) for k in range(1, 15)}).dropna()
    a, e = s.loc[L.index], []
    for t in range(ini, len(s)):
        p = L.index < s.index[t]
        e.append(abs(s.iloc[t] - _LR().fit(L[p], a[p]).predict(L.loc[[s.index[t]]])[0]))
    return float(_np.mean(e))
_s, _s2 = _serie(5, 80), _serie(6, 60, 10)''',
        erradas=[([("passado = tabela_lags.index < dia", "passado = tabela_lags.index <= dia")], 2), ([("passado = tabela_lags.index < dia", "passado = tabela_lags.index != dia")], 2)],
        outras=['''from sklearn.linear_model import LinearRegression
def backtest(serie, inicio):
    L = criar_lags(serie, 14)
    erros = []
    for t in range(inicio, len(serie)):
        treino = L[L.index < serie.index[t]]
        m = LinearRegression().fit(treino.values, serie[treino.index].values)
        erros.append(abs(m.predict(L.loc[serie.index[t]].values.reshape(1, -1))[0] - serie.iloc[t]))
    return sum(erros) / len(erros)'''], pacotes=SK, junta=["a11.2", "a11.3"]),
], ("**Lags** (`shift(k)`) viram o passado em colunas; nunca `shift` negativo. A régua é **repetir a semana passada**. O **backtest** anda com o calendário: para cada dia, treine só com os dias anteriores, preveja e guarde o erro.", "**Lags** (`shift(k)`) turn the past into columns; never a negative `shift`. The yardstick is **repeating last week**. The **backtest** walks with the calendar: for each day, train only on earlier days, forecast and keep the error."), quem="nina")
