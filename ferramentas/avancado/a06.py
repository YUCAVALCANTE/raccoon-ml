"""a06 · limpar(df): a planilha suja do campo, do texto ao número, com regras escritas."""
from .pecas import P, arq, csv, escolha, escreva, ex, glossario, ideia, missao, op

glossario({"coletas": "samplings", "para_numero": "to_number", "padronizar_ponto": "tidy_point", "limpar": "clean", "serie": "series", "digitos": "digits",
           "bruto": "raw", "limpo": "clean_df", "faixas": "ranges", "minimo": "low", "maximo": "high", "repetidas": "repeated"})

_LINHAS = [["F001", "2026-03-02", "P07", '"12,5"', "28.1"], ["F002", "2026-03-02", " p7", "13.0", '"27,9"'], ["F003", "2026-03-02", "P12", "n/d", "28.4"],
           ["F004", "2026-03-03", "P12 ", "999", "28.0"], ["F002", "2026-03-02", " p7", "13.0", '"27,9"'], ["F005", "2026-03-03", "p3", '"14,2"', "82.4"],
           ["F006", "2026-03-03", "P03", "-1", "27.5"], ["F007", "2026-03-04", "P07", "", "29.0"], ["F008", "2026-03-04", "P12", " 15.1 ", "28.8"]]
_ARQ = arq(coletas=csv(["ficha", "dia", "ponto", "salinidade", "temperatura"], _LINHAS))
_LER = '''import pandas as pd
bruto = pd.read_csv("coletas.csv", dtype=str, keep_default_na=False)'''

_S1 = '''def para_numero(serie):
    return pd.to_numeric(serie.astype(str).str.strip().str.replace(",", "."), errors="coerce")

''' + _LER + '''
print(para_numero(bruto["salinidade"]).tolist())'''

_S2 = '''def padronizar_ponto(serie):
    digitos = serie.astype(str).str.extract(r"(\\d+)")[0]
    return "P" + digitos.str.zfill(2)

''' + _LER + '''
print(padronizar_ponto(bruto["ponto"]).tolist())'''

_S3 = '''def limpar(df):
    df = df.drop_duplicates(subset="ficha").copy()
    df["ponto"] = padronizar_ponto(df["ponto"])
    faixas = {"salinidade": (0, 45), "temperatura": (10, 40)}
    for coluna, (minimo, maximo) in faixas.items():
        valores = para_numero(df[coluna])
        df[coluna] = valores.where(valores.between(minimo, maximo))
    return df.reset_index(drop=True)

''' + _LER + '''
limpo = limpar(bruto)
print(limpo)
print(limpo.isna().sum().to_dict())'''

_PROVA = '''import pandas as _pd, numpy as _np
def _tab(d):
    return {c: [None if (isinstance(v, float) and v != v) else v for v in d[c].tolist()] for c in d.columns}
def _mesma(a, b):
    return isinstance(a, _pd.DataFrame) and list(a.columns) == list(b.columns) and list(a.index) == list(b.index) and _igual(_tab(a), _tab(b), 1e-9)
'''

