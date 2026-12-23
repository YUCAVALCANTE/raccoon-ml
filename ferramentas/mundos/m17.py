"""Mundo 17 · Robustness: perceber a mudança de distribuição, achar o atributo que mudou e decidir o que fazer."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"antigo": "old", "novo": "new", "turbidez": "turbidity", "oxigenio": "oxygen", "floracao": "bloom", "medir": "measure",
           "desvio_turbidez": "turbidity_offset", "risco": "risk", "comparacao": "comparison", "antes": "before", "depois": "after",
           "salto": "jump", "juntos": "combined", "periodo": "period", "detector": "detector", "culpado": "culprit",
           "corrigido": "corrected", "mudou": "changed", "auc_coluna": "column_auc", "x_novo": "X_new", "y_novo": "y_new"})

MUNDO = {"numero": "17", "nome": "Robustness", "lugar": "m17", "ato": 4,
         "titulo": P("Os sensores novos", "The new sensors"),
         "abertura": P("Um modelo bom ontem pode piorar hoje sem ninguém mexer no código: basta o mundo, ou o sensor, mudar.",
                       "A model that was good yesterday can get worse today without anyone touching the code: the world, or the sensor, just has to change."),
         "competencia": P("Detectar mudança de distribuição, achar o que mudou e decidir entre corrigir, retreinar e monitorar", "Detect distribution shift, find what changed and decide between fixing, retraining and monitoring")}

# Amostras de água antes e depois da troca dos sensores de turbidez (dados inventados).
DADOS = '''rng = np.random.default_rng(1)

def medir(n, desvio_turbidez):
    temperatura = rng.normal(27, 2, n)
    turbidez = rng.normal(20, 6, n)
    oxigenio = rng.normal(6, 1, n)
    risco = 0.8 * (temperatura - 27) + 0.25 * (turbidez - 20) - 0.9 * (oxigenio - 6)
    floracao = (risco + rng.normal(0, 1, n) > 1).astype(int)
    return pd.DataFrame({"temperatura": temperatura.round(1), "turbidez": (turbidez + desvio_turbidez).round(1),
                         "oxigenio": oxigenio.round(2), "floracao": floracao})

antigo = medir(240, 0)  # antes da troca dos sensores || before the sensor swap
novo = medir(60, 12)    # depois da troca: 60 amostras conferidas || after the swap: 60 checked samples
cols = ["temperatura", "turbidez", "oxigenio"]'''

LICOES = [
    licao(("Três jeitos de o mundo mudar", "Three ways the world changes"), 4, [
        ideia(("Generalizar é acertar o que vem depois", "Generalising is getting what comes next right"), [
            ("O teste diz quanto o modelo acerta em dados **parecidos com os do treino**. Essa promessa tem prazo de validade: se os dados que chegam mudam, a nota do teste deixa de valer.",
             "The test says how well the model does on data **like the training data**. That promise has an expiry date: if incoming data changes, the test score no longer holds."),
            ("Na estação, o modelo de floração de algas acertava 95% no teste. Em março trocamos os sensores de turbidez, e os alertas dispararam.",
             "At the station, the algal bloom model scored 95% on the test. In March we swapped the turbidity sensors, and the alerts went through the roof.")], quem="tavares",
            termo=(("Mudança de distribuição", "Distribution shift"), ("Quando os dados de uso deixam de seguir a mesma distribuição dos dados de treino.", "When the data in use no longer follows the same distribution as the training data."))),
        ideia(("Atributos, rótulos ou conceito", "Features, labels or concept"), [
            ("Dá para separar em três tipos. Cada um pede um remédio diferente, então vale saber qual está acontecendo.",
             "It splits into three kinds. Each one needs a different remedy, so it pays to know which is happening.")],
            tabela={"colunas": [P("tipo", "kind"), P("o que muda", "what changes"), P("exemplo na estação", "station example")],
                    "linhas": [[P("covariáveis (covariate shift)", "covariate shift"), P("os atributos X", "the features X"), P("o sensor novo lê a turbidez mais alta", "the new sensor reads turbidity higher")],
                               [P("rótulos (label shift)", "label shift"), P("a frequência de cada classe", "how often each class occurs"), P("na estação chuvosa há mais florações", "the rainy season has more blooms")],
                               [P("conceito (concept drift)", "concept drift"), P("a relação entre X e y", "the relationship between X and y"), P("uma alga nova floresce em água mais fria", "a new alga blooms in colder water")]],
                    "legenda": P("Os três tipos de mudança", "The three kinds of shift")}),
    ], [
        banca(("Que tipo de mudança é cada caso?", "Which kind of shift is each case?"),
              {"tipo": "classificar", "categorias": [{"id": "cov", "texto": P("Nos atributos", "In the features")}, {"id": "rot", "texto": P("Nos rótulos", "In the labels")}, {"id": "con", "texto": P("No conceito", "In the concept")}], "itens": [
                  {"texto": P("O termômetro novo marca 1,5 °C a mais na mesma água", "The new thermometer reads 1.5 °C higher in the same water"), "certa": "cov", "fb": P("O X mudou de escala; a relação real com a floração é a mesma.", "X changed scale; the real relationship with blooms is the same.")},
                  {"texto": P("O modelo foi treinado no inverno e agora recebe temperaturas de verão", "The model was trained in winter and now gets summer temperatures"), "certa": "cov", "fb": P("Os atributos foram para uma faixa que o treino quase não viu.", "The features moved into a range training barely saw.")},
                  {"texto": P("Num ano de chuva forte, as florações passam de 10% para 30% das amostras", "In a very rainy year, blooms go from 10% to 30% of samples"), "certa": "rot", "fb": P("A proporção das classes mudou.", "The class proportions changed.")},
                  {"texto": P("Uma espécie de alga invasora floresce com leituras que antes eram seguras", "An invasive alga species blooms at readings that used to be safe"), "certa": "con", "fb": P("O mesmo X agora leva a outro y: a regra mudou.", "The same X now leads to a different y: the rule changed.")},
                  {"texto": P("Os biólogos mudam o critério e passam a chamar de floração uma densidade menor", "The biologists change the criterion and call a lower density a bloom"), "certa": "con", "fb": P("A definição do rótulo mudou para o mesmo X: é mudança de conceito.", "The label's definition changed for the same X: that is concept drift.")}]},
              [("O que mudou: os números que chegam, quantas florações acontecem, ou o que os números significam?", "What changed: the numbers coming in, how many blooms happen, or what the numbers mean?"),
               ("Atributos: X muda, a regra não. Rótulos: muda a proporção das classes. Conceito: o mesmo X passa a dar outro y.", "Features: X changes, the rule does not. Labels: class proportions change. Concept: the same X now gives a different y."),
               ("Uma balança descalibrada é mudança nos atributos; uma epidemia que dobra os doentes, nos rótulos; um vírus novo com outros sintomas, no conceito.", "A miscalibrated scale is a feature shift; an epidemic doubling the sick is a label shift; a new virus with other symptoms is concept drift.")],
              ("Separar o tipo de mudança aponta o remédio: recalibrar, reajustar proporções ou reaprender a regra.", "Naming the kind of shift points to the remedy: recalibrate, readjust proportions or relearn the rule."),
              previsao=(("Um sensor que passa a ler tudo mais alto muda…", "A sensor that starts reading everything higher changes…"),
                        [("os atributos", "the features"), ("os rótulos", "the labels"), ("a relação entre X e y no mundo", "the relationship between X and y in the world")], 0,
                        ("A água é a mesma; só o número que chega ao modelo mudou.", "The water is the same; only the number reaching the model changed."))),
        escolha(("Os rótulos do período novo demoram semanas: um biólogo precisa conferir cada amostra. Qual mudança dá para perceber **antes** deles chegarem?", "Labels for the new period take weeks: a biologist must check every sample. Which shift can you notice **before** they arrive?"), [
            op("A mudança nos atributos, comparando os X de antes e de agora", "The shift in features, by comparing X from before and now", "Isso. Os atributos chegam na hora; dá para comparar as distribuições logo.", "Yes. Features arrive right away; you can compare distributions at once.", True),
            op("A mudança de conceito, porque ela altera a relação que o modelo aprendeu", "Concept drift, because it changes the relationship the model learned", "Ver se o mesmo X leva a outro y exige saber o y. Sem rótulos, ela fica escondida.", "Seeing whether the same X leads to another y requires knowing y. Without labels, it stays hidden."),
            op("A queda da acurácia, que dá para calcular com as previsões do próprio modelo", "The accuracy drop, which can be computed from the model's own predictions", "Acurácia compara previsão com o rótulo real. Sem rótulo, não há acurácia.", "Accuracy compares predictions with the real label. Without labels, there is no accuracy."),
            op("Nenhuma: qualquer tipo de mudança só aparece quando os rótulos chegam", "None: any kind of shift only shows up when the labels arrive", "Mudanças nos atributos aparecem sem rótulo nenhum, só olhando os X.", "Feature shifts show up without any labels, just by looking at X.")],
            [("Que parte dos dados chega primeiro: X ou y?", "Which part of the data arrives first: X or y?"),
             ("Sem y, só dá para comparar a distribuição dos X (e das previsões).", "Without y, you can only compare the distribution of X (and of the predictions)."),
             ("Antes de saber se os clientes novos pagam em dia, já dá para ver que eles são mais jovens que os antigos.", "Before knowing whether new customers pay on time, you can already see they are younger than the old ones.")],
            ("Os atributos são o primeiro alarme: compare os X assim que chegam. Mudança de conceito só aparece com rótulos.", "Features are the first alarm: compare X as soon as it arrives. Concept drift only shows up with labels.")),
        escolha(("Nina escreveu no relatório de junho: “o modelo tem 95% de acurácia”. O número veio do teste de janeiro. O que falta?", "Nina wrote in the June report: “the model has 95% accuracy”. The number came from January's test. What is missing?"), [
            op("Dizer que 95% vale para dados como os de janeiro e conferir junho", "Say 95% holds for January-like data, and check June", "Isso. O teste estima o desempenho na distribuição em que foi tirado.", "Yes. The test estimates performance on the distribution it was drawn from.", True),
            op("Nada: o teste foi usado uma vez só, então a estimativa continua válida para sempre", "Nothing: the test was used only once, so the estimate stays valid forever", "Usar o teste uma vez evita otimismo, mas não protege contra o mundo mudar.", "Using the test once avoids optimism, but does not protect against the world changing."),
            op("Recalcular a acurácia de janeiro com validação cruzada, que é mais confiável", "Recompute January's accuracy with cross-validation, which is more reliable", "Validação cruzada em janeiro continua medindo janeiro.", "Cross-validation on January still measures January."),
            op("Trocar a acurácia pela acurácia de treino, que usa mais exemplos e é mais estável", "Replace it with training accuracy, which uses more examples and is more stable", "Acurácia de treino é otimista e também é de janeiro.", "Training accuracy is optimistic and is also from January.")],
            [("Os dados de junho se parecem com os de janeiro?", "Does June's data look like January's?"),
             ("Toda métrica vale para a distribuição em que foi medida.", "Every metric holds for the distribution it was measured on."),
             ("Um mapa de trânsito de 2019 era ótimo em 2019; depois da ponte nova, precisa ser refeito.", "A 2019 traffic map was great in 2019; after the new bridge, it has to be redone.")],
            ("O teste estima o desempenho em dados como os do treino. Quando os dados mudam, a estimativa precisa ser medida de novo.", "The test estimates performance on data like the training data. When the data changes, the estimate has to be measured again.")),
    ], ("Mudança de distribuição: nos **atributos** (X), nos **rótulos** (proporção de y) ou no **conceito** (a relação X → y). Os atributos dá para vigiar sem rótulo.", "Distribution shift: in the **features** (X), in the **labels** (y proportions) or in the **concept** (the X → y relationship). Features can be watched without labels.")),

    licao(("Comparar o antes e o depois", "Comparing before and after"), 5, [
        ideia(("A régua dos desvios", "The standard deviation ruler"), [
            ("O primeiro teste é simples: para cada atributo, compare a média nova com a antiga, **em desvios-padrão do período antigo**. Assim, temperatura e turbidez ficam na mesma régua.",
             "The first test is simple: for each feature, compare the new mean with the old one, **in standard deviations of the old period**. That puts temperature and turbidity on the same ruler."),
            ("Um salto de 0.1 é ruído. Um salto de 2 desvios é outra coisa: o período novo mora numa região que o treino quase não viu.",
             "A jump of 0.1 is noise. A jump of 2 standard deviations is something else: the new period lives in a region training barely saw.")]),
        ideia(("O detector de período", "The period detector"), [
            ("Tenho uma ideia! Junto as amostras antigas (0) e novas (1) e treino um classificador para adivinhar de que período cada uma veio.",
             "I have an idea! I put the old (0) and new (1) samples together and train a classifier to guess which period each one came from."),
            ("Se ele não consegue (AUC perto de 0.5), os períodos se parecem. Se consegue (AUC perto de 1), algo mudou, e dá para descobrir qual atributo entrega o período.",
             "If it cannot (AUC near 0.5), the periods look alike. If it can (AUC near 1), something changed, and you can find which feature gives the period away.")], quem="nina",
            termo=(("AUC", "AUC"), ("Área sob a curva ROC: a chance de o modelo dar nota maior a um positivo do que a um negativo. 0.5 é chute; 1 separa tudo.", "Area under the ROC curve: the chance the model scores a positive above a negative. 0.5 is guessing; 1 separates everything."))),
    ], [
        numero(("No período antigo, a turbidez tinha média 20 NTU e desvio-padrão 6. No novo, a média é 32. De quantos **desvios-padrão** foi o salto?", "In the old period, turbidity had mean 20 NTU and standard deviation 6. In the new one, the mean is 32. How many **standard deviations** was the jump?"), 2,
               [("Primeiro a diferença das médias; depois, em que régua medir.", "First the difference in means; then, which ruler to measure it with."),
                ("Salto = (média nova − média antiga) / desvio-padrão antigo.", "Jump = (new mean − old mean) / old standard deviation."),
                ("Altura média 160 cm, desvio 8; um grupo com média 172 está (172 − 160) / 8 = 1.5 desvios acima.", "Mean height 160 cm, std 8; a group averaging 172 is (172 − 160) / 8 = 1.5 std above.")],
               ("(32 − 20) / 6 = 2 desvios-padrão. É um salto enorme: boa parte das leituras novas fica onde o treino tinha poucas.", "(32 − 20) / 6 = 2 standard deviations. A huge jump: many new readings sit where training had few."), tol=0.02, unidade=("desvios-padrão", "standard deviations"),
               erros=[(12, "Essa é a diferença em NTU. Divida pelo desvio-padrão para pôr na régua.", "That is the difference in NTU. Divide by the standard deviation to put it on the ruler."),
                      (0.5, "Você inverteu a divisão. É a diferença dividida pelo desvio.", "You flipped the division. It is the difference divided by the std.")]),
        escolha(("O detector de período deu AUC de **0.51** entre as amostras de 2025 e as de 2026. O que isso diz?", "The period detector got an AUC of **0.51** between 2025 and 2026 samples. What does that say?"), [
            op("Os X parecem iguais; mas o conceito pode ter mudado, e isso pede rótulos", "The X look alike; but the concept may have changed, which needs labels", "Isso. O detector só olha os atributos; ele não enxerga mudança na relação com y.", "Yes. The detector only looks at features; it cannot see a change in the relationship with y.", True),
            op("O detector está quebrado, porque um classificador de verdade sempre passa de 0.7", "The detector is broken, because a real classifier always beats 0.7", "AUC 0.5 é o resultado esperado quando não há o que separar.", "AUC 0.5 is the expected result when there is nothing to separate."),
            op("O modelo de floração continua com a mesma acurácia em 2026, garantido", "The bloom model keeps the same accuracy in 2026, guaranteed", "Atributos iguais não garantem: a relação com a floração pode ter mudado.", "Same features do not guarantee it: the relationship with blooms may have changed."),
            op("Houve uma mudança forte, já que a AUC ficou bem longe de 1", "There was a strong shift, since the AUC stayed far from 1", "É o contrário: longe de 1 e perto de 0.5 quer dizer que os períodos não se distinguem.", "The opposite: far from 1 and near 0.5 means the periods cannot be told apart.")],
            [("Qual é a AUC de quem chuta?", "What is the AUC of a random guess?"),
             ("AUC ≈ 0.5: o detector não distingue os períodos pelos X. Ele não vê y.", "AUC ≈ 0.5: the detector cannot tell the periods apart by X. It does not see y."),
             ("Se ninguém distingue as fotos de dois anos, as fotos são parecidas; isso não diz se as legendas mudaram.", "If nobody can tell two years' photos apart, the photos are alike; that says nothing about whether the captions changed.")],
            ("AUC perto de 0.5: sem sinal de mudança nos atributos. Perto de 1: mudança forte. Conceito só se vê com rótulos.", "AUC near 0.5: no sign of feature shift. Near 1: strong shift. Concept drift only shows with labels.")),
        escolha(("Agora o detector deu AUC **0.87**, e a turbidez sozinha já separa os períodos. Qual é o próximo passo?", "Now the detector got AUC **0.87**, and turbidity alone already separates the periods. What is the next step?"), [
            op("Comparar a turbidez antes e depois e checar o sensor", "Compare turbidity before and after and check the sensor", "Isso. O detector aponta onde olhar; a causa se descobre olhando os dados e o equipamento.", "Yes. The detector points where to look; the cause is found by looking at the data and the equipment.", True),
            op("Tirar a turbidez do modelo de floração na hora, já que ela é a culpada", "Drop turbidity from the bloom model right away, since it is to blame", "A turbidez ajuda a prever floração. Antes de jogar fora, entenda o que mudou nela.", "Turbidity helps predict blooms. Before throwing it away, understand what changed in it."),
            op("Aumentar o número de árvores do detector até a AUC chegar mais perto de 1", "Add trees to the detector until the AUC gets closer to 1", "O objetivo não é um detector melhor; é entender a mudança que ele já achou.", "The goal is not a better detector; it is understanding the shift it already found."),
            op("Comemorar, porque uma AUC alta quer dizer que o modelo de floração está ótimo", "Celebrate, because a high AUC means the bloom model is great", "Essa AUC é do detector de período. Alta aqui é má notícia para o modelo de floração.", "This AUC belongs to the period detector. High here is bad news for the bloom model.")],
            [("O detector diz o porquê da mudança, ou só onde ela está?", "Does the detector say why things changed, or only where?"),
             ("Detector de período aponta o atributo; a causa vem de investigar dados e equipamento.", "The period detector points at the feature; the cause comes from investigating data and equipment."),
             ("Um alarme de fumaça diz em que sala olhar, não o que está queimando.", "A smoke alarm tells you which room to check, not what is burning.")],
            ("AUC alta no detector é um alarme: olhe o atributo que ele aponta e procure a causa antes de mexer no modelo.", "A high detector AUC is an alarm: look at the feature it points to and find the cause before touching the model.")),
    ], ("Compare cada atributo em **desvios-padrão do período antigo**. Um **detector de período** com AUC perto de 0.5 não vê mudança nos X; perto de 1, aponta onde olhar.", "Compare each feature in **old-period standard deviations**. A **period detector** with AUC near 0.5 sees no shift in X; near 1, it points where to look.")),

    licao(("O detector em Python", "The detector in Python"), 6, [
        ideia(("Antes e depois em uma tabela", "Before and after in one table"), [
            ("Com o pandas, uma tabela com a média de antes, a de depois e o salto em desvios já mostra o que mudou.",
             "With pandas, a table with the before mean, the after mean and the jump in standard deviations already shows what changed.")],
            trecho=P('comparacao = pd.DataFrame({"antes": antigo.mean(), "depois": novo.mean()})\ncomparacao["salto"] = (comparacao["depois"] - comparacao["antes"]) / antigo.std()',
                     'comparison = pd.DataFrame({"before": old.mean(), "after": new.mean()})\ncomparison["jump"] = (comparison["after"] - comparison["before"]) / old.std()')),
        ideia(("O detector com cross_val_score", "The detector with cross_val_score"), [
            ("O detector é um classificador comum: o alvo é o período. `cross_val_score(..., scoring=\"roc_auc\")` dá a AUC em dados que ele não viu.",
             "The detector is an ordinary classifier: the target is the period. `cross_val_score(..., scoring=\"roc_auc\")` gives the AUC on data it has not seen."),
            ("Para achar o atributo, rode o detector com uma coluna de cada vez: a que sozinha separa os períodos é a que mudou.",
             "To find the feature, run the detector on one column at a time: the one that separates the periods on its own is the one that changed.")], quem="tavares",
            trecho=P('periodo = [0] * len(antigo) + [1] * len(novo)\ncross_val_score(detector, juntos, periodo, cv=5, scoring="roc_auc")',
                     'period = [0] * len(old) + [1] * len(new)\ncross_val_score(detector, combined, period, cv=5, scoring="roc_auc")')),
    ], [
        codigo(("Monte a tabela de antes e depois e calcule o salto de cada atributo em desvios-padrão do período antigo.", "Build the before-and-after table and compute each feature's jump in standard deviations of the old period."),
               '''import numpy as np
import pandas as pd

''' + DADOS + '''
comparacao = pd.DataFrame({"antes": antigo[cols].mean(), "depois": novo[cols].mean()})
comparacao["salto"] = (comparacao["depois"] - comparacao["antes"]) / antigo[cols].___()
mudou = comparacao["salto"].abs().___()
print(comparacao.round(2))
print("«o que mais mudou|what changed most»:", mudou)
plotar(cols, comparacao["salto"], tipo="barras", nome="«salto em desvios-padrão|jump in standard deviations»")''',
               '''import numpy as np
import pandas as pd

''' + DADOS + '''
comparacao = pd.DataFrame({"antes": antigo[cols].mean(), "depois": novo[cols].mean()})
comparacao["salto"] = (comparacao["depois"] - comparacao["antes"]) / antigo[cols].std()
mudou = comparacao["salto"].abs().idxmax()
print(comparacao.round(2))
print("«o que mais mudou|what changed most»:", mudou)
plotar(cols, comparacao["salto"], tipo="barras", nome="«salto em desvios-padrão|jump in standard deviations»")''',
               [('_perto(comparacao.loc["turbidez", "salto"], 2.197, 0.02)', "Divida a diferença das médias pelo desvio-padrão do período antigo: `antigo[cols].std()`.", "Divide the difference in means by the old period's standard deviation: `old[cols].std()`."),
                ('mudou == "turbidez"', "Para achar o nome da linha com o maior salto (em módulo), use `.idxmax()`.", "To find the name of the row with the largest jump (in absolute value), use `.idxmax()`."),
                ('len(_camadas) == 1', "Deixe as barras na prancha.", "Keep the bars on the board.")],
               [("O desvio-padrão de qual período serve de régua?", "Whose standard deviation serves as the ruler?"),
                ("`antigo[cols].std()` dá o desvio de cada coluna. `idxmax()` devolve o rótulo do maior valor; `argmax()` devolveria só a posição.", "`old[cols].std()` gives each column's std. `idxmax()` returns the label of the largest value; `argmax()` would return only the position."),
                ("Para o menor salto: `comparacao[\"salto\"].abs().idxmin()`.", "For the smallest jump: `comparison[\"jump\"].abs().idxmin()`.")],
               ("Turbidez saltou 2.2 desvios; temperatura e oxigênio mal se mexeram. A suspeita recai sobre os sensores novos.", "Turbidity jumped 2.2 standard deviations; temperature and oxygen barely moved. Suspicion falls on the new sensors."),
               pacotes=["pandas"], pecas=["std", "mean", "idxmax", "max"],
               painel={"eixos": {"x": P("atributo", "feature"), "y": P("salto (desvios-padrão)", "jump (standard deviations)")}}),
        codigo(("Treine o detector de período: rotule as amostras antigas com 0 e as novas com 1, meça a AUC com todas as colunas e depois com uma de cada vez.", "Train the period detector: label old samples 0 and new ones 1, measure the AUC with all columns and then with one at a time."),
               '''import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score

''' + DADOS + '''
juntos = pd.concat([antigo[cols], novo[cols]])
periodo = [0] * len(antigo) + [___] * len(novo)
detector = RandomForestClassifier(n_estimators=30, random_state=0)

auc = cross_val_score(detector, juntos, periodo, cv=5, scoring="___").mean()
print("«AUC com todas as colunas|AUC with all columns»:", round(auc, 3))
auc_coluna = {}
for c in cols:
    auc_coluna[c] = cross_val_score(detector, juntos[[c]], periodo, cv=5, scoring="roc_auc").mean()
print({c: round(float(v), 3) for c, v in auc_coluna.items()})
plotar(cols, [auc_coluna[c] for c in cols], tipo="barras", nome="«AUC de cada coluna|AUC per column»")''',
               '''import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score

''' + DADOS + '''
juntos = pd.concat([antigo[cols], novo[cols]])
periodo = [0] * len(antigo) + [1] * len(novo)
detector = RandomForestClassifier(n_estimators=30, random_state=0)

auc = cross_val_score(detector, juntos, periodo, cv=5, scoring="roc_auc").mean()
print("«AUC com todas as colunas|AUC with all columns»:", round(auc, 3))
auc_coluna = {}
for c in cols:
    auc_coluna[c] = cross_val_score(detector, juntos[[c]], periodo, cv=5, scoring="roc_auc").mean()
print({c: round(float(v), 3) for c, v in auc_coluna.items()})
plotar(cols, [auc_coluna[c] for c in cols], tipo="barras", nome="«AUC de cada coluna|AUC per column»")''',
               [('sum(periodo) == 60', "As amostras novas recebem o rótulo 1: `[1] * len(novo)`.", "New samples get label 1: `[1] * len(new)`."),
                ('_usa(_codigo, "roc_auc")', "A métrica do detector é a AUC: `scoring=\"roc_auc\"`.", "The detector's metric is AUC: `scoring=\"roc_auc\"`."),
                ('_perto(auc, 0.870, 0.02)', "A AUC com todas as colunas deveria dar cerca de 0.87.", "The AUC with all columns should be about 0.87."),
                ('max(auc_coluna, key=auc_coluna.get) == "turbidez"', "Não mude o laço das colunas.", "Do not change the column loop."),
                ('len(_camadas) == 1', "Deixe as barras na prancha.", "Keep the bars on the board.")],
               [("Que rótulo diferencia uma amostra nova de uma antiga? E qual nome a AUC tem no scikit-learn?", "Which label tells a new sample from an old one? And what is AUC called in scikit-learn?"),
                ("Antigas são 0, novas são 1. A métrica é `\"roc_auc\"`.", "Old ones are 0, new ones are 1. The metric is `\"roc_auc\"`."),
                ("Para medir acurácia em vez de AUC, seria `scoring=\"accuracy\"`. Aqui as classes são desiguais (240 contra 60), e a AUC não se ilude com isso.", "To measure accuracy instead of AUC, it would be `scoring=\"accuracy\"`. Here the classes are uneven (240 against 60), and AUC is not fooled by that.")],
               ("AUC de 0.87: os períodos se distinguem. Sozinha, a turbidez já separa; temperatura e oxigênio ficam perto de 0.5, o chute.", "AUC of 0.87: the periods can be told apart. Turbidity alone already separates them; temperature and oxygen stay near 0.5, a guess."),
               pacotes=["sklearn"], pecas=["1", "0", '"roc_auc"', '"accuracy"'],
               painel={"eixos": {"x": P("atributo", "feature"), "y": P("AUC do detector", "detector AUC")}}),
        escolha(("Dr. Tavares quer um plano para não ser pego de surpresa de novo. Qual é o melhor?", "Dr. Tavares wants a plan so the station is not caught off guard again. Which is best?"), [
            op("Comparar os atributos toda semana e, quando houver rótulos, medir contra a baseline", "Compare features weekly and, once labels arrive, score against the baseline", "Isso: vigia os X sem esperar, confirma com rótulos e tem uma régua para decidir quando retreinar.", "Yes: it watches X without waiting, confirms with labels and has a bar for deciding when to retrain.", True),
            op("Retreinar o modelo todo dia, automaticamente, com o que chegar, sem olhar mais nada", "Retrain the model every day, automatically, on whatever arrives, looking at nothing else", "Sem olhar, um sensor quebrado vira dado de treino, e ninguém percebe.", "Without looking, a broken sensor becomes training data, and nobody notices."),
            op("Acompanhar a acurácia de treino a cada mês e agir quando ela cair abaixo de 90%", "Track training accuracy monthly and act when it falls below 90%", "Acurácia de treino é sobre dados antigos. Ela não muda quando o mundo muda.", "Training accuracy is about old data. It does not move when the world changes."),
            op("Esperar as reclamações dos pescadores, que são o sinal mais confiável de problema", "Wait for complaints from fishers, the most reliable sign of trouble", "Reclamação chega tarde, depois do prejuízo. Os atributos avisam antes.", "Complaints arrive late, after the damage. The features warn earlier.")],
            [("O que dá para vigiar já, e o que só depois dos rótulos?", "What can be watched now, and what only after labels?"),
             ("Monitorar: X sem rótulo, desempenho com rótulo, uma régua (baseline) e um gatilho para agir.", "Monitoring: X without labels, performance with labels, a bar (baseline) and a trigger to act."),
             ("Um carro tem o painel (sinais na hora) e a revisão (medida completa de tempos em tempos).", "A car has the dashboard (instant signals) and the service check (a full measurement from time to time).")],
            ("Monitorar é vigiar os atributos sem esperar, confirmar com rótulos e decidir retreinar com uma régua clara.", "Monitoring is watching features without waiting, confirming with labels and deciding to retrain against a clear bar.")),
    ], ("`(novo.mean() - antigo.mean()) / antigo.std()` mostra o salto de cada atributo. O detector de período usa `cross_val_score(..., scoring=\"roc_auc\")`, com todas as colunas e uma de cada vez.", "`(new.mean() - old.mean()) / old.std()` shows each feature's jump. The period detector uses `cross_val_score(..., scoring=\"roc_auc\")`, with all columns and one at a time.")),
]

DESAFIO = licao(("Os sensores novos", "The new sensors"), 9, [
    ideia(("Alertas demais", "Too many alerts"), [
        ("Desde a troca dos sensores de turbidez, o alerta de floração toca quase todo dia. Os biólogos conferiram 60 amostras do período novo.",
         "Since the turbidity sensors were swapped, the bloom alert goes off almost every day. The biologists checked 60 samples from the new period."),
        ("Quero três números: a acurácia de antes, a de agora, e o atributo culpado. E, se der, uma correção que não dependa de esperar meses de rótulos novos.",
         "I want three numbers: accuracy before, accuracy now, and the culprit feature. And, if possible, a fix that does not mean waiting months for new labels.")], quem="tavares"),
], [
    codigo(("Meça a acurácia do modelo no teste antigo e nas 60 amostras novas, ache o atributo que mais saltou e teste a correção do fabricante.", "Measure the model's accuracy on the old test and on the 60 new samples, find the feature that jumped most and try the manufacturer's correction."),
           '''import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

''' + DADOS + '''
x_treino, x_teste, y_treino, y_teste = train_test_split(antigo[cols], antigo["floracao"], test_size=0.25, random_state=0, stratify=antigo["floracao"])
modelo = LogisticRegression(max_iter=1000).fit(x_treino, y_treino)
x_novo, y_novo = novo[cols], novo["floracao"]

acc_antes = modelo.score(x_teste, y_teste)
acc_depois = modelo.score(___, ___)
base_depois = max(y_novo.mean(), 1 - y_novo.mean())
salto = (x_novo.mean() - x_treino.mean()) / x_treino.std()
culpado = salto.abs().___()

# ficha do fabricante: o sensor novo lê 12 NTU a mais na mesma água || manufacturer sheet: the new sensor reads 12 NTU higher in the same water
corrigido = x_novo.copy()
corrigido["turbidez"] = corrigido["turbidez"] - 12
acc_corrigido = modelo.score(corrigido, y_novo)

print("«antes|before»:", round(acc_antes, 3), "| «agora|now»:", round(acc_depois, 3), "| baseline «agora|now»:", round(base_depois, 3))
print("«culpado|culprit»:", culpado, "| «corrigido|corrected»:", round(acc_corrigido, 3))
plotar(["«antes|before»", "«agora|now»", "«corrigido|corrected»", "baseline"], [acc_antes, acc_depois, acc_corrigido, base_depois], tipo="barras", nome="«acurácia|accuracy»")''',
           '''import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

''' + DADOS + '''
x_treino, x_teste, y_treino, y_teste = train_test_split(antigo[cols], antigo["floracao"], test_size=0.25, random_state=0, stratify=antigo["floracao"])
modelo = LogisticRegression(max_iter=1000).fit(x_treino, y_treino)
x_novo, y_novo = novo[cols], novo["floracao"]

acc_antes = modelo.score(x_teste, y_teste)
acc_depois = modelo.score(x_novo, y_novo)
base_depois = max(y_novo.mean(), 1 - y_novo.mean())
salto = (x_novo.mean() - x_treino.mean()) / x_treino.std()
culpado = salto.abs().idxmax()

# ficha do fabricante: o sensor novo lê 12 NTU a mais na mesma água || manufacturer sheet: the new sensor reads 12 NTU higher in the same water
corrigido = x_novo.copy()
corrigido["turbidez"] = corrigido["turbidez"] - 12
acc_corrigido = modelo.score(corrigido, y_novo)

print("«antes|before»:", round(acc_antes, 3), "| «agora|now»:", round(acc_depois, 3), "| baseline «agora|now»:", round(base_depois, 3))
print("«culpado|culprit»:", culpado, "| «corrigido|corrected»:", round(acc_corrigido, 3))
plotar(["«antes|before»", "«agora|now»", "«corrigido|corrected»", "baseline"], [acc_antes, acc_depois, acc_corrigido, base_depois], tipo="barras", nome="«acurácia|accuracy»")''',
           [('_perto(acc_depois, 0.5333, 0.01)', "A acurácia de agora se mede nas amostras novas, com os rótulos dos biólogos: `modelo.score(x_novo, y_novo)`.", "Accuracy now is measured on the new samples, with the biologists' labels: `model.score(X_new, y_new)`."),
            ('culpado == "turbidez"', "O culpado é o atributo com o maior salto em módulo: `salto.abs().idxmax()`.", "The culprit is the feature with the largest absolute jump: `jump.abs().idxmax()`."),
            ('_perto(acc_antes, 0.95, 0.01) and _perto(acc_corrigido, 0.8833, 0.01)', "Não mude o treino nem a correção.", "Do not change the training or the correction."),
            ('len(_camadas) == 1', "Deixe as barras na prancha.", "Keep the bars on the board.")],
           [("Quais dados representam “agora”, e quem tem os rótulos deles?", "Which data represents “now”, and who has its labels?"),
            ("`modelo.score(X, y)` com `x_novo, y_novo`. Para o nome do maior valor de uma Series: `idxmax()`.", "`model.score(X, y)` with `X_new, y_new`. For the name of a Series' largest value: `idxmax()`."),
            ("Se o culpado fosse o menor salto, seria `salto.abs().idxmin()`; e a acurácia antiga é `modelo.score(x_teste, y_teste)`.", "If the culprit were the smallest jump, it would be `jump.abs().idxmin()`; and the old accuracy is `model.score(X_test, y_test)`.")],
           ("De 95% para 53%, abaixo até da baseline de agora (72%). A turbidez saltou 2.3 desvios. Com a correção do fabricante, o mesmo modelo volta a 88%, sem retreinar.",
            "From 95% to 53%, below even the current baseline (72%). Turbidity jumped 2.3 standard deviations. With the manufacturer's correction, the same model is back to 88%, without retraining."),
           pacotes=["sklearn"], pecas=["x_novo, y_novo", "x_teste, y_teste", "idxmax", "max"],
           painel={"eixos": {"x": P("situação", "situation"), "y": P("acurácia", "accuracy")}}),
    banca(("Ponha em ordem a resposta da estação a uma mudança de distribuição.", "Put the station's response to a distribution shift in order."),
          {"tipo": "ordenar", "cartoes": [
              {"texto": P("Perceber o sinal: alertas demais e atributos fora do normal", "Notice the signal: too many alerts and features out of range"), "fb": P("O monitoramento dos X dá o primeiro aviso.", "Monitoring X gives the first warning.")},
              {"texto": P("Confirmar a queda com amostras rotuladas do período novo", "Confirm the drop with labelled samples from the new period"), "fb": P("Sem rótulos, é suspeita; com eles, é medida.", "Without labels it is suspicion; with them it is a measurement.")},
              {"texto": P("Achar o atributo que mudou e a causa no equipamento", "Find the feature that changed and its cause in the equipment"), "fb": P("Comparação de médias e detector de período apontam a turbidez; a ficha do sensor explica.", "Mean comparison and the period detector point to turbidity; the sensor sheet explains it.")},
              {"texto": P("Corrigir a causa ou retreinar com dados do período novo", "Fix the cause or retrain with new-period data"), "fb": P("Recalibrar quando a causa é conhecida; retreinar quando o mundo mudou de verdade.", "Recalibrate when the cause is known; retrain when the world really changed.")},
              {"texto": P("Medir de novo contra a baseline e seguir monitorando", "Measure again against the baseline and keep monitoring", ), "fb": P("A correção também precisa provar que funciona, e o mundo pode mudar outra vez.", "The fix also has to prove it works, and the world may change again.")}]},
          [("Dá para corrigir antes de saber o que mudou?", "Can you fix it before knowing what changed?"),
           ("Sinal, confirmação com rótulos, causa, remédio, nova medida e monitoramento.", "Signal, confirmation with labels, cause, remedy, new measurement and monitoring."),
           ("No médico: sintoma, exame, diagnóstico, tratamento, retorno.", "At the doctor: symptom, test, diagnosis, treatment, follow-up.")],
          ("Mudança de distribuição se trata como um diagnóstico: sinal, confirmação, causa, remédio e acompanhamento.", "Distribution shift is handled like a diagnosis: signal, confirmation, cause, remedy and follow-up.")),
    escolha(("O que a estação faz agora com o modelo de floração?", "What does the station do now with the bloom model?"), [
        op("Corrigir a turbidez nova já e retreinar quando houver mais rótulos novos, vigiando", "Correct new turbidity now, retrain once more new labels exist, and keep watching", "Isso: a correção resolve a causa conhecida hoje, e o retreino e o monitoramento cobrem o que a ficha não explica.", "Yes: the correction fixes today's known cause, and retraining and monitoring cover what the sheet does not explain.", True),
        op("Retreinar já, só com as 60 amostras novas, e descartar os dados antigos de vez", "Retrain now, on the 60 new samples only, and discard the old data for good", "60 amostras é pouco, e os dados antigos ainda valem depois de convertidos para a mesma escala.", "60 samples is little, and the old data is still useful once converted to the same scale."),
        op("Tirar a turbidez do modelo, porque um atributo que muda não é confiável", "Drop turbidity from the model, because a feature that changes is not reliable", "A turbidez ajuda a prever floração; o problema era a escala do sensor, que tem conserto.", "Turbidity helps predict blooms; the problem was the sensor's scale, which can be fixed."),
        op("Manter o modelo como está, porque ele acertou 95% no teste e o teste não mente", "Keep the model as it is, because it scored 95% on the test and the test does not lie", "O teste mediu o período antigo. Agora ele acerta 53%, menos que a baseline.", "The test measured the old period. Now it scores 53%, less than the baseline.")],
        [("A causa é conhecida? E ela explica tudo para sempre?", "Is the cause known? And does it explain everything forever?"),
         ("Causa conhecida: corrija na entrada. Para o resto: mais rótulos, retreino e monitoramento.", "Known cause: fix it at the input. For the rest: more labels, retraining and monitoring."),
         ("Se a balança da padaria passou a marcar 50 g a mais, primeiro você desconta os 50 g; depois manda calibrar e confere toda semana.", "If the bakery scale started reading 50 g more, first you subtract the 50 g; then you get it calibrated and check every week.")],
        ("Quando o mundo muda: meça de novo, ache a causa, corrija o que dá para corrigir, retreine quando houver dados e não pare de monitorar.", "When the world changes: measure again, find the cause, fix what can be fixed, retrain when there is data and never stop monitoring.")),
], ("Um modelo validado vale para o mundo em que foi validado. Vigie os atributos, confirme com rótulos, ache a causa e decida entre corrigir e retreinar.", "A validated model holds for the world it was validated in. Watch the features, confirm with labels, find the cause and decide between fixing and retraining."))
DESAFIO["entrega"] = P("A turbidez dos sensores novos agora é convertida antes de entrar no modelo, e um painel compara os atributos toda semana. O alerta de floração voltou a ser levado a sério.",
                       "Turbidity from the new sensors is now converted before entering the model, and a dashboard compares the features every week. The bloom alert is taken seriously again.")
