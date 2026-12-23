"""Mundo 09 · Clusters: agrupar sem rótulo (k-means, inércia, cotovelo, escala, silhueta, AgglomerativeClustering)."""
import random

from base import P, arq, banca, codigo, csv, escolha, ideia, licao, numero, op, glossario

glossario({"sensores": "sensors", "sensor": "sensor", "amplitude": "amplitude", "condutividade": "conductivity", "grupo": "group", "grupos": "groups",
           "tocas": "burrows", "colonias": "colonies", "silhuetas": "silhouettes", "inercias": "inertias", "melhor_k": "best_k", "medidas": "measures",
           "aglomerativo": "agglomerative", "tamanhos": "sizes", "sil": "sil", "sem_escala": "unscaled", "k_sem_escala": "k_unscaled", "melhor_por_silhueta": "best_by_silhouette"})


def _sensores():
    """30 sensores inventados em três tipos de lugar (o tipo NÃO vai para o arquivo: é isso que a pessoa precisa descobrir)."""
    r = random.Random(46)
    linhas = []
    for t, a, c in [(29, 2, 20000), (26.5, 2.2, 42000), (28.5, 5.5, 44000)]:  # mangue interno, canal, praia
        for _ in range(10):
            linhas.append([round(r.gauss(t, 0.4), 1), round(r.gauss(a, 0.4), 1), int(round(r.gauss(c, 7000), -1))])
    r.shuffle(linhas)
    return [[f"S{i + 1:02d}", *ln] for i, ln in enumerate(linhas)]


SENSORES = arq(sensores=csv(["sensor", "temperatura", "amplitude", "condutividade"], _sensores()))

_TOCAS = '''import numpy as np
from sklearn.cluster import {imp}
from sklearn.metrics import silhouette_score

# posições (em metros) de tocas de caranguejo no lodo, inventadas || positions (in metres) of crab burrows in the mud, made up
rng = np.random.default_rng(19)
colonias = [[2, 2], [8, 3], [5, 8], [9, 9]]
X = np.vstack([np.array(c) + rng.normal(0, 0.8, (25, 2)) for c in colonias])
'''

MUNDO = {"numero": "09", "nome": "Clusters", "lugar": "m09", "ato": 2,
         "titulo": P("Grupos sem rótulo", "Groups without labels"),
         "abertura": P("Nenhuma ficha diz a resposta. Mesmo assim, dá para encontrar quem se parece com quem, e depois perguntar se os grupos fazem sentido.", "No record holds the answer. Even so, you can find what resembles what, and then ask whether the groups make sense."),
         "competencia": P("Agrupar dados sem rótulo com k-means e clustering hierárquico, escolher k e avaliar se os grupos fazem sentido", "Cluster unlabelled data with k-means and hierarchical clustering, choose k and judge whether the groups make sense")}

