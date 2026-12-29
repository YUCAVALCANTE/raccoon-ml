"""a05 · Isolation Forest: o estranho sem rótulo, a contaminação e o corte com poucos rótulos."""
from .pecas import NP, SK, P, escolha, escreva, ex, glossario, ideia, missao, numero, op

glossario({"marcar": "flag", "mais_estranhos": "strangest", "melhor_corte": "best_cut", "pontuacao": "score_", "conhecidos": "known", "estranheza": "strangeness",
           "oxigenio_": "oxygen_", "condutividade": "conductivity", "verdadeiros": "true_pos", "achados": "flagged", "corte": "cut", "f1": "f1", "melhor_f1": "best_f1",
           "indices": "indices", "suspeitas": "suspects", "falsos": "false_pos"})

_DADOS = '''import numpy as np
gerador = np.random.default_rng(2)
n = 1500
temperatura = gerador.normal(28, 1.5, n)
oxigenio = 14 - 0.3 * temperatura + gerador.normal(0, 0.4, n)
turbidez = gerador.normal(40, 8, n)
condutividade = 30 + 0.8 * (temperatura - 28) + gerador.normal(0, 1, n)
falha = gerador.choice(n, 30, replace=False)
oxigenio[falha[:10]] = gerador.uniform(0, 1.5, 10)          # oxímetro travado || stuck oximeter
turbidez[falha[10:20]] = gerador.uniform(90, 160, 10)       # lama no sensor || mud on the sensor
condutividade[falha[20:]] += gerador.uniform(10, 15, 10)    # salto de calibração || calibration jump
X = np.column_stack([temperatura, oxigenio, turbidez, condutividade])'''

_S1 = '''from sklearn.ensemble import IsolationForest

def marcar(X, proporcao):
    floresta = IsolationForest(n_estimators=200, contamination=proporcao, random_state=0).fit(X)
    return floresta.predict(X) == -1

''' + _DADOS + '''
suspeitas = marcar(X, 0.02)
print("«marcadas:|flagged:»", suspeitas.sum(), "«· falhas achadas:|· failures found:»", suspeitas[falha].sum(), "«de 30|of 30»")'''

_S2 = '''from sklearn.ensemble import IsolationForest

def mais_estranhos(X, k):
    floresta = IsolationForest(n_estimators=200, random_state=0).fit(X)
    estranheza = -floresta.score_samples(X)
    return np.argsort(estranheza)[::-1][:k]

''' + _DADOS + '''
indices = mais_estranhos(X, 30)
print("«das 30 mais estranhas,|of the 30 oddest,»", np.isin(indices, falha).sum(), "«são falhas|are failures»")'''

_S3 = '''def melhor_corte(pontuacao, conhecidos):
    melhor, melhor_f1 = None, -1
    for corte in sorted({pontuacao[i] for i in conhecidos}, reverse=True):
        achados = [i for i in conhecidos if pontuacao[i] >= corte]
        verdadeiros = sum(conhecidos[i] for i in achados)
        falhas = sum(conhecidos.values())
        f1 = 2 * verdadeiros / (len(achados) + falhas) if achados or falhas else 0
        if f1 > melhor_f1:
            melhor, melhor_f1 = corte, f1
    return melhor

pontuacao = [0.41, 0.66, 0.52, 0.61, 0.45, 0.70, 0.58]
conhecidos = {1: True, 2: False, 3: True, 5: True, 6: False}
print(melhor_corte(pontuacao, conhecidos))'''

_PROVA = '''import numpy as _np
def _dados(s, n=1500):
    g = _np.random.default_rng(s)
    t = g.normal(28, 1.5, n)
    o, tu, c = 14 - 0.3 * t + g.normal(0, .4, n), g.normal(40, 8, n), 30 + 0.8 * (t - 28) + g.normal(0, 1, n)
    f = g.choice(n, 30, replace=False)
    o[f[:10]], tu[f[10:20]] = g.uniform(0, 1.5, 10), g.uniform(90, 160, 10)
    c[f[20:]] += g.uniform(10, 15, 10)
    y = _np.zeros(n, bool)
    y[f] = True
    return _np.column_stack([t, o, tu, c]), y
'''