MISSAO = missao(("Limpar a planilha suja com pandas", "Cleaning the messy spreadsheet with pandas"), 35, "02",
    ("Escrever limpar(df) para a planilha que veio do campo: vírgula decimal, n/d, 999, pontos escritos de cinco jeitos e linhas repetidas, sempre com uma regra escrita.", "Write clean(df) for the spreadsheet that came from the field: decimal commas, n/d, 999, points written five ways and repeated rows, always with a written rule."), [
    ideia(("A planilha do barco", "The boat's spreadsheet"), [
        ("Três pessoas anotaram as coletas da semana, cada uma do seu jeito: `12,5` e `13.0`, `n/d` e vazio, `P07`, ` p7` e `P7 `. O aparelho grava `999` quando falha, e alguém digitou a temperatura em Fahrenheit. Uma linha foi colada duas vezes.", "Three people logged the week's samples, each their own way: `12,5` and `13.0`, `n/d` and blank, `P07`, ` p7` and `P7 `. The device writes `999` when it fails, and someone typed the temperature in Fahrenheit. One row was pasted twice."),
        ("No Mundo 02 você aprendeu a desconfiar dos dados. Aqui você escreve a **função** que limpa, para que a semana que vem passe pelas **mesmas regras**, e não por um conserto feito à mão.", "In World 02 you learned to distrust the data. Here you write the **function** that cleans, so next week goes through the **same rules**, not through a fix made by hand.")], quem="nina"),
    ex(("Ler tudo como texto primeiro", "Read everything as text first"), [
        ("Se o pandas adivinhar os tipos, `12,5` vira texto, `999` vira número de verdade, `n/d` deixa a coluna inteira como texto e a célula vazia vira `NaN` sem aviso. Leia com `dtype=str` e decida você cada conversão. `errors=\"coerce\"` transforma o que não é número em `NaN`, em vez de parar.", "If pandas guesses the types, `12,5` becomes text, `999` becomes a real number, `n/d` leaves the whole column as text and the empty cell becomes `NaN` without warning. Read with `dtype=str` and decide each conversion yourself. `errors=\"coerce\"` turns whatever is not a number into `NaN`, instead of stopping."),
        ("`999` é um **código de falha**, não uma salinidade. Trocar por `NaN` é dizer a verdade: não sabemos. Trocar pela média seria inventar um valor que ninguém mediu.", "`999` is a **failure code**, not a salinity. Replacing it with `NaN` tells the truth: we do not know. Replacing it with the mean would invent a value nobody measured.")],
        '''import pandas as pd

bruto = pd.read_csv("coletas.csv", dtype=str, keep_default_na=False)
texto = bruto["temperatura"].str.strip().str.replace(",", ".")
temperatura = pd.to_numeric(texto, errors="coerce")
print(temperatura.tolist())
# [28.1, 27.9, 28.4, 28.0, 27.9, 82.4, 27.5, 29.0, 28.8]
temperatura = temperatura.where(temperatura.between(10, 40))   # 82,4 °F não é água do mangue || 82.4 °F is not mangrove water''', quem="tavares"),
], [
    escolha(("A salinidade de uma coleta veio `999`, o código de falha do aparelho. O que a limpeza deve fazer com ela?", "One sample's salinity came in as `999`, the device's failure code. What should cleaning do with it?"), [
        op("Virar NaN: o valor não foi medido, e a falta fica visível para quem usar os dados", "Turn it into NaN: the value was not measured, and the gap stays visible to whoever uses the data", "O modelo e o relatório decidem depois como lidar com a falta, sabendo que ela existe.", "The model and the report decide later how to handle the gap, knowing it exists.", True),
        op("Trocar pela média das outras salinidades, para a coluna continuar completa", "Replace it with the mean of the other salinities, so the column stays complete", "Isso inventa uma medição e esconde a falha. Imputar, se for o caso, é dentro do pipeline.", "That invents a measurement and hides the failure. Imputing, if needed, happens inside the pipeline."),
        op("Apagar a linha inteira, junto com a temperatura e o ponto daquela coleta", "Delete the whole row, along with that sample's temperature and point", "A temperatura daquela coleta estava boa. Perder a linha toda joga fora informação.", "That sample's temperature was fine. Losing the whole row throws information away."),
        op("Deixar 999 como está: o modelo de árvore aprende sozinho que é um valor estranho e separa", "Leave 999 as it is: a tree model learns on its own that it is an odd value and keeps it apart from the rest", "A média, o gráfico e qualquer modelo linear vão tratar 999 como salinidade real.", "The mean, the chart and any linear model will treat 999 as a real salinity.")],
        [("999 é uma salinidade ou um recado do aparelho?", "Is 999 a salinity or a message from the device?"), ("Um valor que não foi medido deve aparecer como falta, e não como número.", "A value that was not measured should show up as missing, not as a number."), ("Numa lista de presença, “não respondeu” é diferente de “zero faltas”.", "On an attendance sheet, “did not answer” is different from “zero absences”.")],
        ("Código de falha vira `NaN`. Preencher a falta é outra decisão, tomada depois, com o treino separado do teste.", "A failure code becomes `NaN`. Filling the gap is a separate decision, made later, with training kept apart from test.")),
    escreva("para_numero", ("Escreva `para_numero(serie)`: recebe uma série de textos e devolve uma série de **números** (`float`). Aceite vírgula ou ponto decimal e espaços em volta; o que não for número (`n/d`, vazio, `-`) vira `NaN`.", "Write `to_number(series)`: it takes a series of text and returns a series of **numbers** (`float`). Accept a decimal comma or point and surrounding spaces; anything that is not a number (`n/d`, blank, `-`) becomes `NaN`."),
        '''def para_numero(serie):
    return serie

''' + _LER + '''
print(para_numero(bruto["salinidade"]).tolist())''', _S1,
        [('_confere(lambda s: para_numero(s).tolist(), [_pd.Series(["12", " 7 ", "13.5"])], lambda s: _ref(s).tolist())', "Comece pelo simples: tire os espaços (`.str.strip()`) e converta com `pd.to_numeric`.", "Start simple: strip the spaces (`.str.strip()`) and convert with `pd.to_numeric`."),
         ('_confere(lambda s: para_numero(s).tolist(), [_pd.Series(["12,5", "27,9", "3"])], lambda s: _ref(s).tolist())', "A vírgula decimal precisa virar ponto antes da conversão.", "The decimal comma must become a point before converting."),
         ('_confere(lambda s: para_numero(s).tolist(), [_pd.Series(["n/d", "", "-", "4,0", " 15.1 "]), _pd.Series(["1", None, "x"])], lambda s: _ref(s).tolist())', "O que não é número precisa virar `NaN` sem parar o código: `errors='coerce'`.", "Whatever is not a number must become `NaN` without stopping the code: `errors='coerce'`.")],
        [("Que três coisas atrapalham `pd.to_numeric` aqui?", "Which three things trip up `pd.to_numeric` here?"), ("`serie.astype(str).str.strip().str.replace(',', '.')` e `pd.to_numeric(..., errors='coerce')`.", "`series.astype(str).str.strip().str.replace(',', '.')` and `pd.to_numeric(..., errors='coerce')`."), ("`astype(str)` faz o `None` virar o texto `'None'`, que também cai no `coerce`.", "`astype(str)` turns `None` into the text `'None'`, which also falls into `coerce`.")],
        ("Uma linha só, e ela serve para todas as colunas de número da planilha.", "A single line, and it works for every number column in the spreadsheet."),
        provas=_PROVA + '''def _ref(s):
    return _pd.to_numeric(s.astype(str).str.strip().str.replace(",", "."), errors="coerce")''',
        erradas=[([('.str.replace(",", ".")', "")], 2), ([(', errors="coerce"', "")], "ValueError"), ("def para_numero(serie):\n    return pd.to_numeric(serie, errors=\"coerce\")", 1)],
        outras=['''import math
def para_numero(serie):
    def um(v):
        try:
            return float(str(v).strip().replace(",", "."))
        except ValueError:
            return math.nan
    return serie.map(um).astype(float)'''], pacotes=("pandas",), arquivos=_ARQ),
    escreva("padronizar_ponto", ("Escreva `padronizar_ponto(serie)`: cada ponto vira **`P` seguido de dois dígitos**. `P07`, ` p7`, `P7 ` e `p 7` viram todos `P07`; `P12` fica `P12`.", "Write `tidy_point(series)`: each point becomes **`P` followed by two digits**. `P07`, ` p7`, `P7 ` and `p 7` all become `P07`; `P12` stays `P12`."),
        '''def padronizar_ponto(serie):
    return serie

''' + _LER + '''
print(padronizar_ponto(bruto["ponto"]).tolist())''', _S2,
        [('_confere(lambda s: padronizar_ponto(s).tolist(), [_pd.Series(["P07", "P12", "P30"])], lambda s: _ref(s).tolist())', "Pontos já certos precisam continuar iguais.", "Points that are already right must stay the same."),
         ('_confere(lambda s: padronizar_ponto(s).tolist(), [_pd.Series([" p7", "P7 ", "p 7", "P12 "])], lambda s: _ref(s).tolist())', "Pegue só os dígitos do texto (`.str.extract(r'(\\\\d+)')`) e complete com zero à esquerda (`.str.zfill(2)`).", "Take only the digits from the text (`.str.extract(r'(\\\\d+)')`) and pad with a leading zero (`.str.zfill(2)`)."),
         ('_confere(lambda s: padronizar_ponto(s).tolist(), [_pd.Series(["ponto 3", "P-05", "p09"])], lambda s: _ref(s).tolist())', "Qualquer coisa em volta dos dígitos é ruído: só o número decide o ponto.", "Anything around the digits is noise: only the number decides the point.")],
        [("O que é igual em `P07`, ` p7` e `p 7`?", "What do `P07`, ` p7` and `p 7` have in common?"), ("Extraia os dígitos, preencha até 2 com `zfill` e cole `'P'` na frente.", "Extract the digits, pad to 2 with `zfill` and glue `'P'` in front."), ("Sem expressão regular: `''.join(c for c in texto if c.isdigit())`.", "Without a regular expression: `''.join(c for c in text if c.isdigit())`.")],
        ("Agora `P07` e ` p7` são o mesmo ponto. Sem isso, a contagem por ponto teria 5 pontos onde existem 3.", "Now `P07` and ` p7` are the same point. Without this, counting by point would show 5 points where there are 3."),
        provas=_PROVA + '''def _ref(s):
    return "P" + s.astype(str).str.extract(r"(\\d+)")[0].str.zfill(2)''',
        erradas=[([('.str.zfill(2)', "")], 2), ("def padronizar_ponto(serie):\n    return serie.str.strip().str.upper()", 2)],
        outras=['''def padronizar_ponto(serie):
    def um(texto):
        n = "".join(c for c in str(texto) if c.isdigit())
        return f"P{int(n):02d}"
    return serie.map(um)'''], pacotes=("pandas",), arquivos=_ARQ),
    escreva("limpar", ("Sem ajuda. Escreva `limpar(df)`, que devolve uma **tabela nova** com: uma linha por `ficha` (fica a primeira); `ponto` padronizado; `salinidade` e `temperatura` em número, com **`NaN`** no que não foi medido e no que estiver **fora da faixa** (salinidade de 0 a 45, temperatura de 10 a 40, com as pontas valendo); índice de 0 em diante. Suas funções das duas tarefas anteriores já estão carregadas.", "No help this time. Write `clean(df)`, which returns a **new table** with: one row per `record_id` (the first one stays); `point` tidied; `salinity` and `temperature` as numbers, with **`NaN`** where nothing was measured and where the value is **out of range** (salinity 0 to 45, temperature 10 to 40, ends included); an index from 0 upwards. Your functions from the two previous tasks are already loaded."),
        '''def limpar(df):
    pass

''' + _LER + '''
limpo = limpar(bruto)
print(limpo)''', _S3,
        [('isinstance(_r1, _pd.DataFrame) and list(_r1.columns) == list(_d1.columns)', "Devolva uma tabela (`DataFrame`) com as mesmas colunas, na mesma ordem.", "Return a table (`DataFrame`) with the same columns, in the same order."),
         ('len(_r1) == 8 and list(_r1.index) == list(range(8)) and _r1["ficha"].is_unique', "Cada `ficha` aparece uma vez só (`drop_duplicates(subset='ficha')`), e o índice recomeça do 0 (`reset_index(drop=True)`).", "Each `record_id` appears only once (`drop_duplicates(subset='record_id')`), and the index restarts at 0 (`reset_index(drop=True)`)."),
         ('_r1["ponto"].tolist() == _ref(_d1)["ponto"].tolist()', "Os pontos ainda não estão no formato `P07`. Use a sua `padronizar_ponto`.", "The points are not in `P07` format yet. Use your `tidy_point`."),
         ('_mesma(_r1, _ref(_d1))', "Os números ainda não batem. Lembre de `999`, do `-1` de salinidade e dos 82,4 °F: fora da faixa vira `NaN`.", "The numbers do not match yet. Remember `999`, the salinity `-1` and the 82.4 °F: out of range becomes `NaN`."),
         ('_mesma(limpar(_d2.copy()), _ref(_d2)) and _d1.equals(_c1)', "Na planilha escondida da outra semana algo deu diferente, ou a tabela que você recebeu foi alterada. Trabalhe numa cópia.", "Something came out different on the hidden spreadsheet from the other week, or the table you received was changed. Work on a copy.")],
        [("Em que ordem? Tirar as repetidas primeiro evita limpar a mesma linha duas vezes.", "In what order? Removing the repeats first avoids cleaning the same row twice."), ("`valores.where(valores.between(minimo, maximo))` deixa `NaN` onde a condição falha.", "`values.where(values.between(low, high))` leaves `NaN` where the condition fails."), ("Um dicionário `{coluna: (mínimo, máximo)}` e um laço evitam repetir o mesmo código para cada coluna.", "A dictionary `{column: (low, high)}` and a loop avoid repeating the same code for each column.")],
        ("A semana que vem passa pelas mesmas regras, e quem ler o código sabe exatamente o que virou `NaN` e por quê.", "Next week goes through the same rules, and whoever reads the code knows exactly what became `NaN` and why."),
        provas=_PROVA + '''def _ref(d):
    d = d.drop_duplicates(subset="ficha").copy()
    d["ponto"] = "P" + d["ponto"].astype(str).str.extract(r"(\\d+)")[0].str.zfill(2)
    for c, (a, b) in {"salinidade": (0, 45), "temperatura": (10, 40)}.items():
        v = _pd.to_numeric(d[c].astype(str).str.strip().str.replace(",", "."), errors="coerce")
        d[c] = v.where(v.between(a, b))
    return d.reset_index(drop=True)
_d1 = _pd.read_csv("coletas.csv", dtype=str, keep_default_na=False)
_c1 = _d1.copy()
_r1 = limpar(_d1)
_d2 = _pd.DataFrame({"ficha": ["A1", "A2", "A2", "A3", "A4"], "dia": ["d"] * 5, "ponto": ["p1", "P 22", "P 22", "P01", "p40"],
                     "salinidade": ["45", "0", "0", "45,01", "n/d"], "temperatura": ["10", "40,0", "40,0", "9.99", "999"]})''',
        erradas=[([('df = df.drop_duplicates(subset="ficha").copy()', "df = df.copy()")], 2), ([("valores.where(valores.between(minimo, maximo))", "valores")], 4), ([("    df[\"ponto\"] = padronizar_ponto(df[\"ponto\"])\n", "")], 3), ([("return df.reset_index(drop=True)", "return df")], 2)],
        outras=['''def limpar(df):
    novo = df.copy()
    novo = novo[~novo["ficha"].duplicated()]
    novo["ponto"] = padronizar_ponto(novo["ponto"])
    s = para_numero(novo["salinidade"])
    t = para_numero(novo["temperatura"])
    novo["salinidade"] = s.mask((s < 0) | (s > 45))
    novo["temperatura"] = t.mask((t < 10) | (t > 40))
    return novo.reset_index(drop=True)'''], pacotes=("pandas",), arquivos=_ARQ, junta=["a06.2", "a06.3"]),
], ("Leia como texto (`dtype=str`) e converta com regra: vírgula vira ponto, código de falha e valor fora da faixa viram **`NaN`**, categoria escrita de vários jeitos vira um formato só, linha repetida sai. Tudo dentro de uma função `limpar`, para a próxima semana passar pelas mesmas regras.", "Read as text (`dtype=str`) and convert by rule: commas become points, failure codes and out-of-range values become **`NaN`**, a category written several ways becomes one format, repeated rows go. All inside a `clean` function, so next week goes through the same rules."), quem="nina")