LICOES = [
    licao(("Agrupar sem resposta", "Grouping without answers"), 4, [
        ideia(("Sem alvo nenhum", "No target at all"), [
            ("Até aqui toda ficha tinha um alvo para imitar. Agora não: a estação tem tocas de caranguejo espalhadas no lodo e quer saber se elas formam **colônias**. Ninguém rotulou nada.",
             "Until now every record had a target to imitate. Not any more: the station has crab burrows scattered across the mud and wants to know whether they form **colonies**. Nobody labelled anything."),
            ("**Clustering** é juntar exemplos parecidos em grupos, sem rótulo. Sem resposta certa, não há acurácia: o grupo é bom se for compacto, separado dos outros e útil para quem conhece o campo.",
             "**Clustering** is putting similar examples into groups, with no labels. With no right answer, there is no accuracy: a group is good if it is compact, apart from the others and useful to people who know the field.")],
            termo=(("Aprendizado não supervisionado", "Unsupervised learning"), ("Aprender a estrutura dos dados sem alvo. Clustering é o exemplo mais comum.", "Learning the structure of data without a target. Clustering is the most common example."))),
        ideia(("O k-means em dois passos", "K-means in two steps"), [
            ("Escolha **k** centros iniciais. Passo 1: cada ponto vai para o centro mais perto. Passo 2: cada centro se muda para a média dos seus pontos. Repita até nada mudar.",
             "Choose **k** starting centres. Step 1: each point goes to the nearest centre. Step 2: each centre moves to the mean of its points. Repeat until nothing changes."),
            ("Então sou eu que digo quantos grupos existem? E se eu errar o k?", "So I am the one who says how many groups there are? What if I get k wrong?")], quem="nina"),
    ], [
        banca(("Rode o k-means à mão: atribua os pontos, mova os centros, e repita até parar.", "Run k-means by hand: assign the points, move the centres, and repeat until it stops."),
              {"tipo": "centros", "pontos": [[1, 2], [2, 1], [2, 3], [3, 2], [7, 3], [8, 2], [8, 4], [9, 3], [4, 8], [5, 7], [5, 9], [6, 8]], "centros": [[1, 1], [3, 4], [9, 9]],
               "eixos": {"x": P("leste (m)", "east (m)"), "y": P("norte (m)", "north (m)")}},
              [("Depois de atribuir, onde fica a média dos pontos de cada cor?", "After assigning, where is the mean of each colour's points?"), ("Atribuir: centro mais perto. Mover: média das coordenadas do grupo. Para quando ninguém troca de grupo.", "Assign: nearest centre. Move: mean of the group's coordinates. It stops when nobody changes group."), ("Pontos (0, 0), (2, 0) e (1, 3) num grupo: o centro vai para (1, 1).", "Points (0, 0), (2, 0) and (1, 3) in one group: the centre moves to (1, 1).")],
              ("Em duas rodadas os centros chegam a (2, 2), (8, 3) e (5, 8): três colônias. Começar mal custou só uma rodada a mais aqui, mas às vezes prende o k-means numa solução ruim. Por isso o scikit-learn tenta vários começos (`n_init`).", "In two rounds the centres reach (2, 2), (8, 3) and (5, 8): three colonies. Starting badly only cost one extra round here, but sometimes it traps k-means in a poor solution. That is why scikit-learn tries several starts (`n_init`)."),
              previsao=(("Antes de rodar: o centro que começou em (9, 9), longe de tudo, vai para onde?", "Before running: where will the centre that started at (9, 9), far from everything, end up?"),
                        [("Para a colônia de cima, perto de (5, 8)", "To the top colony, near (5, 8)"), ("Fica parado, porque não tem ponto perto", "It stays put, because no point is near it"), ("Para a colônia da direita, perto de (8, 3)", "To the right colony, near (8, 3)")], 0,
                        ("Na primeira atribuição ele ganha os pontos de cima mais perto dele, e a média o puxa para lá.", "In the first assignment it wins the top points closest to it, and the mean pulls it there."))),
        numero(("Um grupo ficou com as tocas (1, 7), (4, 3) e (7, 8). No passo “mover”, qual será a coordenada **norte** (y) do novo centro?", "A group ended up with burrows (1, 7), (4, 3) and (7, 8). In the “move” step, what will the new centre's **north** (y) coordinate be?"), 6,
               [("O centro novo é a média de quê?", "The new centre is the mean of what?"), ("Cada coordenada do centro é a média daquela coordenada nos pontos do grupo.", "Each coordinate of the centre is the mean of that coordinate over the group's points."), ("Pontos (2, 1), (4, 5): centro (3, 3).", "Points (2, 1), (4, 5): centre (3, 3).")],
               ("(7 + 3 + 8) / 3 = 6. O centro vai para (4, 6).", "(7 + 3 + 8) / 3 = 6. The centre moves to (4, 6)."), tol=0.01, unidade=("m", "m"),
               erros=[(4, "Essa é a coordenada leste (x). A pergunta é a norte (y).", "That is the east (x) coordinate. The question is north (y)."), (18, "Essa é a soma. Divida pelo número de tocas.", "That is the sum. Divide by the number of burrows.")]),
        escolha(("Sem rótulo nenhum, como saber se os grupos do k-means são bons?", "With no labels at all, how do you know whether the k-means groups are any good?"), [
            op("Ver se são compactos e separados, e se fazem sentido para quem conhece o campo", "Check that they are compact and apart, and that they make sense to people who know the field", "Isso: medidas internas (como a silhueta) mais o olhar de quem conhece o lugar.", "Yes: internal measures (like silhouette) plus the eye of someone who knows the place.", True),
            op("Calcular a acurácia dos grupos com `score`, do mesmo jeito que se faz com um classificador", "Compute the groups' accuracy with `score`, the same way you would with a classifier", "Acurácia precisa de resposta certa. Aqui não há rótulo para comparar.", "Accuracy needs a right answer. There is no label to compare with here."),
            op("Não dá para saber nada: sem rótulo, qualquer agrupamento vale exatamente o mesmo que outro", "There is no way to know: without labels, any grouping is worth exactly the same as any other", "Dá, sim: grupos compactos e separados são melhores que grupos misturados.", "Yes there is: compact, separate groups are better than mixed-up ones."),
            op("Usar o maior k possível, que dá mais detalhe", "Use the largest possible k, for more detail", "Com k igual ao número de pontos, cada um é um grupo: detalhe total, utilidade zero.", "With k equal to the number of points, each is its own group: total detail, zero use.")],
            [("Existe uma resposta certa para comparar aqui?", "Is there a right answer to compare with here?"), ("Sem rótulo, avalia-se a forma dos grupos (compactos, separados) e o sentido deles no mundo real.", "Without labels, you judge the shape of the groups (compact, separate) and what they mean in the real world."), ("Separar livros de uma estante por cor dá grupos arrumados, mas um bibliotecário diria se ajudam a achar algum livro.", "Sorting a bookshelf by colour gives tidy groups, but a librarian would tell you whether they help find any book.")],
            ("Sem rótulo: forma dos grupos mais sentido no domínio. Nunca “acurácia”.", "Without labels: shape of the groups plus meaning in the domain. Never “accuracy”.")),
    ], ("**Clustering** agrupa sem rótulo. **K-means**: atribui cada ponto ao centro mais perto, move cada centro para a média, repete. Avalia-se pela forma dos grupos e pelo sentido, não por acurácia.", "**Clustering** groups without labels. **K-means**: assign each point to the nearest centre, move each centre to the mean, repeat. Judge by group shape and meaning, not by accuracy.")),

    licao(("Quantos grupos?", "How many groups?"), 5, [
        ideia(("Inércia e cotovelo", "Inertia and the elbow"), [
            ("A **inércia** soma as distâncias ao quadrado de cada ponto até o seu centro. Quanto menor, mais compactos os grupos.",
             "**Inertia** adds up the squared distance from each point to its centre. The smaller, the more compact the groups."),
            ("Mas ela **sempre** cai quando k sobe: com um grupo por ponto, é zero. Procure o **cotovelo**: o k depois do qual a queda fica pequena.",
             "But it **always** drops as k grows: with one group per point, it is zero. Look for the **elbow**: the k after which the drop becomes small.")],
            termo=(("Inércia", "Inertia"), ("Soma das distâncias ao quadrado entre cada ponto e o centro do seu grupo. No scikit-learn, `inertia_`.", "Sum of squared distances between each point and its group's centre. In scikit-learn, `inertia_`."))),
        ideia(("Silhueta e escala", "Silhouette and scale"), [
            ("A **silhueta** compara, para cada ponto, a distância média ao próprio grupo com a distância ao grupo vizinho. Vai de −1 a 1: perto de 1, bem encaixado; perto de 0, na divisa; negativo, provavelmente no grupo errado. Ela não cai sozinha com k, então serve para escolher.",
             "**Silhouette** compares, for each point, the mean distance to its own group with the distance to the neighbouring group. It runs from −1 to 1: near 1, well placed; near 0, on the border; negative, probably in the wrong group. It does not drop on its own as k grows, so it can be used to choose."),
            ("E, como no SVM, tudo é distância: padronize antes. Senão o atributo de números grandes decide os grupos sozinho.",
             "And, as with SVMs, everything is distance: standardise first. Otherwise the feature with big numbers decides the groups on its own.")], quem="tavares",
            termo=(("Silhueta", "Silhouette"), ("Medida de −1 a 1 de quão bem cada ponto está no seu grupo comparado ao grupo vizinho. A média de todos avalia o agrupamento.", "A −1 to 1 measure of how well each point sits in its group compared with the neighbouring group. The mean over all points rates the clustering."))),
    ], [
        numero(("Inércia por k: 1 → 900, 2 → 420, 3 → 150, 4 → 130, 5 → 118, 6 → 110. Onde está o **cotovelo**?", "Inertia by k: 1 → 900, 2 → 420, 3 → 150, 4 → 130, 5 → 118, 6 → 110. Where is the **elbow**?"), 3,
               [("Quanto a inércia cai de um k para o próximo?", "How much does inertia drop from one k to the next?"), ("O cotovelo é o último k que ainda traz uma queda grande; depois dele, cada grupo a mais quase não ajuda.", "The elbow is the last k that still brings a big drop; after it, each extra group barely helps."), ("Quedas de 500, 400, 30, 20: o cotovelo é o k que fecha a queda de 400.", "Drops of 500, 400, 30, 20: the elbow is the k that ends the drop of 400.")],
               ("De 2 para 3 a inércia cai 270; de 3 para 4, só 20. O cotovelo é k = 3.", "From 2 to 3 inertia drops 270; from 3 to 4, only 20. The elbow is k = 3."), tol=0,
               erros=[(6, "6 tem a menor inércia, mas ela sempre cai com k. Procure onde a queda perde força.", "6 has the lowest inertia, but it always drops with k. Look for where the drop loses steam."), (2, "De 2 para 3 ainda cai muito (270). O cotovelo vem depois.", "From 2 to 3 it still drops a lot (270). The elbow comes after.")]),
        escolha(("A Nina testou k de 1 a 10 e escolheu k = 10, “porque tem a menor inércia”. O que está errado?", "Nina tried k from 1 to 10 and chose k = 10, “because it has the lowest inertia”. What is wrong?"), [
            op("A inércia sempre cai quando k sobe; o mínimo não diz qual k é bom", "Inertia always drops as k grows; the minimum does not say which k is good", "Isso: use o cotovelo ou a silhueta, não o mínimo da inércia.", "Yes: use the elbow or the silhouette, not the minimum inertia.", True),
            op("Nada: menor inércia significa grupos mais compactos, e grupos compactos são sempre melhores", "Nothing: lower inertia means more compact groups, and compact groups are always better", "Compacto demais vira um grupo por ponto. Compacidade sozinha não basta.", "Too compact becomes one group per point. Compactness alone is not enough."),
            op("Ela devia ter escolhido k = 1, o mais simples", "She should have chosen k = 1, the simplest", "Um grupo só ignora a estrutura toda. Simples demais também é erro.", "A single group ignores all the structure. Too simple is also a mistake."),
            op("O erro foi testar k até 10; se ela parasse em 5, o mínimo da inércia já seria o k certo", "The mistake was trying k up to 10; had she stopped at 5, the minimum inertia would be the right k", "Em qualquer faixa o mínimo cai no maior k testado. O problema é o critério.", "In any range the minimum falls on the largest k tried. The problem is the criterion.")],
            [("O que acontece com a inércia quando k é igual ao número de pontos?", "What happens to inertia when k equals the number of points?"), ("Inércia cai sempre com k. Escolha pelo cotovelo ou pela silhueta.", "Inertia always drops with k. Choose by the elbow or by the silhouette."), ("Uma árvore sem limite também acerta 100% no treino. Número que só melhora não serve para escolher.", "A tree with no limit also scores 100% on training. A number that only improves cannot be used to choose.")],
            ("Menor inércia sempre é o maior k. Para escolher k: cotovelo ou silhueta.", "Lowest inertia is always the largest k. To choose k: elbow or silhouette.")),
        escolha(("Sensores com temperatura (25 a 31 °C) e condutividade (20 000 a 50 000 µS/cm). Sem padronizar, como o k-means vai agrupar?", "Sensors with temperature (25 to 31 °C) and conductivity (20,000 to 50,000 µS/cm). Without standardising, how will k-means group them?"), [
            op("Quase só pela condutividade, porque as diferenças dela são milhares de vezes maiores", "Almost only by conductivity, because its differences are thousands of times bigger", "Isso: na distância, 1 °C some perto de 1000 µS/cm. Padronize primeiro.", "Yes: in the distance, 1 °C vanishes next to 1000 µS/cm. Standardise first.", True),
            op("Pelas duas igualmente, porque o k-means dá o mesmo peso a cada coluna, seja qual for a unidade", "By both equally, because k-means gives each column the same weight, whatever the unit", "Ele não pesa colunas: ele mede distância, e a unidade muda a distância.", "It does not weigh columns: it measures distance, and units change the distance."),
            op("Quase só pela temperatura, porque é a medida mais importante para o manguezal", "Almost only by temperature, because it is the most important measure for the mangrove", "O k-means não sabe o que é importante. Só vê números, e os maiores dominam.", "K-means does not know what is important. It only sees numbers, and the biggest dominate."),
            op("Dá erro, porque o k-means exige que todas as colunas estejam na mesma unidade", "It raises an error, because k-means requires every column to be in the same unit", "Não dá erro. Ele roda, e o resultado fica dominado pela coluna grande.", "No error. It runs, and the result is dominated by the big column.")],
            [("Qual coluna contribui mais para a distância entre dois sensores?", "Which column contributes more to the distance between two sensors?"), ("Distância soma diferenças ao quadrado; a coluna de números grandes manda. Padronizar põe todas na mesma régua.", "Distance adds squared differences; the column with big numbers rules. Standardising puts them all on the same ruler."), ("No SVM, a turbidez de 0 a 200 abafava o pH de 7 a 8,5. É o mesmo efeito.", "In the SVM, turbidity from 0 to 200 drowned out pH from 7 to 8.5. Same effect.")],
            ("Clustering é distância: padronize antes, ou a maior unidade decide sozinha.", "Clustering is distance: standardise first, or the biggest unit decides alone.")),
    ], ("Inércia sempre cai com k: procure o **cotovelo**. A **silhueta** (−1 a 1) ajuda a escolher k. E padronize antes: clustering é distância.", "Inertia always drops with k: look for the **elbow**. **Silhouette** (−1 to 1) helps choose k. And standardise first: clustering is distance.")),

    licao(("Clusters em Python", "Clusters in Python"), 7, [
        ideia(("KMeans e silhouette_score", "KMeans and silhouette_score"), [
            ("`KMeans(n_clusters=k, n_init=10, random_state=0)` roda o k-means dez vezes com começos diferentes e fica com o de menor inércia. Depois do `fit`, os grupos ficam em `labels_` e a inércia em `inertia_`.",
             "`KMeans(n_clusters=k, n_init=10, random_state=0)` runs k-means ten times with different starts and keeps the one with the lowest inertia. After `fit`, the groups are in `labels_` and the inertia in `inertia_`."),
            ("`silhouette_score(X, rotulos)` dá a silhueta média. Note: não tem `y` no `fit`. Não há alvo.", "`silhouette_score(X, labels)` gives the mean silhouette. Note: there is no `y` in `fit`. There is no target.")],
            trecho=P('from sklearn.cluster import KMeans\nfrom sklearn.metrics import silhouette_score\n\nmodelo = KMeans(n_clusters=3, n_init=10, random_state=0).fit(X)\nsilhouette_score(X, modelo.labels_)',
                     'from sklearn.cluster import KMeans\nfrom sklearn.metrics import silhouette_score\n\nmodel = KMeans(n_clusters=3, n_init=10, random_state=0).fit(X)\nsilhouette_score(X, model.labels_)')),
        ideia(("Hierárquico: de baixo para cima", "Hierarchical: bottom up"), [
            ("O **clustering aglomerativo** começa com cada ponto sozinho e vai juntando os dois grupos mais próximos, até sobrarem k. Não precisa de centros iniciais e o resultado não depende de sorteio.",
             "**Agglomerative clustering** starts with each point alone and keeps merging the two closest groups, until k remain. It needs no starting centres and the result does not depend on chance."),
            ("O critério de junção (`linkage`) muda os grupos: `\"ward\"` (o padrão) junta o par que menos aumenta a inércia e faz grupos parecidos com os do k-means.",
             "The merging rule (`linkage`) changes the groups: `\"ward\"` (the default) merges the pair that least increases inertia and makes groups similar to k-means.")], quem="tavares",
            termo=(("Clustering hierárquico", "Hierarchical clustering"), ("Agrupamento que junta (ou divide) grupos passo a passo, formando uma árvore de junções: o dendrograma.", "Clustering that merges (or splits) groups step by step, forming a tree of merges: the dendrogram."))),
    ], [
        codigo(("Teste k de 2 a 6 nas tocas: guarde a inércia e a silhueta de cada k e escolha o k de maior silhueta.", "Try k from 2 to 6 on the burrows: store each k's inertia and silhouette and choose the k with the highest silhouette."),
               _TOCAS.format(imp="KMeans") + '''
ks = [2, 3, 4, 5, 6]
inercias, silhuetas = [], []
for k in ks:
    modelo = KMeans(n_clusters=___, n_init=10, random_state=0).fit(X)
    inercias.append(modelo.inertia_)
    silhuetas.append(silhouette_score(X, ___))

melhor_k = ks[int(np.argmax(silhuetas))]
print("«silhuetas|silhouettes»:", np.round(silhuetas, 3).tolist())
print("«melhor k|best k»:", melhor_k)
plotar(ks, inercias, tipo="linha", nome="«inércia|inertia»")''',
               _TOCAS.format(imp="KMeans") + '''
ks = [2, 3, 4, 5, 6]
inercias, silhuetas = [], []
for k in ks:
    modelo = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X)
    inercias.append(modelo.inertia_)
    silhuetas.append(silhouette_score(X, modelo.labels_))

melhor_k = ks[int(np.argmax(silhuetas))]
print("«silhuetas|silhouettes»:", np.round(silhuetas, 3).tolist())
print("«melhor k|best k»:", melhor_k)
plotar(ks, inercias, tipo="linha", nome="«inércia|inertia»")''',
               [('len(set(np.round(inercias, 3))) == 5', "Todos os modelos deram a mesma inércia: use a variável do laço, `n_clusters=k`.", "Every model gave the same inertia: use the loop variable, `n_clusters=k`."),
                ('all(-1 <= s <= 1 for s in silhuetas) and len(silhuetas) == 5', "A silhueta recebe os dados e os grupos do modelo: `silhouette_score(X, modelo.labels_)`.", "The silhouette takes the data and the model's groups: `silhouette_score(X, model.labels_)`."),
                ('melhor_k == 4', "A maior silhueta deveria sair em k = 4. Confira os grupos passados para a silhueta.", "The highest silhouette should be at k = 4. Check the groups passed to the silhouette."),
                ('len(_camadas) == 1', "Deixe a linha da inércia na prancha.", "Keep the inertia line on the board.")],
               [("Em cada volta, quantos grupos o modelo deve fazer?", "In each iteration, how many groups should the model make?"), ("`n_clusters=k`; os grupos de um modelo treinado ficam em `modelo.labels_`.", "`n_clusters=k`; a trained model's groups are in `model.labels_`."), ("Era igual nas árvores: `max_depth=profundidade` dentro do laço.", "It was the same with trees: `max_depth=depth` inside the loop.")],
               ("A silhueta é máxima em k = 4: quatro colônias. Na prancha, a inércia cai muito até 4 e quase nada depois: o cotovelo concorda.", "The silhouette peaks at k = 4: four colonies. On the board, inertia drops sharply until 4 and barely after: the elbow agrees."),
               pacotes=["sklearn"], pecas=["k", "modelo.labels_", "melhor_k", "y_treino"], painel={"eixos": {"x": P("k (número de grupos)", "k (number of groups)"), "y": P("inércia", "inertia")}}),
        codigo(("Agora com o clustering aglomerativo: faça 4 grupos, conte o tamanho de cada um e pinte as tocas pelo grupo.", "Now with agglomerative clustering: make 4 groups, count the size of each and colour the burrows by group."),
               _TOCAS.format(imp="AgglomerativeClustering") + '''
aglomerativo = AgglomerativeClustering(n_clusters=___, linkage="ward")
grupos = aglomerativo.___(X)

tamanhos = np.bincount(grupos)
print("«tamanhos|sizes»:", tamanhos.tolist(), "| «silhueta|silhouette»:", round(silhouette_score(X, grupos), 3))
plotar(X[:, 0], X[:, 1], classes=grupos)''',
               _TOCAS.format(imp="AgglomerativeClustering") + '''
aglomerativo = AgglomerativeClustering(n_clusters=4, linkage="ward")
grupos = aglomerativo.fit_predict(X)

tamanhos = np.bincount(grupos)
print("«tamanhos|sizes»:", tamanhos.tolist(), "| «silhueta|silhouette»:", round(silhouette_score(X, grupos), 3))
plotar(X[:, 0], X[:, 1], classes=grupos)''',
               [('aglomerativo.n_clusters == 4', "Faça 4 grupos: `n_clusters=4`, o k que a silhueta escolheu.", "Make 4 groups: `n_clusters=4`, the k the silhouette chose."),
                ('_usa(_codigo, "fit_predict") and len(grupos) == 100', "Para treinar e já receber os grupos, use `fit_predict(X)`.", "To train and get the groups in one go, use `fit_predict(X)`."),
                ('sorted(tamanhos.tolist()) == [25, 25, 25, 25]', "Cada colônia deveria ficar com 25 tocas. Confira o `linkage=\"ward\"`.", "Each colony should get 25 burrows. Check `linkage=\"ward\"`."),
                ('len(_camadas) == 1', "Deixe os pontos na prancha, coloridos pelo grupo.", "Keep the points on the board, coloured by group.")],
               [("Quantas colônias a silhueta indicou no exercício anterior?", "How many colonies did the silhouette point to in the previous exercise?"), ("O aglomerativo não tem `predict` para pontos novos; use `fit_predict(X)`.", "Agglomerative clustering has no `predict` for new points; use `fit_predict(X)`."), ("`KMeans(...).fit_predict(X)` também existe: treina e devolve os grupos de uma vez.", "`KMeans(...).fit_predict(X)` also exists: it trains and returns the groups at once.")],
               ("Quatro grupos de 25, os mesmos que o k-means acharia aqui. Com grupos bem separados, os métodos concordam. Quando discordam, vale olhar o porquê.", "Four groups of 25, the same ones k-means would find here. With well-separated groups, the methods agree. When they disagree, it is worth looking into why."),
               pacotes=["sklearn"], pecas=["4", "fit_predict", "predict", "transform"], painel={"eixos": {"x": P("leste (m)", "east (m)"), "y": P("norte (m)", "north (m)")}}),
        escolha(("Uma toca ficou com silhueta −0,3. O que isso diz?", "One burrow got a silhouette of −0.3. What does that say?"), [
            op("Ela está mais perto, em média, do grupo vizinho do que do próprio grupo", "It is closer, on average, to the neighbouring group than to its own group", "Isso: silhueta negativa sugere toca no grupo errado ou na divisa.", "Yes: a negative silhouette suggests a burrow in the wrong group or on the border.", True),
            op("Ela está 0,3 m ao sul do centro do grupo", "It is 0.3 m south of the group's centre", "Silhueta não é coordenada: é uma comparação de distâncias, de −1 a 1.", "Silhouette is not a coordinate: it is a comparison of distances, from −1 to 1."),
            op("É a toca mais típica do grupo, porque valores negativos indicam o miolo da colônia", "It is the most typical burrow of the group, because negative values mark the colony's core", "É o contrário: o miolo tem silhueta perto de 1.", "It is the opposite: the core has a silhouette close to 1."),
            op("O cálculo deu errado, porque a silhueta de um ponto nunca pode ser menor que zero", "The calculation went wrong, because a point's silhouette can never be below zero", "Pode, sim: vai de −1 a 1. Negativo é sinal de alerta, não de erro de conta.", "It can: it runs from −1 to 1. Negative is a warning sign, not a calculation error.")],
            [("A silhueta compara a distância a quais dois grupos?", "The silhouette compares the distance to which two groups?"), ("s = (b − a) / max(a, b), com a = distância média ao próprio grupo e b = ao grupo vizinho mais perto.", "s = (b − a) / max(a, b), with a = mean distance to its own group and b = to the nearest neighbouring group."), ("Com a = 2 e b = 1: s = (1 − 2) / 2 = −0,5. O ponto está mais perto do vizinho.", "With a = 2 and b = 1: s = (1 − 2) / 2 = −0.5. The point is closer to the neighbour.")],
            ("Silhueta perto de 1: bem encaixado. Perto de 0: na divisa. Negativa: provavelmente no grupo errado.", "Silhouette near 1: well placed. Near 0: on the border. Negative: probably in the wrong group.")),
    ], ("`KMeans(n_clusters=k, n_init=10, random_state=0)`, `inertia_`, `labels_` e `silhouette_score(X, labels_)`. `AgglomerativeClustering(...).fit_predict(X)` junta grupos de baixo para cima.", "`KMeans(n_clusters=k, n_init=10, random_state=0)`, `inertia_`, `labels_` and `silhouette_score(X, labels_)`. `AgglomerativeClustering(...).fit_predict(X)` merges groups bottom up.")),
]

