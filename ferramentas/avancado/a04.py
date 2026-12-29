"""a04 · DBSCAN: grupos de qualquer forma, o ruído -1 e o eps pela curva das distâncias."""
from .pecas import NP, SK, P, escolha, escreva, ex, glossario, ideia, missao, op

glossario({"soltos": "loose", "resumo_dbscan": "dbscan_summary", "distancias_k": "k_distances", "agrupar": "cluster", "vizinhos": "neighbours", "metros": "metres",
           "bancos": "banks", "lama": "mud", "z": "z"})

_DADOS = '''import numpy as np
from sklearn.datasets import make_moons
lama, _ = make_moons(300, noise=0.06, random_state=0)
soltos = np.random.default_rng(0).uniform([-1.5, -1], [2.5, 1.5], (20, 2))
lama = np.vstack([lama, soltos])
X = np.column_stack([lama[:, 0] * 120 + 300, lama[:, 1] * 6 + 20])   # metros ao longo do canal, salinidade || metres along the channel, salinity'''

_S1 = '''def resumo_dbscan(rotulos):
    grupos = set(rotulos) - {-1}
    ruido = sum(1 for r in rotulos if r == -1)
    return len(grupos), ruido

print(resumo_dbscan([0, 0, 1, -1, 1, 2, -1]))'''

_S2 = '''from sklearn.neighbors import NearestNeighbors

def distancias_k(X, k):
    vizinhos = NearestNeighbors(n_neighbors=k).fit(X)
    distancias, _ = vizinhos.kneighbors(X)
    return np.sort(distancias[:, -1])

''' + _DADOS + '''
from sklearn.preprocessing import StandardScaler
z = StandardScaler().fit_transform(X)
d = distancias_k(z, 5)
print(d[::40].round(2))
plotar(range(len(d)), d, tipo="linha", nome="«distância ao 5º vizinho|distance to 5th neighbour»")'''

_S3 = '''from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler

def agrupar(X):
    z = StandardScaler().fit_transform(X)
    return DBSCAN(eps=0.25, min_samples=5).fit_predict(z)

''' + _DADOS + '''
rotulos = agrupar(X)
print("grupos:", len(set(rotulos) - {-1}), "«ruído:|noise:»", (rotulos == -1).sum())
plotar(X[:, 0], X[:, 1], classes=rotulos, nome="DBSCAN")'''

_PROVA = '''import numpy as _np
from sklearn.datasets import make_moons as _mm
def _dados(s, n=300, ruido=20):
    X, g = _mm(n, noise=0.06, random_state=s)
    r = _np.random.default_rng(s)
    X = _np.vstack([X, _np.column_stack([r.uniform(-1.5, 2.5, ruido), r.uniform(-1, 1.5, ruido)])])
    return _np.column_stack([X[:, 0] * 120 + 300, X[:, 1] * 6 + 20]), _np.r_[g, -_np.ones(ruido, int)]
'''

