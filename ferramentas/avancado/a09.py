"""a09 · Calibração, curva PR e Brier: quando o modelo diz 90%, acontece 9 em cada 10?"""
from .pecas import NP, SK, P, escolha, escreva, ex, glossario, ideia, missao, numero, op

glossario({"tabela_calibracao": "calibration_table", "precisao_com_recall": "precision_at_recall", "calibrar": "calibrate", "recall_min": "min_recall",
           "faixa": "bin", "prob": "prob", "prevista": "predicted_mean", "real": "observed", "calibrado": "calibrated", "cru": "raw", "recalls": "recalls",
           "precisoes": "precisions", "bayes": "bayes"})

_DADOS = '''import numpy as np
gerador = np.random.default_rng(1)
n = 3000
doente = (gerador.random(n) < 0.3).astype(int)
base_ = gerador.normal(0, 1, (n, 2)) + doente[:, None] * 0.9
X = np.hstack([base_ + gerador.normal(0, 0.3, (n, 2)) for _ in range(5)])   # 5 medições parecidas de 2 sinais || 5 similar readings of 2 signals'''

_S1 = '''def tabela_calibracao(prob, y, faixas):
    prob, y = np.asarray(prob, dtype=float), np.asarray(y)
    faixa = np.minimum((prob * faixas).astype(int), faixas - 1)
    linhas = []
    for k in range(faixas):
        dentro = faixa == k
        if dentro.any():
            linhas.append((float(prob[dentro].mean()), float(y[dentro].mean()), int(dentro.sum())))
    return linhas

from sklearn.naive_bayes import GaussianNB
''' + _DADOS + '''
prob = GaussianNB().fit(X[:2000], doente[:2000]).predict_proba(X[2000:])[:, 1]
for prevista, real, n in tabela_calibracao(prob, doente[2000:], 5):
    print(f"«disse|said» {prevista:.2f} · «aconteceu|happened» {real:.2f} · {n} «conchas|shells»")'''

_S2 = '''from sklearn.metrics import precision_recall_curve

def precisao_com_recall(y, prob, recall_min):
    precisoes, recalls, _ = precision_recall_curve(y, prob)
    return float(precisoes[recalls >= recall_min].max())

from sklearn.linear_model import LogisticRegression
''' + _DADOS + '''
prob = LogisticRegression().fit(X[:2000], doente[:2000]).predict_proba(X[2000:])[:, 1]
print("«precisão pegando 90% das doentes:|precision catching 90% of the sick ones:»", round(precisao_com_recall(doente[2000:], prob, 0.9), 2))'''

_S3 = '''from sklearn.calibration import CalibratedClassifierCV

def calibrar(modelo, X, y):
    return CalibratedClassifierCV(modelo, method="isotonic", cv=5).fit(X, y)

from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import brier_score_loss
''' + _DADOS + '''
cru = GaussianNB().fit(X[:2000], doente[:2000])
calibrado = calibrar(GaussianNB(), X[:2000], doente[:2000])
for nome, m in (("cru", cru), ("calibrado", calibrado)):
    print(nome, round(brier_score_loss(doente[2000:], m.predict_proba(X[2000:])[:, 1]), 3))'''

_PROVA = '''import numpy as _np
def _dados(s, n):
    g = _np.random.default_rng(s)
    y = (g.random(n) < 0.3).astype(int)
    b = g.normal(0, 1, (n, 2)) + y[:, None] * 0.9
    return _np.hstack([b + g.normal(0, .3, (n, 2)) for _ in range(5)]), y
'''