DESAFIO = licao(("Sensores parecidos", "Similar sensors"), 9, [
    ideia(("30 sensores, nenhum rótulo", "30 sensors, no labels"), [
        ("A estação tem 30 sensores espalhados pelo manguezal. Cada um mandou três números: temperatura média, amplitude diária (quanto varia no dia) e condutividade. Ninguém anotou onde cada um está.",
         "The station has 30 sensors scattered around the mangrove. Each sent three numbers: mean temperature, daily range (how much it varies in a day) and conductivity. Nobody wrote down where each one is."),
        ("Quero grupos de sensores parecidos, com o k escolhido pela silhueta. E quero ver o que muda sem padronizar.", "I want groups of similar sensors, with k chosen by silhouette. And I want to see what changes without standardising.")], quem="tavares"),
], [
    codigo(("Padronize, escolha k pela silhueta (de 2 a 6), agrupe com esse k e descreva cada grupo pelas médias em unidades originais.", "Standardise, choose k by silhouette (from 2 to 6), cluster with that k and describe each group by its means in original units."),
           '''import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

dados = pd.read_csv("sensores.csv")
medidas = ["temperatura", "amplitude", "condutividade"]
X = dados[medidas]

def melhor_por_silhueta(Z):
    ks = [2, 3, 4, 5, 6]
    sil = [silhouette_score(Z, KMeans(n_clusters=k, n_init=10, random_state=0).fit(Z).labels_) for k in ks]
    return ks[int(np.argmax(sil))]

k_sem_escala = melhor_por_silhueta(X)
Z = ___
melhor_k = melhor_por_silhueta(Z)
print("«k sem escala|k unscaled»:", k_sem_escala, "| «k com escala|k scaled»:", melhor_k)

modelo = KMeans(n_clusters=___, n_init=10, random_state=0).fit(Z)
dados["grupo"] = modelo.labels_
print(dados.groupby("grupo")[medidas].mean().round(1))
print("«tamanhos|sizes»:", dados["grupo"].value_counts().sort_index().tolist())''',
           '''import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

dados = pd.read_csv("sensores.csv")
medidas = ["temperatura", "amplitude", "condutividade"]
X = dados[medidas]

def melhor_por_silhueta(Z):
    ks = [2, 3, 4, 5, 6]
    sil = [silhouette_score(Z, KMeans(n_clusters=k, n_init=10, random_state=0).fit(Z).labels_) for k in ks]
    return ks[int(np.argmax(sil))]

k_sem_escala = melhor_por_silhueta(X)
Z = StandardScaler().fit_transform(X)
melhor_k = melhor_por_silhueta(Z)
print("«k sem escala|k unscaled»:", k_sem_escala, "| «k com escala|k scaled»:", melhor_k)

modelo = KMeans(n_clusters=melhor_k, n_init=10, random_state=0).fit(Z)
dados["grupo"] = modelo.labels_
print(dados.groupby("grupo")[medidas].mean().round(1))
print("«tamanhos|sizes»:", dados["grupo"].value_counts().sort_index().tolist())''',
           [('_usa(_codigo, "StandardScaler") and abs(float(np.std(Z[:, 2])) - 1) < 0.01', "Padronize as três medidas: `Z = StandardScaler().fit_transform(X)`.", "Standardise the three measures: `Z = StandardScaler().fit_transform(X)`."),
            ('melhor_k == 3', "Com escala, a silhueta deveria escolher k = 3.", "With scaling, the silhouette should choose k = 3."),
            ('modelo.n_clusters == melhor_k', "Agrupe com o k que a silhueta escolheu: `n_clusters=melhor_k`.", "Cluster with the k the silhouette chose: `n_clusters=best_k`."),
            ('sorted(dados["grupo"].value_counts().tolist()) == [10, 10, 10]', "Os grupos deveriam ter 10 sensores cada. Confira se o modelo foi treinado em `Z`.", "The groups should have 10 sensors each. Check that the model was trained on `Z`."),
            ('k_sem_escala == 2', "Não mude a conta sem escala: ela serve de comparação.", "Do not change the unscaled calculation: it is there for comparison.")],
           [("Qual passo põe °C e µS/cm na mesma régua?", "Which step puts °C and µS/cm on the same ruler?"), ("`StandardScaler().fit_transform(X)` e depois `KMeans(n_clusters=melhor_k, ...)`. Aqui não há treino e validação: não há alvo para vazar.", "`StandardScaler().fit_transform(X)` and then `KMeans(n_clusters=best_k, ...)`. There is no training/validation split here: there is no target to leak."), ("Se a silhueta tivesse escolhido 5, seria `n_clusters=5`; use a variável, não um número fixo.", "If the silhouette had picked 5, it would be `n_clusters=5`; use the variable, not a fixed number.")],
           ("Sem escala, a condutividade manda e a silhueta escolhe 2 grupos misturados. Com escala, 3 grupos de 10: quente com pouca variação e condutividade baixa; mais frio com condutividade alta; quente com muita variação e condutividade alta.", "Without scaling, conductivity rules and the silhouette picks 2 mixed groups. With scaling, 3 groups of 10: warm with little variation and low conductivity; cooler with high conductivity; warm with lots of variation and high conductivity."),
           pacotes=["sklearn"], pecas=["StandardScaler().fit_transform(X)", "melhor_k", "k_sem_escala", "StandardScaler().fit_transform(Z)"], arquivos=SENSORES, semPrancha=True),
    escolha(("Três grupos: quente e estável com condutividade baixa; mais frio com condutividade alta; quente, muito variável e com condutividade alta. O que dá para escrever no relatório?", "Three groups: warm and stable with low conductivity; cooler with high conductivity; warm, highly variable and with high conductivity. What can go into the report?"), [
        op("Parecem mangue interno, canal e praia, mas quem nomeia é a equipe de campo", "They look like inner mangrove, channel and beach, but the field team does the naming", "Isso: o k-means acha a estrutura; o significado precisa de quem conhece o lugar.", "Yes: k-means finds the structure; the meaning needs people who know the place.", True),
        op("O modelo acertou 100% dos sensores", "The model got 100% of the sensors right", "Não há rótulo para “acertar”: sem resposta certa, não existe acurácia.", "There is no label to “get right”: with no right answer, there is no accuracy."),
        op("Está provado que existem exatamente três tipos de lugar no manguezal, porque a silhueta escolheu 3", "It is proven that there are exactly three kinds of place in the mangrove, because the silhouette picked 3", "A silhueta sugere; não prova. Com outras medidas, outro k poderia aparecer.", "The silhouette suggests; it does not prove. With other measures, another k could show up."),
        op("A condutividade alta causa a variação de temperatura, porque as duas aparecem juntas no terceiro grupo", "High conductivity causes the temperature variation, because both show up together in the third group", "Agrupamento não mostra causa. Só mostra quem se parece com quem.", "Clustering does not show cause. It only shows what resembles what.")],
        [("Algum rótulo foi usado para formar os grupos?", "Was any label used to form the groups?"), ("Clustering descreve semelhança. Nome, causa e “acerto” precisam de outra fonte: o campo, um experimento, rótulos.", "Clustering describes similarity. Names, causes and “correctness” need another source: the field, an experiment, labels."), ("Agrupar clientes por compras mostra perfis; quem diz “esses são estudantes” é quem confere no mundo real.", "Clustering customers by purchases shows profiles; who says “these are students” is whoever checks in the real world.")],
        ("Relatório honesto de clustering: os grupos, o que os diferencia, e o convite para quem conhece o campo dar nome.", "An honest clustering report: the groups, what sets them apart, and an invitation for those who know the field to name them.")),
], ("Sem rótulo: padronize, escolha k pela silhueta, descreva os grupos em unidades originais e deixe o nome para quem conhece o campo.", "No labels: standardise, choose k by silhouette, describe the groups in original units and leave the naming to those who know the field."))
DESAFIO["entrega"] = P("Os 30 sensores agora têm grupo: três perfis de água que a equipe de campo reconheceu como mangue interno, canal e praia. A manutenção passou a ser planejada por grupo.", "The 30 sensors now have groups: three water profiles that the field team recognised as inner mangrove, channel and beach. Maintenance is now planned by group.")