MISSAO = missao(("Isolation Forest: o estranho sem rótulo", "Isolation Forest: the odd one out without labels"), 35, "14",
    ("Achar leituras de sensor quebrado no meio de 1.500 leituras com o Isolation Forest, entender a contaminação e usar poucos rótulos para escolher o corte.", "Find broken-sensor readings among 1,500 with Isolation Forest, understand contamination and use a few labels to choose the cut."), [
    ideia(("A sonda que mente às vezes", "The probe that sometimes lies"), [
        ("A sonda da foz mede temperatura, oxigênio, turbidez e condutividade a cada hora. Às vezes ela falha: o oxímetro trava perto de zero, a lama cobre o sensor, a calibração salta. Ninguém marcou essas falhas: **não há rótulo**.", "The estuary probe measures temperature, oxygen, turbidity and conductivity every hour. Sometimes it fails: the oximeter sticks near zero, mud covers the sensor, the calibration jumps. Nobody labelled those failures: **there are no labels**."),
        ("A ideia do **Isolation Forest**: faça cortes **ao acaso** (uma coluna sorteada, um valor sorteado) até cada leitura ficar sozinha. Uma leitura normal está no meio da multidão e precisa de muitos cortes. A estranha fica sozinha em **poucos cortes**.", "The idea of **Isolation Forest**: make **random** cuts (a random column, a random value) until each reading is alone. A normal reading sits in the middle of the crowd and needs many cuts. The odd one is alone after **few cuts**.")], quem="nina"),
    ex(("Pontuação e contaminação", "Score and contamination"), [
        ("Com 200 árvores de cortes ao acaso, a média de cortes até isolar vira uma pontuação. `score_samples` devolve valores **mais baixos para os mais estranhos**; com o sinal trocado, fica mais fácil de ler.", "With 200 trees of random cuts, the average number of cuts to isolate becomes a score. `score_samples` returns **lower values for the stranger ones**; with the sign flipped, it is easier to read."),
        ("A **contaminação** (`contamination`) é o seu palpite da fração de anomalias. Ela só decide onde o `predict` corta: com 0,02, as 2% mais estranhas viram `-1` e o resto `1`.", "**Contamination** is your guess of the fraction of anomalies. It only decides where `predict` cuts: with 0.02, the strangest 2% become `-1` and the rest `1`.")],
        '''from sklearn.ensemble import IsolationForest

floresta = IsolationForest(n_estimators=200, contamination=0.02, random_state=0).fit(X)
estranheza = -floresta.score_samples(X)   # maior = mais estranho || higher = stranger
marcas = floresta.predict(X)              # -1 estranho, 1 normal || -1 odd, 1 normal
print((marcas == -1).sum())               # 30''', quem="tavares",
        termo=(("Contaminação (contamination)", "Contamination"), ("Fração de anomalias que você supõe existir nos dados. No Isolation Forest, ela só decide o corte da pontuação usado pelo predict; não muda as árvores.", "The fraction of anomalies you assume the data holds. In Isolation Forest, it only decides the score cut used by predict; it does not change the trees."))),
    ideia(("Poucos rótulos valem muito", "A few labels go a long way"), [
        ("A contaminação é um chute. Se o técnico conferiu **algumas** leituras no campo, use essas poucas para escolher o corte da pontuação: teste cortes e fique com o que dá o melhor **F1** nas conferidas (Mundo 14).", "Contamination is a guess. If the technician checked **some** readings in the field, use those few to choose the score cut: try cuts and keep the one with the best **F1** on the checked ones (World 14)."),
        ("O Isolation Forest acha o que é **raro**, não o que é **ruim**. Uma noite de temporal é rara e verdadeira. Por isso a lista de estranhos vai para uma pessoa olhar, e não direto para a lixeira.", "Isolation Forest finds what is **rare**, not what is **bad**. A stormy night is rare and real. That is why the list of odd ones goes to a person to look at, not straight to the bin.")], quem="tavares"),
], [
    escolha(("Por que uma leitura com oxigênio 0,3 (o normal fica perto de 5,6) costuma ficar sozinha em poucos cortes ao acaso?", "Why does a reading with oxygen 0.3 (normal is near 5.6) tend to end up alone after few random cuts?"), [
        op("Um corte sorteado no oxigênio cai fácil entre 0,3 e o resto, que está todo longe dali", "A random cut on oxygen easily falls between 0.3 and the rest, which is all far away", "O vão entre ela e a multidão é grande, então muitos cortes ao acaso passam por ele.", "The gap between it and the crowd is wide, so many random cuts go through it.", True),
        op("O Isolation Forest aprendeu nos rótulos que oxigênio baixo é falha da sonda", "Isolation Forest learned from the labels that low oxygen is a probe failure", "Ele não usa rótulo nenhum. Só a posição da leitura em relação às outras.", "It uses no labels at all. Only the reading's position relative to the others."),
        op("Valores perto de zero são sempre cortados primeiro pelas árvores, por causa da escala das colunas", "Values near zero are always cut first by the trees, because of the scale of the columns", "O corte é sorteado entre o mínimo e o máximo; zero não tem prioridade.", "The cut is drawn between the minimum and the maximum; zero has no priority."),
        op("A árvore é funda demais e decora as leituras com valores pequenos e estranhos", "The tree is too deep and memorises the readings with small, odd values", "As árvores param quando a leitura fica sozinha; o que importa é quão cedo.", "The trees stop once the reading is alone; what matters is how early.")],
        [("Onde caem os cortes sorteados entre o mínimo e o máximo?", "Where do cuts drawn between the minimum and the maximum land?"), ("Quanto maior o vão vazio em volta de um ponto, maior a chance de um corte passar por ele.", "The wider the empty gap around a point, the bigger the chance a cut goes through it."), ("Num estacionamento cheio, o carro sozinho no fundo é o primeiro que você separa com uma corda.", "In a full car park, the lone car at the back is the first one you can rope off.")],
        ("Estranho = fácil de isolar. A pontuação mede quantos cortes, em média, foram precisos.", "Odd = easy to isolate. The score measures how many cuts, on average, it took.")),
    numero(("A sonda gravou **1.500** leituras. Com `contamination=0.02`, quantas o `predict` marca como `-1`?", "The probe recorded **1,500** readings. With `contamination=0.02`, how many does `predict` mark as `-1`?"), 30,
           [("A contaminação é uma fração do total.", "Contamination is a fraction of the total."), ("Multiplique o número de leituras pela contaminação.", "Multiply the number of readings by the contamination."), ("Com 800 leituras e 0,05: 800 × 0,05 = 40.", "With 800 readings and 0.05: 800 × 0.05 = 40.")],
           ("1.500 × 0,02 = 30. Marca 30 haja quantas falhas houver: se fossem 5, ele marcaria 25 leituras normais junto.", "1,500 × 0.02 = 30. It marks 30 however many failures there are: if there were 5, it would mark 25 normal readings along with them."),
           erros=[(2, "Isso é a porcentagem. O predict marca 2% de 1.500 leituras.", "That is the percentage. predict marks 2% of 1,500 readings."), (1470, "Esses são os que ficam como normais (1).", "Those are the ones left as normal (1).")]),
    escreva("marcar", ("Escreva `marcar(X, proporcao)`, que devolve um array de **`True` para as leituras estranhas** e `False` para as normais, usando um `IsolationForest` com `contamination=proporcao`.", "Write `flag(X, ratio)`, which returns an array of **`True` for the odd readings** and `False` for the normal ones, using an `IsolationForest` with `contamination=ratio`."),
        '''from sklearn.ensemble import IsolationForest

def marcar(X, proporcao):
    # o predict devolve -1 e 1; você quer True e False || predict returns -1 and 1; you want True and False
    pass

''' + _DADOS + '''
suspeitas = marcar(X, 0.02)
if suspeitas is not None:
    print("«marcadas:|flagged:»", suspeitas.sum(), "«· falhas achadas:|· failures found:»", suspeitas[falha].sum(), "«de 30|of 30»")''', _S1,
        [('len(_m1) == len(_X1) and _np.asarray(_m1).dtype == bool', "Devolva um array de `True`/`False`, um por leitura: compare o `predict` com `-1`.", "Return an array of `True`/`False`, one per reading: compare `predict` with `-1`."),
         ('abs(int(_np.sum(_m1)) - 30) <= 1 and abs(int(_np.sum(marcar(_X1, 0.05))) - 75) <= 1', "A quantidade marcada não bate com a proporção. Passe `contamination=proporcao`.", "The number flagged does not match the ratio. Pass `contamination=ratio`."),
         ('_np.asarray(_m1)[_y1].mean() >= 0.4', "Marcou a quantidade certa, mas quase nenhuma falha. O estranho é o `-1`, não o `1`.", "It flagged the right number, but almost no failures. The odd one is `-1`, not `1`.")],
        [("Que valor do `predict` quer dizer estranho?", "Which `predict` value means odd?"), ("`IsolationForest(n_estimators=200, contamination=proporcao, random_state=0).fit(X)` e `predict(X) == -1`.", "`IsolationForest(n_estimators=200, contamination=ratio, random_state=0).fit(X)` and `predict(X) == -1`."), ("`random_state` fixo faz o sorteio dos cortes sair igual em toda execução.", "A fixed `random_state` makes the random cuts come out the same on every run.")],
        ("Ele acha umas 20 das 30 falhas sem um rótulo sequer. As outras 10 marcadas são leituras normais que só estavam na ponta da multidão.", "It finds about 20 of the 30 failures without a single label. The other 10 flagged are normal readings that were just at the edge of the crowd."),
        provas=_PROVA + '''_X1, _y1 = _dados(5)
_m1 = marcar(_X1, 0.02)''',
        erradas=[([("floresta.predict(X) == -1", "floresta.predict(X)")], 1), ([("contamination=proporcao", "contamination=0.1")], 2), ([("floresta.predict(X) == -1", "floresta.predict(X) == 1")], 2)],
        outras=['''import numpy as np
from sklearn.ensemble import IsolationForest
def marcar(X, proporcao):
    f = IsolationForest(contamination=proporcao, random_state=3).fit(X)
    return np.where(f.predict(X) < 0, True, False)'''], pacotes=SK),
    escreva("mais_estranhos", ("Escreva `mais_estranhos(X, k)`, que devolve os **índices das `k` leituras mais estranhas**, da mais estranha para a menos, pela pontuação do Isolation Forest. Sem contaminação: aqui é a pessoa que decide quantas vai conferir.", "Write `strangest(X, k)`, which returns the **indices of the `k` strangest readings**, from strangest down, by the Isolation Forest score. No contamination: here a person decides how many to check."),
        '''from sklearn.ensemble import IsolationForest

def mais_estranhos(X, k):
    pass

''' + _DADOS + '''
indices = mais_estranhos(X, 30)
if indices is not None:
    print("«das 30 mais estranhas,|of the 30 oddest,»", np.isin(indices, falha).sum(), "«são falhas|are failures»")''', _S2,
        [('len(_r) == 30 and len(set(_np.asarray(_r).tolist())) == 30', "Devolva exatamente `k` índices diferentes.", "Return exactly `k` distinct indices."),
         ('_y1[_np.asarray(_r)].mean() >= 0.45', "Os índices não são das leituras mais estranhas. Lembre: `score_samples` é **menor** para as estranhas, então ordene do menor para o maior, ou troque o sinal.", "The indices are not the strangest readings. Remember: `score_samples` is **lower** for odd ones, so sort from low to high, or flip the sign."),
         ('list(_np.asarray(mais_estranhos(_Z, 3))) == [200, 201, 202]', "Estão as certas, mas fora de ordem: a mais estranha vem primeiro.", "They are the right ones, but out of order: the strangest comes first.")],
        [("Que método dá a pontuação de cada leitura?", "Which method gives each reading's score?"), ("`estranheza = -floresta.score_samples(X)` e `np.argsort(estranheza)[::-1][:k]`.", "`strangeness = -forest.score_samples(X)` and `np.argsort(strangeness)[::-1][:k]`."), ("`np.argsort(floresta.score_samples(X))[:k]` também serve: o menor score é o mais estranho.", "`np.argsort(forest.score_samples(X))[:k]` works too: the lowest score is the strangest.")],
        ("Uma fila de conferência: o técnico começa pela mais estranha e para quando o tempo acabar.", "A checking queue: the technician starts with the strangest and stops when time runs out."),
        provas=_PROVA + '''_X1, _y1 = _dados(5)
_r = mais_estranhos(_X1, 30)
_Z = _np.r_[_np.random.default_rng(0).normal(0, 1, 200), 100, 40, 15].reshape(-1, 1)''',
        erradas=[([("np.argsort(estranheza)[::-1][:k]", "np.argsort(estranheza)[:k]")], 2), ([("np.argsort(estranheza)[::-1][:k]", "np.argsort(estranheza)[::-1][:k][::-1]")], 3)],
        outras=['''import numpy as np
from sklearn.ensemble import IsolationForest
def mais_estranhos(X, k):
    s = IsolationForest(n_estimators=300, random_state=1).fit(X).score_samples(X)
    return list(np.argsort(s)[:k])'''], pacotes=SK),
    escreva("melhor_corte", ("Sem ajuda. O técnico conferiu algumas leituras: `conhecidos` é um dicionário `{índice: True se era falha}`. `pontuacao` é a estranheza de cada leitura (maior = mais estranha). Escreva `melhor_corte(pontuacao, conhecidos)`: teste como corte **cada pontuação das leituras conferidas** (marca quem tem pontuação **maior ou igual**) e devolva o corte de **maior F1** nas conferidas. Empate: o corte **mais alto**.", "No help this time. The technician checked some readings: `known` is a dictionary `{index: True if it was a failure}`. `score_` is each reading's strangeness (higher = stranger). Write `best_cut(score_, known)`: try as a cut **each score of the checked readings** (flag whoever scores **greater than or equal**) and return the cut with the **highest F1** on the checked ones. Tie: the **highest** cut."),
        '''def melhor_corte(pontuacao, conhecidos):
    pass

pontuacao = [0.41, 0.66, 0.52, 0.61, 0.45, 0.70, 0.58]
conhecidos = {1: True, 2: False, 3: True, 5: True, 6: False}
print(melhor_corte(pontuacao, conhecidos))''', _S3,
        [('_confere(melhor_corte, [([0.41, 0.66, 0.52, 0.61, 0.45, 0.70, 0.58], {1: True, 2: False, 3: True, 5: True, 6: False})], _ref)', "No exemplo da tela, o corte 0,61 marca as três falhas e nenhuma normal: F1 = 1. Os candidatos são as pontuações das conferidas.", "In the on-screen example, the 0.61 cut flags all three failures and no normal one: F1 = 1. The candidates are the scores of the checked readings."),
         ('_confere(melhor_corte, [([0.9, 0.8, 0.7, 0.6, 0.5], {0: True, 1: False, 2: True, 3: False, 4: True}), ([0.2, 0.9, 0.4, 0.8, 0.95, 0.3], {0: False, 1: True, 2: False, 4: False, 5: True})], _ref)', "O F1 de cada corte: 2 × acertos ÷ (marcadas + falhas conhecidas), contando só as conferidas.", "Each cut's F1: 2 × hits ÷ (flagged + known failures), counting only the checked ones."),
         ('_confere(melhor_corte, [([0.5, 0.7, 0.7, 0.3], {0: False, 1: True, 2: False, 3: True}), ([0.9, 0.8, 0.7, 0.6], {0: True, 1: False, 2: False, 3: True})], _ref)', "Com empate no F1, devolva o corte mais alto. Pontuações repetidas são um corte só.", "With a tie in F1, return the highest cut. Repeated scores are a single cut.")],
        [("Para cada corte possível, quantas conferidas ele marca e quantas delas eram falha?", "For each possible cut, how many checked readings does it flag, and how many of those were failures?"), ("Percorra os cortes do maior para o menor e troque o melhor só quando o F1 for **maior**: assim o empate fica com o mais alto.", "Go through the cuts from highest to lowest and replace the best only when F1 is **greater**: that way a tie stays with the highest."), ("F1 = 2 × verdadeiros ÷ (quantas marcou + quantas falhas existem entre as conferidas).", "F1 = 2 × true positives ÷ (how many it flagged + how many failures there are among the checked).")],
        ("Com 5 leituras conferidas, o corte deixou de ser chute. Junte com a fila dos mais estranhos e o técnico confere primeiro o que mais importa.", "With 5 checked readings, the cut stopped being a guess. Combine it with the strangest-first queue and the technician checks what matters most first."),
        provas='''import numpy as _np
def _ref(p, c):
    falhas, melhor, mf = sum(c.values()), None, -1
    for k in sorted({p[i] for i in c}, reverse=True):
        a = [i for i in c if p[i] >= k]
        f = 2 * sum(c[i] for i in a) / (len(a) + falhas) if a or falhas else 0
        if f > mf:
            melhor, mf = k, f
    return melhor''',
        erradas=[([("if pontuacao[i] >= corte", "if pontuacao[i] > corte")], 1), ([("reverse=True", "reverse=False")], 3), ([("2 * verdadeiros / (len(achados) + falhas)", "verdadeiros / len(achados)")], 1)],
        outras=['''import numpy as np
def melhor_corte(pontuacao, conhecidos):
    idx = list(conhecidos)
    p = np.array([pontuacao[i] for i in idx])
    y = np.array([conhecidos[i] for i in idx])
    cortes = np.unique(p)[::-1]
    f1s = [2 * (y & (p >= c)).sum() / ((p >= c).sum() + y.sum()) for c in cortes]
    return float(cortes[int(np.argmax(f1s))])'''], pacotes=NP),
], ("**Isolation Forest**: estranho é o que fica sozinho com **poucos cortes ao acaso**; não precisa de rótulo. `contamination` só decide o corte do `predict`. Com poucas leituras conferidas, escolha o corte da pontuação pelo **F1** nelas.", "**Isolation Forest**: odd is whatever ends up alone after **few random cuts**; it needs no labels. `contamination` only decides `predict`'s cut. With a few checked readings, choose the score cut by the **F1** on them."), quem="nina")