MISSAO = missao(("DBSCAN: grupos de qualquer forma e o ruído", "DBSCAN: clusters of any shape and the noise"), 35, "09",
    ("Achar os dois bancos de lama do canal, que têm forma de meia-lua, com o DBSCAN: entender o -1, medir a curva das distâncias e escolher o eps.", "Find the channel's two crescent-shaped mud banks with DBSCAN: understand the -1, measure the distance curve and choose eps."), [
    ideia(("Meias-luas no canal", "Crescents in the channel"), [
        ("As amostras de lama do canal formam **dois bancos curvos**, como duas meias-luas encaixadas, e alguns pontos soltos que a correnteza espalhou. No Mundo 09 o k-means pedia o número de grupos e desenhava grupos **redondos**: aqui ele corta cada meia-lua ao meio.", "The channel's mud samples form **two curved banks**, like two interlocking crescents, plus a few loose points scattered by the current. In World 09, k-means asked for the number of groups and drew **round** groups: here it cuts each crescent in half."),
        ("O **DBSCAN** pensa em **densidade**: um grupo é uma região cheia de pontos, de qualquer forma. Ele não pede quantos grupos são, e o ponto que não pertence a lugar nenhum recebe o rótulo **-1**, de **ruído**.", "**DBSCAN** thinks in terms of **density**: a cluster is a region full of points, of any shape. It does not ask how many clusters there are, and a point that belongs nowhere gets the label **-1**, for **noise**.")], quem="nina"),
    ex(("Dois botões: eps e min_samples", "Two knobs: eps and min_samples"), [
        ("Um ponto é **central** quando tem pelo menos `min_samples` pontos (contando ele mesmo) a até `eps` de distância. Pontos centrais vizinhos formam um grupo; quem está perto de um central entra na borda; o resto é ruído.", "A point is a **core** point when it has at least `min_samples` points (itself included) within `eps`. Neighbouring core points form a cluster; whoever is near a core point joins the edge; the rest is noise."),
        ("Como `eps` é uma distância, as colunas precisam estar na **mesma escala**: metros vão de 180 a 540, salinidade de 17 a 26. Sem padronizar, só os metros contam.", "Since `eps` is a distance, the columns must be on the **same scale**: metres run from 180 to 540, salinity from 17 to 26. Without standardising, only the metres count.")],
        '''from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler

z = StandardScaler().fit_transform(X)
rotulos = DBSCAN(eps=0.25, min_samples=5).fit_predict(z)
print(sorted(set(rotulos)))      # [-1, 0, 1]
print((rotulos == -1).sum())     # 13 pontos soltos || 13 loose points''', quem="tavares",
        termo=(("Ruído (no DBSCAN)", "Noise (in DBSCAN)"), ("Ponto que não tem vizinhos suficientes por perto nem está colado a um ponto central. O DBSCAN dá a ele o rótulo -1 em vez de forçá-lo num grupo.", "A point without enough neighbours nearby that is not attached to a core point either. DBSCAN gives it the label -1 instead of forcing it into a cluster."))),
    ideia(("A curva que mostra o eps", "The curve that shows eps"), [
        ("Para cada ponto, meça a distância até o seu `min_samples`-ésimo vizinho e ordene. Dentro dos bancos essas distâncias são pequenas e parecidas: a curva fica baixa e plana. Nos pontos soltos ela **dispara**. O `eps` bom fica no **cotovelo**, logo antes da subida.", "For each point, measure the distance to its `min_samples`-th neighbour and sort them. Inside the banks those distances are small and alike: the curve stays low and flat. At the loose points it **shoots up**. A good `eps` sits at the **elbow**, just before the climb."),
        ("Um `eps` pequeno demais quebra cada meia-lua em pedaços e chama metade dos pontos de ruído. Grande demais junta as duas meias-luas num grupo só.", "An `eps` that is too small breaks each crescent into pieces and calls half the points noise. Too big, and it merges both crescents into a single cluster.")], quem="tavares"),
], [
    escolha(("O DBSCAN devolveu `[0, 0, 1, -1, 1, 1, -1, 0]`. O que os dois `-1` querem dizer?", "DBSCAN returned `[0, 0, 1, -1, 1, 1, -1, 0]`. What do the two `-1`s mean?"), [
        op("Dois pontos sem vizinhos suficientes por perto: ruído, fora de qualquer grupo", "Two points without enough neighbours nearby: noise, outside every cluster", "Isso. O DBSCAN prefere dizer “não sei” a forçar o ponto num grupo.", "Yes. DBSCAN prefers to say “I don't know” rather than force the point into a cluster.", True),
        op("Um terceiro grupo, numerado de trás para frente porque é o menor", "A third cluster, numbered backwards because it is the smallest one", "Os grupos são 0, 1, 2...; o -1 é reservado para o ruído.", "Clusters are 0, 1, 2...; -1 is reserved for noise."),
        op("Dois pontos com valor faltando, que o DBSCAN não conseguiu medir", "Two points with a missing value, which DBSCAN could not measure", "Com valor faltando o DBSCAN para com erro; ele não marca -1.", "With a missing value DBSCAN stops with an error; it does not mark -1."),
        op("Pontos que ficaram exatamente na fronteira entre o grupo 0 e o grupo 1, sem dono", "Points sitting exactly on the boundary between cluster 0 and cluster 1, with no owner", "Ponto de borda entra num dos grupos. O -1 está longe de todos.", "An edge point joins one of the clusters. A -1 is far from all of them.")],
        [("O DBSCAN é obrigado a pôr todo ponto num grupo?", "Is DBSCAN forced to put every point in a cluster?"), ("Grupos começam em 0. Existe um número especial para quem fica de fora.", "Clusters start at 0. There is a special number for whoever is left out."), ("Numa foto de grupo, quem passou longe no fundo não faz parte da turma.", "In a group photo, whoever walked by far in the background is not part of the class.")],
        ("-1 é ruído: o ponto não tem densidade suficiente em volta. Na contagem de grupos ele não entra.", "-1 is noise: the point does not have enough density around it. It does not count as a cluster.")),
    escreva("resumo_dbscan", ("Escreva `resumo_dbscan(rotulos)`, que devolve uma tupla **`(número de grupos, número de pontos de ruído)`**. O ruído (`-1`) não conta como grupo.", "Write `dbscan_summary(labels)`, which returns a tuple **`(number of clusters, number of noise points)`**. Noise (`-1`) does not count as a cluster."),
        '''def resumo_dbscan(rotulos):
    return 0, 0

print(resumo_dbscan([0, 0, 1, -1, 1, 2, -1]))''', _S1,
        [('_confere(resumo_dbscan, [([0, 0, 1, 1],), ([0, 1, 2, 2, 1],)], _ref)', "Sem ruído, o número de grupos é o número de rótulos diferentes.", "With no noise, the number of clusters is the number of distinct labels."),
         ('_confere(resumo_dbscan, [([0, -1, 1, -1],), ([-1, -1, 3, 0, 1, 2],)], _ref)', "O `-1` não é um grupo: tire ele da contagem e conte quantas vezes aparece.", "`-1` is not a cluster: leave it out of the count and count how often it appears."),
         ('_confere(resumo_dbscan, [([-1, -1, -1],), (_np.array([1, 1, 0, -1]),), ([],)], _ref)', "Tudo ruído dá zero grupos. A função também precisa aceitar um array do numpy e uma lista vazia.", "All noise gives zero clusters. The function must also accept a numpy array and an empty list.")],
        [("Que rótulos são grupos de verdade?", "Which labels are real clusters?"), ("`set(rotulos) - {-1}` dá os grupos; conte os `-1` à parte.", "`set(labels) - {-1}` gives the clusters; count the `-1`s separately."), ("Na chamada da turma, “ausente” não é uma turma nova.", "At roll call, “absent” is not a new class.")],
        ("A primeira coisa que se imprime depois de um DBSCAN, e a que mais se erra: contar o -1 como grupo.", "The first thing to print after DBSCAN, and the one most often got wrong: counting -1 as a cluster."),
        provas='''import numpy as _np
def _ref(r):
    r = [int(v) for v in r]
    return (len(set(r) - {-1}), r.count(-1))''',
        erradas=[([("set(rotulos) - {-1}", "set(rotulos)")], 2), ("def resumo_dbscan(rotulos):\n    return max(rotulos) + 1, list(rotulos).count(-1)", 3)],
        outras=['''import numpy as np
def resumo_dbscan(rotulos):
    r = np.asarray(rotulos, dtype=int)
    return int(len(np.unique(r[r >= 0]))), int((r == -1).sum())'''], pacotes=NP),
    escreva("distancias_k", ("Escreva `distancias_k(X, k)`: para cada ponto, a distância até o seu **k-ésimo vizinho mais próximo**, contando **o próprio ponto como o primeiro** (é a conta do DBSCAN com `min_samples=k`). Devolva essas distâncias **em ordem crescente**.", "Write `k_distances(X, k)`: for each point, the distance to its **k-th nearest neighbour**, counting **the point itself as the first** (DBSCAN's own rule with `min_samples=k`). Return those distances **in increasing order**."),
        '''from sklearn.neighbors import NearestNeighbors

def distancias_k(X, k):
    # NearestNeighbors(n_neighbors=k) já conta o próprio ponto como vizinho || NearestNeighbors(n_neighbors=k) already counts the point itself as a neighbour
    pass

''' + _DADOS + '''
from sklearn.preprocessing import StandardScaler
z = StandardScaler().fit_transform(X)
d = distancias_k(z, 5)
if d is not None:
    print(d[::40].round(2))
    plotar(range(len(d)), d, tipo="linha", nome="«distância ao 5º vizinho|distance to 5th neighbour»")''', _S2,
        [('len(distancias_k(_a, 3)) == len(_a)', "Devolva uma distância por ponto: tantas quantas linhas tem `X`.", "Return one distance per point: as many as `X` has rows."),
         ('_confere(distancias_k, [(_b, 2)], _ref)', "Com `k=2`, cada ponto mede até o vizinho mais próximo que não é ele. Use a **última** coluna de `kneighbors`.", "With `k=2`, each point measures up to its nearest neighbour other than itself. Use the **last** column of `kneighbors`."),
         ('_confere(distancias_k, [(_a, 5), (_c, 4)], _ref)', "Os valores estão certos? Então falta pôr em **ordem crescente** (`np.sort`).", "Are the values right? Then they still need to go in **increasing order** (`np.sort`).")],
        [("Qual coluna do `kneighbors` é a do k-ésimo vizinho?", "Which column of `kneighbors` is the k-th neighbour's?"), ("`distancias, _ = NearestNeighbors(n_neighbors=k).fit(X).kneighbors(X)` e depois `np.sort(distancias[:, -1])`.", "`distances, _ = NearestNeighbors(n_neighbors=k).fit(X).kneighbors(X)` and then `np.sort(distances[:, -1])`."), ("Sem biblioteca: a matriz de distâncias de todos com todos, ordenada por linha, coluna `k - 1`.", "Without a library: the all-to-all distance matrix, sorted by row, column `k - 1`.")],
        ("Na tela, a curva fica plana até uns 0,2 e dispara depois de uns 0,3: o eps de 0,25 mora no cotovelo.", "On screen, the curve stays flat up to about 0.2 and shoots up after about 0.3: the 0.25 eps lives at the elbow."),
        provas=_PROVA + '''from sklearn.neighbors import NearestNeighbors as _N
def _ref(X, k):
    return _np.sort(_N(n_neighbors=k).fit(X).kneighbors(X)[0][:, -1])
_a = _dados(1)[0] / [120, 6]
_b = _np.array([[0.0, 0], [1, 0], [3, 0], [3, 2], [10, 10]])
_c = _dados(2, 120, 6)[0] / [120, 6]''',
        erradas=[([("distancias[:, -1]", "distancias[:, 0]")], 2), ([("np.sort(distancias[:, -1])", "distancias[:, -1]")], 3), ([("n_neighbors=k", "n_neighbors=k + 1")], 2)],
        outras=['''import numpy as np
def distancias_k(X, k):
    X = np.asarray(X, dtype=float)
    d = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(axis=2))
    return np.sort(np.sort(d, axis=1)[:, k - 1])'''], pacotes=SK, semPrancha=False, painel={"eixo_x": P("pontos, em ordem", "points, in order"), "eixo_y": P("distância", "distance")}),
    escolha(("Na curva das distâncias ao 5º vizinho, os valores ficam entre 0,05 e 0,2 para 300 pontos e passam de 0,4 nos últimos 15. Que `eps` você testa primeiro?", "On the 5th-neighbour distance curve, values stay between 0.05 and 0.2 for 300 points and go past 0.4 for the last 15. Which `eps` do you try first?"), [
        op("Uns 0,25: logo depois da parte plana, antes da subida dos pontos soltos", "About 0.25: just after the flat part, before the loose points climb", "No cotovelo, quase todo ponto dos bancos é central e os soltos ficam de fora.", "At the elbow, nearly every bank point is a core point and the loose ones stay out.", True),
        op("Uns 0,05: o menor valor da curva, para os grupos ficarem bem justos", "About 0.05: the smallest value on the curve, so the clusters stay tight", "Com 0,05 quase ninguém tem 5 vizinhos: tudo vira ruído.", "At 0.05 almost no one has 5 neighbours: everything becomes noise."),
        op("Uns 0,6: o maior valor da curva, para nenhum ponto ficar de fora", "About 0.6: the largest value on the curve, so no point is left out", "Com 0,6 os pontos soltos viram pontes e as duas meias-luas se juntam.", "At 0.6 the loose points become bridges and both crescents merge."),
        op("A média de todas as distâncias, que dá um valor no meio do caminho", "The mean of all the distances, which gives a value halfway along", "A média mistura os bancos com os pontos soltos. O lugar certo é o cotovelo.", "The mean mixes the banks with the loose points. The right place is the elbow.")],
        [("Onde a curva muda de jeito?", "Where does the curve change shape?"), ("A parte plana são os pontos de dentro dos bancos; a subida são os soltos.", "The flat part is the points inside the banks; the climb is the loose ones."), ("Na fila do ônibus, quem está a um passo do outro é da fila; quem está a dez metros, não.", "In a bus queue, people one step apart are in the queue; someone ten metres away is not.")],
        ("O cotovelo é um ponto de partida. Confira depois quantos grupos e quanto ruído saíram, e se fazem sentido no mapa.", "The elbow is a starting point. Then check how many clusters and how much noise came out, and whether they make sense on the map.")),
    escreva("agrupar", ("Sem ajuda. Escreva `agrupar(X)`, que devolve os **rótulos** de cada ponto. Nos dados escondidos (outros sorteios dos dois bancos, metros e salinidade), ela precisa achar **exatamente os 2 bancos**, sem misturá-los, e marcar **pelo menos metade dos pontos soltos** como `-1`.", "No help this time. Write `cluster(X)`, which returns the **labels** for each point. On the hidden data (other draws of the two banks, metres and salinity), it must find **exactly the 2 banks**, without mixing them up, and mark **at least half the loose points** as `-1`."),
        '''from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler

def agrupar(X):
    pass

''' + _DADOS + '''
rotulos = agrupar(X)
if rotulos is not None:
    print("grupos:", len(set(rotulos) - {-1}), "«ruído:|noise:»", (rotulos == -1).sum())
    plotar(X[:, 0], X[:, 1], classes=rotulos, nome="DBSCAN")''', _S3,
        [('all(len(r) == len(x) for r, x in _rs)', "Devolva um rótulo por ponto (o resultado do `fit_predict`).", "Return one label per point (the result of `fit_predict`)."),
         ('all(len(set(_np.asarray(r).tolist()) - {-1}) == 2 for r, _ in _rs)', "Não saíram exatamente 2 grupos. Padronize as colunas antes (o `eps` é uma distância) e escolha o `eps` pelo cotovelo da curva.", "It did not come out as exactly 2 clusters. Standardise the columns first (`eps` is a distance) and choose `eps` from the elbow of the curve."),
         ('all(_ari(g[g >= 0], _np.asarray(r)[g >= 0]) > 0.95 for (r, _), g in zip(_rs, _gs))', "Saíram 2 grupos, mas não são as duas meias-luas: cada banco precisa ficar inteiro, num grupo só.", "Two clusters came out, but they are not the two crescents: each bank must stay whole, in a single cluster."),
         ('all((_np.asarray(r)[g < 0] == -1).mean() >= 0.5 for (r, _), g in zip(_rs, _gs))', "Os bancos estão certos, mas os pontos soltos entraram nos grupos. Um `eps` menor deixa mais deles de fora.", "The banks are right, but the loose points joined the clusters. A smaller `eps` leaves more of them out.")],
        [("Antes de qualquer `eps`: as duas colunas estão na mesma escala?", "Before any `eps`: are both columns on the same scale?"), ("`StandardScaler().fit_transform(X)` e depois `DBSCAN(eps=..., min_samples=5).fit_predict(...)`.", "`StandardScaler().fit_transform(X)` and then `DBSCAN(eps=..., min_samples=5).fit_predict(...)`."), ("A sua `distancias_k` mostra onde fica o cotovelo nos dados padronizados.", "Your `k_distances` shows where the elbow is in the standardised data.")],
        ("Dois bancos curvos achados sem dizer quantos eram, e os pontos soltos separados. O k-means, nos mesmos dados, fica com ARI de só uns 0,46.", "Two curved banks found without saying how many there were, and the loose points set apart. k-means, on the same data, only reaches an ARI of about 0.46."),
        provas=_PROVA + '''from sklearn.metrics import adjusted_rand_score as _ari
_ds = [_dados(s) for s in (1, 2, 3)]
_gs = [g for _, g in _ds]
_rs = [(agrupar(x.copy()), x) for x, _ in _ds]''',
        erradas=[([("    z = StandardScaler().fit_transform(X)\n    return DBSCAN(eps=0.25, min_samples=5).fit_predict(z)", "    return DBSCAN(eps=8, min_samples=5).fit_predict(X)")], 3), ([("eps=0.25", "eps=0.15")], 2), ("from sklearn.cluster import KMeans\nfrom sklearn.preprocessing import StandardScaler\ndef agrupar(X):\n    return KMeans(2, n_init=10, random_state=0).fit_predict(StandardScaler().fit_transform(X))", 3), ([("eps=0.25", "eps=0.3")], 4)],
        outras=['''import numpy as np
from sklearn.cluster import DBSCAN
def agrupar(X):
    z = (X - X.mean(axis=0)) / X.std(axis=0)
    return DBSCAN(eps=0.27, min_samples=6).fit_predict(z)'''], pacotes=SK, semPrancha=False, painel={"eixo_x": P("metros ao longo do canal", "metres along the channel"), "eixo_y": P("salinidade", "salinity")}),
], ("**DBSCAN** acha grupos pela **densidade**, de qualquer forma, sem pedir quantos são; quem fica sozinho vira **-1** (ruído). Padronize antes, porque `eps` é distância, e escolha o `eps` no **cotovelo** da curva das distâncias ao k-ésimo vizinho.", "**DBSCAN** finds clusters by **density**, of any shape, without asking how many; whoever is alone becomes **-1** (noise). Standardise first, because `eps` is a distance, and choose `eps` at the **elbow** of the k-th neighbour distance curve."), quem="nina")
