"""Mundo 10 · Dimensions: PCA (direções de variância, variância explicada), padronizar antes, PCA como passo, maldição da dimensão. Fecha o Ato 2."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"causas": "causes", "cargas": "loadings", "unidades": "units", "acumulada": "cumulative", "acum_bruto": "raw_cumulative", "pca_bruto": "pca_raw",
           "k_bruto": "k_raw", "resumo": "summary", "com_escala": "scaled", "sem_escala": "unscaled", "projecao": "projection", "proporcoes": "ratios",
           "n80": "n80", "ruido": "noise", "acc_com": "acc_scaled", "acc_sem": "acc_unscaled"})

MUNDO = {"numero": "10", "nome": "Dimensions", "lugar": "m10", "ato": 2,
         "titulo": P("Poucas direções que importam", "A few directions that matter"),
         "abertura": P("Quarenta medições por amostra, e a maioria conta a mesma história. O PCA acha as poucas direções em que os dados realmente variam.", "Forty measurements per sample, and most of them tell the same story. PCA finds the few directions in which the data really varies."),
         "competencia": P("Padronizar os dados e usar PCA para reduzir dimensões sem perder o essencial", "Scale data and use PCA to reduce dimensions without losing what matters")}

LICOES = [
    licao(("Para onde os dados se espalham", "Where the data spreads"), 4, [
        ideia(("Duas medições que andam juntas", "Two measurements that move together"), [
            ("Folha comprida costuma ser folha larga. No gráfico de comprimento por largura, os pontos formam uma nuvem esticada na diagonal. Quase toda a variação está numa direção só: “tamanho da folha”.",
             "A long leaf is usually a wide leaf. On a length-by-width chart, the points form a cloud stretched along the diagonal. Almost all the variation lies in one direction: “leaf size”."),
            ("O **PCA** (análise de componentes principais) acha essas direções. A primeira componente aponta para onde os dados mais se espalham; a segunda, perpendicular a ela, para onde sobra mais espalhamento; e assim por diante.",
             "**PCA** (principal component analysis) finds those directions. The first component points where the data spreads the most; the second, perpendicular to it, where the most spread is left; and so on.")],
            termo=(("Componente principal", "Principal component"), ("Uma direção nova, combinação das medições originais, ao longo da qual os dados variam muito. Elas vêm em ordem: da que mais varia à que menos varia.", "A new direction, a combination of the original measurements, along which the data varies a lot. They come in order: from the one that varies most to the one that varies least."))),
        ideia(("Variância explicada", "Explained variance"), [
            ("Cada componente explica uma fração da variação total. Somadas, todas explicam 100%. Se as duas primeiras já explicam 95%, dá para trocar muitas colunas por duas, perdendo pouco.",
             "Each component explains a share of the total variation. All together, they explain 100%. If the first two already explain 95%, you can swap many columns for two, losing little."),
            ("Então o PCA escolhe as melhores colunas e joga as outras fora?", "So PCA picks the best columns and throws the others away?"),
            ("Não: cada componente mistura **todas** as colunas, com pesos. Nenhuma medição é descartada; elas são recombinadas.", "No: each component mixes **all** the columns, with weights. No measurement is thrown away; they are recombined.")], quem="nina"),
    ], [
        escolha(("O que é a **primeira componente principal**?", "What is the **first principal component**?"), [
            op("A direção, misturando as medições, em que os dados mais se espalham", "The direction, mixing the measurements, in which the data spreads the most", "Isso: uma combinação das colunas, escolhida pela variância.", "Yes: a combination of the columns, chosen by variance.", True),
            op("A coluna original de maior variância", "The original column with the most variance", "O PCA não escolhe colunas: ele cria direções novas que misturam todas.", "PCA does not pick columns: it creates new directions that mix all of them."),
            op("A coluna mais parecida com o alvo, que o PCA encontra comparando com os rótulos", "The column most similar to the target, which PCA finds by comparing with the labels", "O PCA nem olha o alvo. Ele só vê como os atributos variam.", "PCA does not even look at the target. It only sees how the features vary."),
            op("A média de todas as medições de cada amostra, calculada antes de qualquer modelo", "The mean of all of a sample's measurements, computed before any model", "Média simples dá o mesmo peso a tudo. A componente usa pesos que seguem a variância.", "A plain mean weighs everything equally. The component uses weights that follow the variance.")],
            [("O PCA cria colunas novas ou escolhe entre as antigas?", "Does PCA create new columns or choose among the old ones?"), ("Componente = combinação com pesos de todas as medições, na direção de maior variância. Sem usar o alvo.", "Component = a weighted combination of all measurements, in the direction of greatest variance. Without using the target."), ("Altura e peso de pessoas viram uma direção “tamanho do corpo”, que mistura as duas.", "People's height and weight become one “body size” direction, which mixes both.")],
            ("PC1 é a direção de maior variância, uma mistura das colunas. O PCA não usa o alvo.", "PC1 is the direction of greatest variance, a mix of the columns. PCA does not use the target.")),
        numero(("PCA em três medições de folha: as componentes têm variâncias 6, 3 e 1. Que porcentagem da variação as **duas primeiras** explicam juntas?", "PCA on three leaf measurements: the components have variances 6, 3 and 1. What percentage of the variation do the **first two** explain together?"), 90,
               [("Qual é a variância total?", "What is the total variance?"), ("Fração explicada = variância das componentes escolhidas ÷ variância total.", "Explained share = variance of the chosen components ÷ total variance."), ("Variâncias 8 e 2: a primeira explica 8 / 10 = 80%.", "Variances 8 and 2: the first explains 8 / 10 = 80%.")],
               ("(6 + 3) / 10 = 90%. Duas direções guardam quase tudo; a terceira é quase só ruído.", "(6 + 3) / 10 = 90%. Two directions keep almost everything; the third is mostly noise."), tol=0.5, unidade=("%", "%"),
               erros=[(60, "Essa é só a primeira (6 / 10). Some a segunda.", "That is only the first (6 / 10). Add the second."), (9, "Essa é a soma das variâncias. Divida pelo total, 10.", "That is the sum of the variances. Divide by the total, 10."), (0.9, "Certo como fração. Escreva em porcentagem: 90.", "Right as a fraction. Write it as a percentage: 90.")]),
        escolha(("Comprimento e largura das folhas andam quase juntos, numa nuvem bem fina na diagonal. O que o PCA vai mostrar?", "Leaf length and width move almost together, in a thin cloud along the diagonal. What will PCA show?"), [
            op("A primeira componente explica quase toda a variação; a segunda, quase nada", "The first component explains almost all the variation; the second, almost nothing", "Isso: nuvem fina na diagonal é praticamente uma direção só.", "Yes: a thin diagonal cloud is practically a single direction.", True),
            op("As duas componentes explicam 50% cada, porque comprimento e largura entram com o mesmo peso", "The two components explain 50% each, because length and width come in with the same weight", "Peso igual na mistura não quer dizer variância igual. A nuvem fina varia numa direção só.", "Equal weights in the mix do not mean equal variance. A thin cloud varies in one direction only."),
            op("A primeira componente vai ser o comprimento, e a segunda vai ser a largura, nessa ordem", "The first component will be length, and the second will be width, in that order", "As componentes misturam as duas. A primeira é algo como “tamanho”.", "Components mix both. The first is something like “size”."),
            op("Nada útil: o PCA exige medições sem relação", "Nothing useful: PCA needs unrelated measurements", "É o contrário: PCA brilha justamente quando as medições andam juntas.", "It is the opposite: PCA shines precisely when measurements move together.")],
            [("Se você souber o comprimento, já sabe mais ou menos a largura?", "If you know the length, do you roughly know the width already?"), ("Medições correlacionadas concentram a variação em poucas componentes.", "Correlated measurements concentrate variation in a few components."), ("Temperatura em °C e em °F: duas colunas, uma informação. O PCA junta as duas numa componente com 100%.", "Temperature in °C and in °F: two columns, one piece of information. PCA merges them into one component with 100%.")],
            ("Medições que andam juntas viram uma componente forte. É aí que o PCA economiza colunas.", "Measurements that move together become one strong component. That is where PCA saves columns.")),
    ], ("O **PCA** acha direções novas (misturas das colunas) em ordem de variância. A **variância explicada** diz quanto cada uma guarda; poucas componentes podem guardar quase tudo.", "**PCA** finds new directions (mixes of the columns) in order of variance. **Explained variance** says how much each one keeps; a few components can keep almost everything.")),

    licao(("Padronize antes", "Standardise first"), 5, [
        ideia(("Unidades enganam o PCA", "Units fool PCA"), [
            ("O PCA persegue variância. Condutividade em µS/cm varia em milhares; pH varia em décimos. Sem padronizar, a primeira componente vira “condutividade” e explica 99%, só por causa da unidade.",
             "PCA chases variance. Conductivity in µS/cm varies by thousands; pH varies by tenths. Without standardising, the first component becomes “conductivity” and explains 99%, just because of the unit."),
            ("Padronize antes (`StandardScaler`), e ajuste escalonador e PCA **só no treino**, num pipeline. Depois, treino, validação e teste passam pela mesma transformação.",
             "Standardise first (`StandardScaler`), and fit the scaler and PCA **on training only**, in a pipeline. Then training, validation and test go through the same transformation.")], quem="tavares"),
        ideia(("A maldição da dimensão", "The curse of dimensionality"), [
            ("Com muitas medições, o espaço fica enorme e os pontos ficam longe uns dos outros. Para cobrir o espaço com a mesma densidade, os dados precisariam crescer exponencialmente.",
             "With many measurements, the space becomes huge and points end up far from each other. To cover the space with the same density, the data would have to grow exponentially."),
            ("Pior: em dimensão alta, o vizinho mais perto e o mais longe ficam quase à mesma distância. kNN, k-means e SVM, que vivem de distância, sofrem. Reduzir dimensões ajuda.",
             "Worse: in high dimensions, the nearest and the farthest neighbour end up at almost the same distance. kNN, k-means and SVMs, which live on distance, suffer. Reducing dimensions helps.")],
            termo=(("Maldição da dimensão", "Curse of dimensionality"), ("Conjunto de problemas que aparecem com muitas dimensões: dados esparsos, distâncias parecidas, necessidade de muito mais exemplos.", "A set of problems that show up with many dimensions: sparse data, similar distances, the need for far more examples."))),
    ], [
        banca(("Coloque em ordem os passos para usar PCA antes de um classificador.", "Put in order the steps for using PCA before a classifier."),
              {"tipo": "ordenar", "cartoes": [
                  {"texto": P("Separar treino, validação e teste", "Split training, validation and test"), "fb": P("Primeiro a separação: nada pode aprender com validação e teste.", "First the split: nothing may learn from validation and test.")},
                  {"texto": P("Ajustar o `StandardScaler` no treino", "Fit the `StandardScaler` on training data"), "fb": P("Média e desvio vêm só do treino.", "Mean and deviation come from training only.")},
                  {"texto": P("Ajustar o PCA no treino padronizado e olhar a variância explicada", "Fit PCA on the standardised training data and look at explained variance"), "fb": P("As direções também são aprendidas só no treino.", "The directions are also learned on training only.")},
                  {"texto": P("Escolher quantas componentes manter, pela variância ou pela validação", "Choose how many components to keep, by variance or by validation"), "fb": P("A escolha usa treino e validação, nunca o teste.", "The choice uses training and validation, never the test.")},
                  {"texto": P("Transformar o teste com o mesmo escalonador e o mesmo PCA, uma vez, no fim", "Transform the test set with the same scaler and the same PCA, once, at the end"), "fb": P("O teste passa pela mesma transformação, sem reajuste.", "The test goes through the same transformation, with no refitting.")}]},
              [("O que pode ver o teste, e quando?", "What may see the test set, and when?"), ("Tudo que aprende (escalonador, PCA, modelo) se ajusta no treino. Validação escolhe. Teste confirma no fim.", "Everything that learns (scaler, PCA, model) is fitted on training. Validation chooses. The test confirms at the end."), ("Com o SVM foi igual: `make_pipeline(StandardScaler(), SVC())` ajustado em `x_treino`.", "It was the same with the SVM: `make_pipeline(StandardScaler(), SVC())` fitted on `X_train`.")],
              ("O PCA é um passo do pipeline como outro qualquer: aprende no treino e só transforma o resto.", "PCA is a pipeline step like any other: it learns on training and only transforms the rest."),
              previsao=(("Antes de ordenar: ajustar o PCA nos dados todos, teste incluso, é vazamento?", "Before ordering: is fitting PCA on all the data, test included, leakage?"),
                        [("Sim: as direções aprenderiam com o teste", "Yes: the directions would learn from the test"), ("Não: o PCA não usa o alvo, então não vaza", "No: PCA does not use the target, so it cannot leak"), ("Só se o teste for maior que o treino", "Only if the test set is larger than training")], 0,
                        ("Mesmo sem olhar o alvo, o PCA aprende médias e direções. Se elas vêm do teste, o teste deixa de ser novidade.", "Even without looking at the target, PCA learns means and directions. If they come from the test, the test is no longer new."))),
        numero(("Para pegar uma faixa de 10% do alcance de **cada** medição, num espaço de 3 medições, que porcentagem do espaço essa caixa cobre?", "To take a band of 10% of the range of **each** measurement, in a space of 3 measurements, what percentage of the space does that box cover?"), 0.1,
               [("Em uma medição, a faixa cobre 10%. E em duas?", "With one measurement, the band covers 10%. And with two?"), ("Volume da caixa = produto das frações de cada eixo: 0,1 × 0,1 × 0,1.", "Box volume = product of each axis's fraction: 0.1 × 0.1 × 0.1."), ("Em 2 medições: 0,1 × 0,1 = 0,01, ou 1% do espaço.", "With 2 measurements: 0.1 × 0.1 = 0.01, or 1% of the space.")],
               ("0,1³ = 0,001 = 0,1%. Com 40 medições seria 10⁻⁴⁰: nenhum ponto cai perto de outro. É a maldição da dimensão.", "0.1³ = 0.001 = 0.1%. With 40 measurements it would be 10⁻⁴⁰: no point lands near another. That is the curse of dimensionality."), tol=0.001, unidade=("%", "%"),
               erros=[(30, "Você somou os 10% de cada eixo. O volume multiplica.", "You added up 10% per axis. Volume multiplies."), (10, "Isso vale para uma medição só. Com três, multiplique.", "That holds for a single measurement. With three, multiply."), (0.001, "Certo como fração. Em porcentagem: 0,1.", "Right as a fraction. As a percentage: 0.1.")]),
        escolha(("A Nina tem 60 amostras com 40 medições e um kNN que vai mal na validação. Qual explicação faz mais sentido?", "Nina has 60 samples with 40 measurements and a kNN that does badly on validation. Which explanation makes the most sense?"), [
            op("Muitas dimensões e poucas amostras: as distâncias ficam parecidas e o “vizinho” perde sentido", "With so many dimensions and few samples, distances look alike and the “neighbour” loses meaning", "Isso: reduzir dimensões (PCA) ou juntar dados costuma ajudar.", "Yes: reducing dimensions (PCA) or getting more data usually helps.", True),
            op("O kNN precisa de mais medições por amostra; com 80 colunas em vez de 40 ele passaria a acertar", "kNN needs more measurements per sample; with 80 columns instead of 40 it would start getting it right", "Mais colunas pioram a maldição: o espaço fica ainda mais vazio.", "More columns make the curse worse: the space gets even emptier."),
            op("O problema é o k: com qualquer número de dimensões, basta trocar k = 5 por k = 1", "The problem is k: with any number of dimensions, just switch k = 5 for k = 1", "k = 1 fica ainda mais sensível ao ruído. O problema começa nas distâncias.", "k = 1 is even more sensitive to noise. The problem starts with the distances."),
            op("A validação está errada, porque com 40 medições o modelo sempre tem informação de sobra", "The validation is wrong, because with 40 measurements the model always has plenty of information", "Medição a mais não é informação a mais. Muitas repetem a mesma coisa, ou são ruído.", "More measurements are not more information. Many repeat the same thing, or are noise.")],
            [("O que acontece com as distâncias entre pontos quando o número de dimensões cresce?", "What happens to distances between points as the number of dimensions grows?"), ("Em dimensão alta, com poucos dados, todo ponto fica longe de todo ponto. Modelos de distância sofrem primeiro.", "In high dimensions, with little data, every point is far from every other. Distance-based models suffer first."), ("Procurar alguém “parecido” comparando 40 características com só 60 pessoas: quase ninguém se parece com ninguém.", "Looking for someone “similar” across 40 traits among just 60 people: almost nobody resembles anybody.")],
            ("Muitas dimensões e poucos dados: distâncias perdem sentido. PCA ou mais dados ajudam.", "Many dimensions and little data: distances lose meaning. PCA or more data helps.")),
    ], ("Padronize antes do PCA (senão a maior unidade manda) e ajuste tudo **só no treino**, num pipeline. Muitas dimensões com poucos dados: **maldição da dimensão**.", "Standardise before PCA (or the biggest unit rules) and fit everything **on training only**, in a pipeline. Many dimensions with little data: **curse of dimensionality**.")),

    licao(("PCA em Python", "PCA in Python"), 7, [
        ideia(("PCA no scikit-learn", "PCA in scikit-learn"), [
            ("Para treinar a mão, um conjunto clássico que vem no scikit-learn: 178 vinhos com 13 medições químicas cada, de três produtores. Nada de manguezal, mas é o mesmo problema: muitas colunas que contam histórias parecidas.",
             "To practise, a classic dataset that ships with scikit-learn: 178 wines with 13 chemical measurements each, from three producers. No mangrove, but the same problem: many columns telling similar stories."),
            ("`PCA()` depois do `fit` guarda `explained_variance_ratio_`. `np.cumsum` acumula: quanto as primeiras k componentes explicam juntas.",
             "After `fit`, `PCA()` holds `explained_variance_ratio_`. `np.cumsum` accumulates it: how much the first k components explain together.")],
            trecho=P('from sklearn.decomposition import PCA\n\npca = PCA().fit(Z)\nacumulada = np.cumsum(pca.explained_variance_ratio_)', 'from sklearn.decomposition import PCA\n\npca = PCA().fit(Z)\ncumulative = np.cumsum(pca.explained_variance_ratio_)')),
        ideia(("PCA como passo", "PCA as a step"), [
            ("No pipeline, o PCA fica entre o escalonador e o modelo: `make_pipeline(StandardScaler(), PCA(n_components=2), LogisticRegression())`. Tudo se ajusta no treino de uma vez.",
             "In a pipeline, PCA sits between the scaler and the model: `make_pipeline(StandardScaler(), PCA(n_components=2), LogisticRegression())`. Everything is fitted on training in one go."),
            ("Com 2 componentes, ainda dá para **ver** os dados num gráfico. Às vezes isso já vale o PCA.", "With 2 components, you can still **see** the data on a chart. Sometimes that alone makes PCA worth it.")], quem="tavares"),
    ], [
        codigo(("Padronize os vinhos, rode o PCA e descubra quantas componentes guardam 80% da variação.", "Standardise the wines, run PCA and find out how many components keep 80% of the variation."),
               '''import numpy as np
from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

X, y = load_wine(return_X_y=True)
Z = ___
pca = PCA().fit(Z)
proporcoes = pca.___
acumulada = np.cumsum(proporcoes)
n80 = int(np.argmax(acumulada >= 0.8)) + 1

print("«por componente|per component»:", np.round(proporcoes, 3).tolist())
print("«componentes para 80%|components for 80%»:", n80, "«de|of»", X.shape[1])
plotar(list(range(1, 14)), proporcoes, tipo="barras", nome="«variância explicada|explained variance»")''',
               '''import numpy as np
from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

X, y = load_wine(return_X_y=True)
Z = StandardScaler().fit_transform(X)
pca = PCA().fit(Z)
proporcoes = pca.explained_variance_ratio_
acumulada = np.cumsum(proporcoes)
n80 = int(np.argmax(acumulada >= 0.8)) + 1

print("«por componente|per component»:", np.round(proporcoes, 3).tolist())
print("«componentes para 80%|components for 80%»:", n80, "«de|of»", X.shape[1])
plotar(list(range(1, 14)), proporcoes, tipo="barras", nome="«variância explicada|explained variance»")''',
               [('_usa(_codigo, "StandardScaler") and abs(float(Z.std()) - 1) < 0.01', "Padronize antes: `Z = StandardScaler().fit_transform(X)`.", "Standardise first: `Z = StandardScaler().fit_transform(X)`."),
                ('_perto(sum(proporcoes), 1.0) and len(proporcoes) == 13', "As frações de cada componente ficam em `pca.explained_variance_ratio_`.", "Each component's share is in `pca.explained_variance_ratio_`."),
                ('proporcoes[0] < 0.5', "A primeira componente não deveria passar de 50%. Se passou, o PCA rodou sem padronizar.", "The first component should not exceed 50%. If it does, PCA ran without standardising."),
                ('n80 == 5', "Deveriam ser 5 componentes para 80%. Confira a padronização.", "It should take 5 components for 80%. Check the standardisation."),
                ('len(_camadas) == 1', "Deixe as barras na prancha.", "Keep the bars on the board.")],
               [("Qual passo vem antes do PCA, e qual atributo guarda a fração de cada componente?", "Which step comes before PCA, and which attribute holds each component's share?"), ("`StandardScaler().fit_transform(X)` e `pca.explained_variance_ratio_` (com `_` no fim).", "`StandardScaler().fit_transform(X)` and `pca.explained_variance_ratio_` (with `_` at the end)."), ("Na floresta era `feature_importances_`: atributo aprendido termina em `_`.", "With forests it was `feature_importances_`: learned attributes end in `_`.")],
               ("5 de 13 componentes guardam 80%. Sem padronizar, a prolina (em mg/L, números na casa dos mil) daria 99,8% à primeira componente sozinha.", "5 of 13 components keep 80%. Without standardising, proline (in mg/L, numbers in the thousands) would give 99.8% to the first component alone."),
               pacotes=["sklearn"], pecas=["StandardScaler().fit_transform(X)", "explained_variance_ratio_", "feature_importances_", "PCA().fit_transform(X)"], painel={"eixos": {"x": P("componente", "component"), "y": P("fração da variância", "share of variance")}}),
        codigo(("Use o PCA como passo de um pipeline com 2 componentes, compare com o mesmo pipeline sem padronizar e desenhe os vinhos nas 2 componentes.", "Use PCA as a pipeline step with 2 components, compare with the same pipeline without standardising and draw the wines on the 2 components."),
               '''from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split

X, y = load_wine(return_X_y=True)
x_treino, x_val, y_treino, y_val = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)

sem_escala = make_pipeline(PCA(n_components=2), LogisticRegression(max_iter=1000))
com_escala = make_pipeline(___, PCA(n_components=___), LogisticRegression(max_iter=1000))
acc_sem = sem_escala.fit(x_treino, y_treino).score(x_val, y_val)
acc_com = com_escala.fit(x_treino, y_treino).score(x_val, y_val)
print("«sem escala|unscaled»:", round(acc_sem, 3), "| «com escala|scaled»:", round(acc_com, 3))

projecao = com_escala[:-1].transform(X)  # só escalonador + PCA || just scaler + PCA
plotar(projecao[:, 0], projecao[:, 1], classes=y)''',
               '''from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split

X, y = load_wine(return_X_y=True)
x_treino, x_val, y_treino, y_val = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)

sem_escala = make_pipeline(PCA(n_components=2), LogisticRegression(max_iter=1000))
com_escala = make_pipeline(StandardScaler(), PCA(n_components=2), LogisticRegression(max_iter=1000))
acc_sem = sem_escala.fit(x_treino, y_treino).score(x_val, y_val)
acc_com = com_escala.fit(x_treino, y_treino).score(x_val, y_val)
print("«sem escala|unscaled»:", round(acc_sem, 3), "| «com escala|scaled»:", round(acc_com, 3))

projecao = com_escala[:-1].transform(X)  # só escalonador + PCA || just scaler + PCA
plotar(projecao[:, 0], projecao[:, 1], classes=y)''',
               [('len(com_escala.steps) == 3 and type(com_escala.steps[0][1]).__name__ == "StandardScaler"', "O primeiro passo do pipeline com escala é `StandardScaler()`.", "The first step of the scaled pipeline is `StandardScaler()`."),
                ('com_escala.steps[1][1].n_components == 2', "Use 2 componentes, para dar para desenhar: `PCA(n_components=2)`.", "Use 2 components, so it can be drawn: `PCA(n_components=2)`."),
                ('acc_com > 0.9 and acc_sem < 0.7', "Com escala deveria passar de 90% e sem escala ficar abaixo de 70%. Não mude o pipeline sem escala.", "Scaled should pass 90% and unscaled stay below 70%. Do not change the unscaled pipeline."),
                ('len(_camadas) == 1', "Deixe os vinhos na prancha.", "Keep the wines on the board.")],
               [("O que falta no pipeline com escala, antes do PCA?", "What is missing in the scaled pipeline, before PCA?"), ("`make_pipeline(StandardScaler(), PCA(n_components=2), LogisticRegression(...))`.", "`make_pipeline(StandardScaler(), PCA(n_components=2), LogisticRegression(...))`."), ("No SVM era `make_pipeline(StandardScaler(), SVC())`: o escalonador vem sempre primeiro.", "With the SVM it was `make_pipeline(StandardScaler(), SVC())`: the scaler always comes first.")],
               ("Sem escala, uns 65%: as 2 componentes são quase só prolina. Com escala, mais de 92% com só 2 colunas, e na prancha os três produtores aparecem separados.", "Unscaled, about 65%: the 2 components are almost all proline. Scaled, over 92% with just 2 columns, and on the board the three producers show up apart."),
               pacotes=["sklearn"], pecas=["StandardScaler()", "2", "13", "PCA()"], painel={"eixos": {"x": P("componente 1", "component 1"), "y": P("componente 2", "component 2")}}),
        escolha(("Com PCA de 2 componentes, 92,6% na validação; sem PCA, com as 13 medições padronizadas, 100%. O que concluir?", "With 2-component PCA, 92.6% on validation; without PCA, with all 13 standardised measurements, 100%. What do you conclude?"), [
            op("O PCA perdeu um pouco de informação; compensa se ver, simplificar ou acelerar for mais importante", "PCA lost a little information; it pays off if seeing, simplifying or speed matter more", "Isso: reduzir é uma troca, não uma melhoria garantida.", "Yes: reducing is a trade-off, not a guaranteed improvement.", True),
            op("O PCA estragou o modelo e nunca deve ser usado antes de uma regressão logística", "PCA ruined the model and should never be used before a logistic regression", "7 pontos com 11 colunas a menos não é estragar. E em outros dados o PCA pode até ajudar.", "7 points with 11 fewer columns is not ruining it. And on other data PCA can even help."),
            op("Os 100% provam vazamento, então o certo é sempre ficar com o modelo de 2 componentes", "The 100% proves leakage, so the right move is always to keep the 2-component model", "100% em dados fáceis como estes pode ser real. Desconfiar é bom, mas isso não prova vazamento.", "100% on easy data like this can be real. Being suspicious is good, but it does not prove leakage."),
            op("Basta usar o teste para decidir entre os dois, porque ele mostra qual deles é o melhor de verdade", "Just use the test set to decide between the two, because it shows which one is truly better", "A escolha é na validação. O teste mede o escolhido uma vez.", "The choice is made on validation. The test measures the chosen one once.")],
            [("O que o modelo com 2 componentes ganha em troca dos pontos perdidos?", "What does the 2-component model gain in exchange for the points lost?"), ("PCA descarta as direções de menor variância. Às vezes elas eram ruído; às vezes tinham sinal.", "PCA discards the low-variance directions. Sometimes they were noise; sometimes they carried signal."), ("Resumir um livro em uma página perde detalhes, mas cabe no bolso. Depende do que você precisa.", "Summarising a book on one page loses detail, but it fits in your pocket. It depends on what you need.")],
            ("PCA é uma troca: menos colunas, um pouco menos de informação. Decida pela validação e pelo objetivo.", "PCA is a trade-off: fewer columns, a little less information. Decide by validation and by the goal.")),
    ], ("`StandardScaler` antes, `PCA().fit(Z)`, `explained_variance_ratio_` e `np.cumsum` para escolher k. Como passo: `make_pipeline(StandardScaler(), PCA(n_components=k), modelo)`.", "`StandardScaler` first, `PCA().fit(Z)`, `explained_variance_ratio_` and `np.cumsum` to choose k. As a step: `make_pipeline(StandardScaler(), PCA(n_components=k), model)`.")),
]

DESAFIO = licao(("Quarenta medições", "Forty measurements"), 10, [
    ideia(("O último pedido do Ato 2", "The last request of Act 2"), [
        ("Cada coleta da estação agora tem 40 medições: sais, gases, luz, turbidez, cada uma na sua unidade. Ninguém consegue olhar 40 colunas. Quero um resumo em poucas direções que guardem pelo menos 90% da variação.",
         "Every station sample now has 40 measurements: salts, gases, light, turbidity, each in its own unit. Nobody can look at 40 columns. I want a summary in a few directions that keep at least 90% of the variation."),
        ("Os dados são inventados e a gente sabe o segredo: três causas escondidas (maré, sol e nutrientes) geram as 40 medições. O PCA não sabe disso. Vamos ver se ele descobre.",
         "The data is made up and we know the secret: three hidden causes (tide, sun and nutrients) generate the 40 measurements. PCA does not know that. Let us see whether it finds out.")], quem="tavares"),
], [
    codigo(("Compare o PCA sem e com padronização, ache quantas componentes guardam 90% e resuma as 40 medições nelas.", "Compare PCA without and with standardisation, find how many components keep 90% and summarise the 40 measurements in them."),
           '''import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# dados inventados: 3 causas escondidas geram 40 medições, cada uma numa unidade diferente || made-up data: 3 hidden causes generate 40 measurements, each in a different unit
rng = np.random.default_rng(20)
n = 150
causas = rng.normal(0, 1, (n, 3))
cargas = rng.normal(0, 1, (3, 40))
ruido = rng.normal(0, 0.35, (n, 40))
unidades = 10 ** rng.uniform(-2, 3, 40)
X = (causas @ cargas + ruido) * unidades

pca_bruto = PCA().fit(X)
acum_bruto = np.cumsum(pca_bruto.explained_variance_ratio_)
k_bruto = int(np.argmax(acum_bruto >= 0.9)) + 1

Z = ___
pca = PCA().fit(Z)
acumulada = ___
k = int(np.argmax(acumulada >= 0.9)) + 1
print("«sem padronizar|unscaled»:", k_bruto, "«componentes|components»", "| «padronizado|standardised»:", k, "«componentes|components»")

resumo = PCA(n_components=___).fit_transform(Z)
print("«de|from»", X.shape, "«para|to»", resumo.shape)
plotar(list(range(1, 11)), acum_bruto[:10], tipo="linha", tinta="ambar", nome="«sem padronizar|unscaled»")
plotar(list(range(1, 11)), acumulada[:10], tipo="linha", nome="«padronizado|standardised»")''',
           '''import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# dados inventados: 3 causas escondidas geram 40 medições, cada uma numa unidade diferente || made-up data: 3 hidden causes generate 40 measurements, each in a different unit
rng = np.random.default_rng(20)
n = 150
causas = rng.normal(0, 1, (n, 3))
cargas = rng.normal(0, 1, (3, 40))
ruido = rng.normal(0, 0.35, (n, 40))
unidades = 10 ** rng.uniform(-2, 3, 40)
X = (causas @ cargas + ruido) * unidades

pca_bruto = PCA().fit(X)
acum_bruto = np.cumsum(pca_bruto.explained_variance_ratio_)
k_bruto = int(np.argmax(acum_bruto >= 0.9)) + 1

Z = StandardScaler().fit_transform(X)
pca = PCA().fit(Z)
acumulada = np.cumsum(pca.explained_variance_ratio_)
k = int(np.argmax(acumulada >= 0.9)) + 1
print("«sem padronizar|unscaled»:", k_bruto, "«componentes|components»", "| «padronizado|standardised»:", k, "«componentes|components»")

resumo = PCA(n_components=k).fit_transform(Z)
print("«de|from»", X.shape, "«para|to»", resumo.shape)
plotar(list(range(1, 11)), acum_bruto[:10], tipo="linha", tinta="ambar", nome="«sem padronizar|unscaled»")
plotar(list(range(1, 11)), acumulada[:10], tipo="linha", nome="«padronizado|standardised»")''',
           [('_usa(_codigo, "StandardScaler") and abs(float(Z.std()) - 1) < 0.01', "Padronize as 40 medições: `Z = StandardScaler().fit_transform(X)`.", "Standardise the 40 measurements: `Z = StandardScaler().fit_transform(X)`."),
            ('_perto(acumulada[-1], 1.0) and acumulada[0] < acumulada[1]', "A variância acumulada é `np.cumsum(pca.explained_variance_ratio_)`.", "The cumulative variance is `np.cumsum(pca.explained_variance_ratio_)`."),
            ('k == 3', "Padronizado, deveriam bastar 3 componentes para 90%. Confira `Z` e a soma acumulada.", "Standardised, 3 components should be enough for 90%. Check `Z` and the cumulative sum."),
            ('resumo.shape == (150, 3)', "O resumo usa as k componentes: `PCA(n_components=k)`.", "The summary uses the k components: `PCA(n_components=k)`."),
            ('k_bruto == 2', "Não mude a conta sem padronizar: ela é a comparação.", "Do not change the unscaled calculation: it is the comparison.")],
           [("O que precisa acontecer antes do PCA, e como somar as frações uma a uma?", "What must happen before PCA, and how do you add up the shares one by one?"), ("`StandardScaler().fit_transform(X)`, `np.cumsum(pca.explained_variance_ratio_)` e `PCA(n_components=k)`.", "`StandardScaler().fit_transform(X)`, `np.cumsum(pca.explained_variance_ratio_)` and `PCA(n_components=k)`."), ("Nos vinhos foi igual, com meta de 80%: `n80 = int(np.argmax(acumulada >= 0.8)) + 1`.", "With the wines it was the same, with an 80% target: `n80 = int(np.argmax(cumulative >= 0.8)) + 1`.")],
           ("Padronizado: 3 componentes guardam mais de 90%, as três causas escondidas. Sem padronizar, “2 componentes” parecia bastar, mas só porque poucas colunas de unidade enorme dominavam a variância.", "Standardised: 3 components keep over 90%, the three hidden causes. Unscaled, “2 components” seemed enough, but only because a few columns with huge units dominated the variance."),
           pacotes=["sklearn"], pecas=["StandardScaler().fit_transform(X)", "np.cumsum(pca.explained_variance_ratio_)", "k", "k_bruto"], painel={"eixos": {"x": P("componentes", "components"), "y": P("variância acumulada", "cumulative variance")}}),
    escolha(("Sem padronizar, 2 componentes já passavam de 90%. Por que esse número engana?", "Unscaled, 2 components already passed 90%. Why is that number misleading?"), [
        op("Poucas colunas de unidade enorme dominam a variância, e o PCA só segue essas", "A few columns with huge units dominate the variance, and PCA just follows them", "Isso: a variância bruta mede a unidade, não a informação.", "Yes: raw variance measures the unit, not the information.", True),
        op("Não engana: menos componentes é sempre melhor, então o resultado sem padronizar é o mais útil", "It is not misleading: fewer components is always better, so the unscaled result is the most useful", "Menos componentes só é melhor se guardarem a informação de todas as medições.", "Fewer components is only better if they keep the information from all measurements."),
        op("Porque o PCA sem padronizar usa o alvo", "Because unscaled PCA uses the target", "PCA nunca usa alvo, padronizado ou não. O problema é a unidade.", "PCA never uses a target, standardised or not. The problem is the unit."),
        op("Porque faltou ajustar o PCA no teste também, que corrigiria a variância das colunas grandes", "Because PCA should also have been fitted on the test set, which would correct the big columns' variance", "Ajustar no teste seria vazamento, e não resolveria a unidade.", "Fitting on the test would be leakage, and would not fix the units.")],
        [("Que colunas têm a maior variância bruta?", "Which columns have the largest raw variance?"), ("Variância depende da unidade. Padronizar dá a cada medição variância 1 antes do PCA.", "Variance depends on the unit. Standardising gives every measurement variance 1 before PCA.")
         , ("Medir uma coluna em milímetros em vez de metros multiplica a variância dela por um milhão, sem mudar a informação.", "Measuring a column in millimetres instead of metres multiplies its variance by a million, without changing the information.")],
        ("Variância bruta mede unidade. Padronize antes do PCA.", "Raw variance measures units. Standardise before PCA.")),
    escolha(("Fechando o Ato 2: qual é a **melhor explicação do raciocínio** desta missão?", "Closing Act 2: what is the **best explanation of the reasoning** in this mission?"), [
        op("Padronizei porque o PCA segue variância e a unidade inventa variância; fiquei com as componentes que somam 90%: 3, as três causas", "I standardised because PCA follows variance and units fake it; I kept the components adding up to 90%: 3, the three causes", "Isso: cada passo tem um porquê, e o resultado bate com o que se sabia dos dados.", "Yes: every step has a reason, and the result matches what we knew about the data.", True),
        op("Usei 2 componentes porque sem padronizar elas já explicavam 90%, e menos colunas sempre deixam qualquer modelo melhor e mais rápido", "I used 2 components because unscaled they already explained 90%, and fewer columns always make any model better and faster", "O número sem padronizar mede unidades. E menos colunas nem sempre melhora o modelo.", "The unscaled number measures units. And fewer columns do not always improve the model."),
        op("Fiquei com as 3 medições originais de maior variância, porque o PCA serve para escolher as colunas mais importantes da tabela", "I kept the 3 original measurements with the largest variance, because PCA is for choosing the table's most important columns", "O PCA não escolhe colunas: cria direções que misturam todas as 40.", "PCA does not choose columns: it creates directions that mix all 40."),
        op("Padronizei só para o PCA rodar mais rápido, e escolhi o número de componentes pela acurácia de um modelo no conjunto de teste", "I standardised only to make PCA run faster, and chose the number of components by a model's accuracy on the test set", "Padronizar não é por velocidade, e escolher pelo teste gasta o teste.", "Standardising is not about speed, and choosing by the test spends the test.")],
        [("Para cada passo, qual problema ele resolve?", "For each step, what problem does it solve?"), ("Um bom raciocínio liga cada decisão a um motivo: escala porque o PCA segue variância; k pela meta de variância explicada; teste fora da escolha.", "Good reasoning ties each decision to a reason: scaling because PCA follows variance; k by the explained-variance target; the test kept out of the choice."), ("“Escolhi profundidade 2 porque teve a melhor validação, e só depois usei o teste” é um raciocínio completo: decisão, critério, ordem.", "“I chose depth 2 because it had the best validation, and only then used the test” is complete reasoning: decision, criterion, order.")],
        ("Padronizar, ver a variância explicada e escolher k por uma meta: o resumo de 40 colunas em 3 tem motivo em cada passo. É assim que se fecha o Ato 2.", "Standardise, read the explained variance and choose k by a target: the 40-to-3 summary has a reason at every step. That is how Act 2 closes.")),
], ("Padronize antes do PCA, escolha k pela variância acumulada e explique cada passo. Variância bruta mede unidade, não informação.", "Standardise before PCA, choose k by cumulative variance and explain every step. Raw variance measures units, not information."))
DESAFIO["entrega"] = P("As 40 medições de cada coleta agora cabem em 3 direções, que a equipe já chama de maré, sol e nutrientes. O painel da estação mostra essas três, e o Ato 2 termina: árvores, margens, Bayes, grupos e dimensões, cada um com seu porquê.", "Each sample's 40 measurements now fit in 3 directions, which the team already calls tide, sun and nutrients. The station dashboard shows those three, and Act 2 ends: trees, margins, Bayes, groups and dimensions, each with its reason.")