MISSAO = missao(("Calibração, curva PR e Brier", "Calibration, PR curve and Brier"), 35, "14",
    ("Conferir se as probabilidades do modelo dizem a verdade: tabela de calibração, Brier, precisão num recall mínimo e CalibratedClassifierCV.", "Check whether the model's probabilities tell the truth: calibration table, Brier, precision at a minimum recall and CalibratedClassifierCV."), [
    ideia(("“90% de chance” quer dizer o quê?", "What does “90% chance” mean?"), [
        ("O laboratório vai usar a probabilidade do modelo para decidir quais conchas mandar para o exame caro. Se o modelo diz **0,9**, das conchas que recebem 0,9, umas **9 em 10** deveriam estar doentes. Quando isso vale, o modelo é **calibrado**.", "The lab will use the model's probability to decide which shells to send for the costly exam. If the model says **0.9**, then of the shells that get 0.9, about **9 in 10** should be sick. When that holds, the model is **calibrated**."),
        ("A AUC do Mundo 14 só olha a **ordem**: quem está acima de quem. Um modelo pode ordenar muito bem e mesmo assim dizer 0,95 para um grupo em que só 70% estão doentes. O Naive Bayes faz isso quando as colunas repetem a mesma informação: ele conta a mesma pista cinco vezes.", "World 14's AUC only looks at **order**: who is above whom. A model can rank very well and still say 0.95 for a group where only 70% are sick. Naive Bayes does that when columns repeat the same information: it counts the same clue five times.")], quem="tavares"),
    ex(("A tabela que denuncia", "The telltale table"), [
        ("Separe as probabilidades em faixas (0 a 0,2, 0,2 a 0,4...). Em cada faixa, compare a **média do que o modelo disse** com a **fração que aconteceu**. Calibrado: os dois números andam juntos.", "Split the probabilities into bins (0 to 0.2, 0.2 to 0.4...). In each bin, compare the **mean of what the model said** with the **fraction that happened**. Calibrated: the two numbers move together."),
        ("O **Brier** resume tudo num número: a média de `(probabilidade − resultado)²`. Zero é perfeito; dizer sempre 0,3 (a fração de doentes) dá 0,21.", "**Brier** sums it all up in one number: the mean of `(probability − outcome)²`. Zero is perfect; always saying 0.3 (the share of sick shells) gives 0.21.")],
        '''from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import brier_score_loss

prob = GaussianNB().fit(X[:2000], doente[:2000]).predict_proba(X[2000:])[:, 1]
alta = prob > 0.9
print(alta.sum(), doente[2000:][alta].mean())   # 222 conchas com mais de 0,9; só 70% doentes || 222 shells above 0.9; only 70% sick
print(brier_score_loss(doente[2000:], prob))    # 0.205''', quem="tavares",
        termo=(("Calibração", "Calibration"), ("Quanto as probabilidades do modelo batem com a frequência real: das vezes em que ele diz 0,7, acontece perto de 70%? Medida pela tabela de calibração e pelo Brier.", "How well the model's probabilities match real frequencies: of the times it says 0.7, does it happen about 70% of the time? Measured with the calibration table and Brier."))),
    ideia(("Consertar sem retreinar do zero", "Fixing without retraining from scratch"), [
        ("O `CalibratedClassifierCV` treina o modelo em parte dos dados e aprende, na parte que sobrou, uma curva que traduz “o que ele diz” em “o que acontece”. `method=\"sigmoid\"` é uma curva em S, boa com poucos dados; `\"isotonic\"` é uma escada que só sobe, melhor com milhares de exemplos.", "`CalibratedClassifierCV` trains the model on part of the data and learns, on the remaining part, a curve that translates “what it says” into “what happens”. `method=\"sigmoid\"` is an S-curve, good with little data; `\"isotonic\"` is a staircase that only goes up, better with thousands of examples."),
        ("Para decidir quem vai para o exame, olhe também a **curva precisão × recall**: se o laboratório exige pegar 90% das doentes, qual é a melhor precisão possível? Com classe rara, ela conta mais que a AUC.", "To decide who goes to the exam, also look at the **precision × recall curve**: if the lab demands catching 90% of the sick shells, what is the best precision possible? With a rare class, it tells more than AUC.")], quem="tavares"),
], [
    numero(("Três conchas. O modelo disse **0,9**, **0,2** e **0,6**; a primeira estava doente (1) e as outras duas não (0). Quanto vale o **Brier**?", "Three shells. The model said **0.9**, **0.2** and **0.6**; the first was sick (1) and the other two were not (0). What is the **Brier** score?"), 0.1367,
           [("Para cada concha, quanto a probabilidade errou?", "For each shell, how far off was the probability?"), ("Diferenças: 0,1, 0,2 e 0,6. Eleve cada uma ao quadrado e tire a média.", "Differences: 0.1, 0.2 and 0.6. Square each one and take the mean."), ("(0,01 + 0,04 + 0,36) / 3.", "(0.01 + 0.04 + 0.36) / 3.")],
           ("(0,01 + 0,04 + 0,36) / 3 ≈ 0,137. A terceira concha, com 0,6 sem estar doente, pesa quase tudo: o quadrado castiga a confiança errada.", "(0.01 + 0.04 + 0.36) / 3 ≈ 0.137. The third shell, at 0.6 while healthy, weighs almost everything: squaring punishes misplaced confidence."), tol=0.002,
           erros=[(0.3, "Essa é a média das diferenças sem elevar ao quadrado.", "That is the mean of the differences without squaring.", 0.002), (0.41, "Faltou dividir pelo número de conchas.", "You forgot to divide by the number of shells.", 0.002)]),
    escreva("tabela_calibracao", ("Escreva `tabela_calibracao(prob, y, faixas)`: divida o intervalo de 0 a 1 em `faixas` faixas de mesma largura (a probabilidade 1 entra na última). Para cada faixa **com pelo menos uma concha**, em ordem, devolva a tupla **`(média das probabilidades, fração de y = 1, quantidade)`**.", "Write `calibration_table(prob, y, bins)`: split 0 to 1 into `bins` bins of equal width (a probability of 1 goes into the last one). For each bin **with at least one shell**, in order, return the tuple **`(mean of the probabilities, fraction with y = 1, count)`**."),
        '''def tabela_calibracao(prob, y, faixas):
    linhas = []
    return linhas

from sklearn.naive_bayes import GaussianNB
''' + _DADOS + '''
prob = GaussianNB().fit(X[:2000], doente[:2000]).predict_proba(X[2000:])[:, 1]
for prevista, real, n in tabela_calibracao(prob, doente[2000:], 5):
    print(f"«disse|said» {prevista:.2f} · «aconteceu|happened» {real:.2f} · {n} «conchas|shells»")''', "import numpy as np\n\n" + _S1,
        [('_confere(tabela_calibracao, [([0.1, 0.15, 0.7, 0.8], [0, 0, 1, 0], 2)], _ref)', "Com 2 faixas: [0,1; 0,15] na primeira e [0,7; 0,8] na segunda. Cada linha é (média prevista, fração real, quantidade).", "With 2 bins: [0.1; 0.15] in the first and [0.7; 0.8] in the second. Each row is (predicted mean, observed fraction, count)."),
         ('_confere(tabela_calibracao, [([0.05, 0.95, 0.9], [0, 1, 1], 10), ([0.31, 0.39, 0.35], [1, 0, 0], 5)], _ref)', "Faixa vazia não entra na lista.", "An empty bin does not go into the list."),
         ('_confere(tabela_calibracao, [([0.0, 1.0, 0.5, 0.2], [0, 1, 1, 0], 4), (_p, _y, 5)], _ref)', "A probabilidade 1,0 entra na última faixa, e não numa faixa a mais. Confira também as bordas: 0,5 com 4 faixas fica na terceira.", "A probability of 1.0 goes into the last bin, not an extra one. Also check the edges: 0.5 with 4 bins sits in the third.")],
        [("Como achar a faixa de cada probabilidade?", "How do you find each probability's bin?"), ("`faixa = np.minimum((prob * faixas).astype(int), faixas - 1)`; depois, para cada `k`, a máscara `faixa == k`.", "`bin = np.minimum((prob * bins).astype(int), bins - 1)`; then, for each `k`, the mask `bin == k`."), ("Com 5 faixas, 0,37 vira 1,85, e o inteiro dá a faixa 1, a segunda.", "With 5 bins, 0.37 becomes 1.85, and the integer part gives bin 1, the second.")],
        ("Na tela, a faixa de cima diz 0,96 e acontece perto de 0,7. É o `calibration_curve` do scikit-learn, escrito por você.", "On screen, the top bin says 0.96 and happens about 0.7 of the time. It is scikit-learn's `calibration_curve`, written by you."),
        provas=_PROVA + '''def _ref(p, y, f):
    p, y = _np.asarray(p, dtype=float), _np.asarray(y)
    k = _np.minimum((p * f).astype(int), f - 1)
    return [(float(p[k == i].mean()), float(y[k == i].mean()), int((k == i).sum())) for i in range(f) if (k == i).any()]
_p = _np.random.default_rng(5).random(200)
_y = (_np.random.default_rng(6).random(200) < _p).astype(int)''',
        erradas=[([("np.minimum((prob * faixas).astype(int), faixas - 1)", "(prob * faixas).astype(int)")], 3), ([("        if dentro.any():\n            linhas.append", "        if True:\n            linhas.append")], 2)],
        outras=['''import numpy as np
def tabela_calibracao(prob, y, faixas):
    bordas = np.linspace(0, 1, faixas + 1)
    linhas = []
    for i in range(faixas):
        a, b = bordas[i], bordas[i + 1]
        m = [(p, v) for p, v in zip(prob, y) if a <= p < b or (i == faixas - 1 and p == 1)]
        if m:
            linhas.append((sum(p for p, _ in m) / len(m), sum(v for _, v in m) / len(m), len(m)))
    return linhas'''], pacotes=SK),
    escolha(("Na tabela, a faixa de cima diz **0,96** e só **70%** dessas conchas estão doentes. A AUC do modelo é boa. O que fazer antes de usar a probabilidade para decidir o exame?", "In the table, the top bin says **0.96** and only **70%** of those shells are sick. The model's AUC is good. What should you do before using the probability to decide on the exam?"), [
        op("Calibrar com CalibratedClassifierCV e conferir de novo a tabela e o Brier", "Calibrate with CalibratedClassifierCV and check the table and the Brier score again", "A ordem já é boa; falta corrigir o tamanho dos números.", "The order is already good; what is left is fixing the size of the numbers.", True),
        op("Trocar de modelo, porque um modelo com AUC alta nunca pode estar descalibrado", "Swap models, because a model with high AUC can never be badly calibrated", "Pode, sim: a AUC só vê a ordem. É justamente o caso aqui.", "It can: AUC only sees order. That is exactly the case here."),
        op("Baixar o corte de decisão de 0,5 para 0,3, que corrige as probabilidades", "Lower the decision cut from 0.5 to 0.3, which corrects the probabilities themselves", "Mudar o corte muda quem é marcado, mas o 0,96 continua mentindo.", "Changing the cut changes who gets flagged, but the 0.96 keeps lying."),
        op("Nada: o que importa é a acurácia, e ela não muda com a calibração", "Nothing: what matters is accuracy, and calibration does not change it", "Quem decide pelo número (custo, fila do exame) precisa que ele diga a verdade.", "Whoever decides by the number (cost, exam queue) needs it to tell the truth.")],
        [("O modelo erra a ordem ou o tamanho da probabilidade?", "Is the model wrong about the order or about the size of the probability?"), ("Calibrar mexe no tamanho dos números e quase não mexe na ordem.", "Calibrating changes the size of the numbers and barely touches the order."), ("Um termômetro que marca sempre 3 graus a mais ainda diz qual dia foi mais quente; só não serve para decidir o casaco.", "A thermometer that always reads 3 degrees high still says which day was hotter; it just cannot decide your coat.")],
        ("Boa ordem e números honestos são duas coisas. A AUC mede a primeira; a tabela e o Brier, a segunda.", "Good order and honest numbers are two different things. AUC measures the first; the table and Brier, the second.")),
    escreva("precisao_com_recall", ("O laboratório exige pegar pelo menos uma fração `recall_min` das doentes. Escreva `precisao_com_recall(y, prob, recall_min)`, que devolve a **maior precisão possível entre os cortes que alcançam esse recall**.", "The lab demands catching at least a fraction `min_recall` of the sick shells. Write `precision_at_recall(y, prob, min_recall)`, which returns the **highest precision possible among the cuts that reach that recall**."),
        '''from sklearn.metrics import precision_recall_curve

def precisao_com_recall(y, prob, recall_min):
    pass

from sklearn.linear_model import LogisticRegression
''' + _DADOS + '''
prob = LogisticRegression().fit(X[:2000], doente[:2000]).predict_proba(X[2000:])[:, 1]
resultado = precisao_com_recall(doente[2000:], prob, 0.9)
if resultado is not None:
    print("«precisão pegando 90% das doentes:|precision catching 90% of the sick ones:»", round(resultado, 2))''', "import numpy as np\n" + _S2,
        [('_confere(precisao_com_recall, [([0, 0, 1, 1], [0.1, 0.4, 0.35, 0.8], 0.5)], _ref)', "Exemplo pequeno: pegar metade das doentes, só com o 0,8, dá precisão 1. `precision_recall_curve` devolve precisões e recalls de todos os cortes.", "Small example: catching half the sick ones, with just the 0.8, gives a precision of 1. `precision_recall_curve` returns the precisions and recalls of every cut."),
         ('_confere(precisao_com_recall, [([0, 0, 1, 1], [0.1, 0.4, 0.35, 0.8], 1.0), (_y, _p, 0.9), (_y, _p, 0.3)], _ref)', "Fique só com os cortes cujo recall é **maior ou igual** ao pedido e pegue a maior precisão entre eles.", "Keep only the cuts whose recall is **greater than or equal to** the target and take the highest precision among them.")],
        [("Que função dá a curva precisão × recall?", "Which function gives the precision × recall curve?"), ("`precisoes, recalls, _ = precision_recall_curve(y, prob)` e `precisoes[recalls >= recall_min].max()`.", "`precisions, recalls, _ = precision_recall_curve(y, prob)` and `precisions[recalls >= min_recall].max()`."), ("Pegar 90% das doentes custa mandar muitas saudáveis junto: a precisão diz quantas.", "Catching 90% of the sick ones costs sending many healthy ones along: precision says how many.")],
        ("Uma pergunta de negócio (“pegar 90%”) virou um número (a precisão). É ele que diz quantos exames caros vão para conchas saudáveis.", "A business question (“catch 90%”) became a number (precision). It tells how many costly exams go to healthy shells."),
        provas=_PROVA + '''from sklearn.metrics import precision_recall_curve as _prc
def _ref(y, p, r):
    a, b, _ = _prc(y, p)
    return float(a[b >= r].max())
_p = _np.random.default_rng(5).random(300)
_y = (_np.random.default_rng(6).random(300) < _p).astype(int)''',
        erradas=[([("precisoes[recalls >= recall_min].max()", "precisoes[recalls >= recall_min].min()")], 1), ([("recalls >= recall_min", "recalls <= recall_min")], 2)],
        outras=['''import numpy as np
def precisao_com_recall(y, prob, recall_min):
    y, prob = np.asarray(y), np.asarray(prob)
    melhor = 0.0
    for c in np.unique(prob):
        m = prob >= c
        r = (m & (y == 1)).sum() / (y == 1).sum()
        if r >= recall_min:
            melhor = max(melhor, (m & (y == 1)).sum() / m.sum())
    return float(melhor)'''], pacotes=SK),
    escreva("calibrar", ("Sem ajuda. Escreva `calibrar(modelo, X, y)`, que devolve uma **versão calibrada e já treinada** do `modelo` recebido, com `predict_proba`. Nos testes escondidos, o Naive Bayes calibrado precisa ter **Brier menor que o cru e no máximo 0,18** em dados novos.", "No help this time. Write `calibrate(model, X, y)`, which returns a **calibrated, already trained version** of the `model` it receives, with `predict_proba`. In the hidden tests, the calibrated Naive Bayes must have a **lower Brier than the raw one and at most 0.18** on new data."),
        '''from sklearn.calibration import CalibratedClassifierCV

def calibrar(modelo, X, y):
    pass

from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import brier_score_loss
''' + _DADOS + '''
cru = GaussianNB().fit(X[:2000], doente[:2000])
calibrado = calibrar(GaussianNB(), X[:2000], doente[:2000])
if calibrado is not None:
    for nome, m in (("cru", cru), ("calibrado", calibrado)):
        print(nome, round(brier_score_loss(doente[2000:], m.predict_proba(X[2000:])[:, 1]), 3))''', _S3,
        [('hasattr(_c, "predict_proba")', "Devolva o modelo calibrado e treinado (com `.fit(X, y)`), que tem `predict_proba`.", "Return the calibrated, trained model (with `.fit(X, y)`), which has `predict_proba`."),
         ('_b_cal < _b_cru', "O Brier não melhorou: a calibração precisa aprender a curva em dados que o modelo não viu (`cv=5`).", "Brier did not improve: calibration must learn the curve on data the model did not see (`cv=5`)."),
         ('_b_cal <= 0.18', "Melhorou, mas pouco. Com 2.000 exemplos, `method='isotonic'` costuma corrigir mais que a curva em S.", "It improved, but only a little. With 2,000 examples, `method='isotonic'` usually corrects more than the S-curve.")],
        [("Quem treina o modelo e quem aprende a curva de tradução?", "Who trains the model and who learns the translation curve?"), ("`CalibratedClassifierCV(modelo, method='isotonic', cv=5).fit(X, y)`.", "`CalibratedClassifierCV(model, method='isotonic', cv=5).fit(X, y)`."), ("Calibrar com os mesmos dados que treinaram o modelo só confirma a confiança exagerada.", "Calibrating on the same data that trained the model only confirms the overconfidence.")],
        ("De 0,205 para perto de 0,165. A AUC quase não muda; o que mudou é que agora “0,9” quer dizer 9 em 10.", "From 0.205 to about 0.165. AUC barely changes; what changed is that “0.9” now means 9 in 10."),
        provas=_PROVA + '''from sklearn.naive_bayes import GaussianNB as _NB
from sklearn.metrics import brier_score_loss as _bs
_X, _y = _dados(8, 3000)
_c = calibrar(_NB(), _X[:2000], _y[:2000])
_b_cal = _bs(_y[2000:], _c.predict_proba(_X[2000:])[:, 1])
_b_cru = _bs(_y[2000:], _NB().fit(_X[:2000], _y[:2000]).predict_proba(_X[2000:])[:, 1])''',
        erradas=[("from sklearn.naive_bayes import GaussianNB\ndef calibrar(modelo, X, y):\n    return modelo.fit(X, y)", 2)],
        outras=['''from sklearn.calibration import CalibratedClassifierCV
def calibrar(modelo, X, y):
    c = CalibratedClassifierCV(estimator=modelo, cv=3, method="isotonic")
    c.fit(X, y)
    return c'''], pacotes=SK),
], ("**Calibrado** = quando diz 0,9, acontece 9 em 10. Confira com a **tabela de calibração** e o **Brier** (média de (p − y)²). A AUC só vê a ordem. `CalibratedClassifierCV` conserta o tamanho dos números; a **curva PR** diz a precisão que um recall exigido custa.", "**Calibrated** = when it says 0.9, it happens 9 in 10. Check with the **calibration table** and **Brier** (mean of (p − y)²). AUC only sees order. `CalibratedClassifierCV` fixes the size of the numbers; the **PR curve** tells what precision a required recall costs."))
