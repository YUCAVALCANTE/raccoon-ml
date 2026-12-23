"""Mundo 02 · Data: rótulos, qualidade dos dados e divisão em treino, validação e teste sem misturar os dias de coleta."""
import random

from base import P, arq, banca, codigo, csv, escolha, ideia, licao, numero, op, glossario

glossario({"leituras": "readings", "salinidade": "salinity", "turbidez": "turbidity", "hora": "hour", "alerta": "alert",
           "x_resto": "X_rest", "y_resto": "y_rest", "conjunto": "subset", "dias_comuns": "shared_days", "doente": "sick"})

# 12 dias de coleta, 8 leituras por dia. As leituras de um mesmo dia são quase cópias umas das outras
# (mesma maré, mesmo tempo): é isso que faz o sorteio de leituras soltas vazar. Dados inventados.
_r = random.Random(2)
_LEITURAS = []
for _dia in range(1, 13):
    _t, _s, _u = _r.uniform(25, 31), _r.uniform(20, 34), _r.uniform(10, 50)
    for _h in (6, 8, 10, 12, 14, 16, 18, 20):
        _LEITURAS.append([_dia, _h, round(_t + (_h - 13) * 0.08 + _r.gauss(0, 0.3), 1), round(_s + _r.gauss(0, 0.4), 1), round(_u + _r.gauss(0, 3))])

MUNDO = {"numero": "02", "nome": "Data", "lugar": "m02", "ato": 1,
         "titulo": P("Dados que contam a verdade", "Data that tells the truth"),
         "abertura": P("Um modelo só aprende o que os dados mostram. Quem rotulou? O que está errado na tabela? E como guardar um pedaço para a prova final?",
                       "A model only learns what the data shows. Who labelled it? What is wrong in the table? And how do we keep a piece aside for the final exam?"),
         "competencia": P("Avaliar a qualidade dos rótulos e dividir os dados em treino, validação e teste sem vazamento",
                          "Assess label quality and split data into train, validation and test without leakage")}

LICOES = [
    licao(("Rótulos e qualidade", "Labels and quality"), 4, [
        ideia(("Quem rotulou?", "Who labelled it?"), [
            ("Cada rótulo da estação foi escrito por alguém: uma pessoa olhou a folha e anotou “mangue-vermelho”. Pessoas cansam, se distraem e discordam.",
             "Every label at the station was written by someone: a person looked at the leaf and wrote “red mangrove”. People get tired, get distracted and disagree."),
            ("Quando o rótulo está errado, o modelo aprende o erro com a mesma vontade com que aprende o acerto. Antes de treinar, a gente olha os dados.",
             "When a label is wrong, the model learns the mistake as eagerly as it learns the truth. Before training, we look at the data.")],
            termo=(("Ruído de rótulo", "Label noise"), ("Rótulos errados ou duvidosos misturados aos certos. Em inglês, label noise.", "Wrong or doubtful labels mixed in with the right ones."))),
        ideia(("A planilha da Nina", "Nina's spreadsheet"), [
            ("Pedi para dois anotadores classificarem as mesmas folhas, sem um ver a resposta do outro. Olha só a terceira linha.",
             "I asked two annotators to label the same leaves, without either one seeing the other's answer. Look at the third row."),
            ("Discordância não é vergonha: é informação. Ela mostra onde até uma pessoa atenta tem dúvida.",
             "Disagreement is not a failure: it is information. It shows where even a careful person is unsure.")], quem="nina",
            tabela={"colunas": [P("folha", "leaf"), P("comprimento (cm)", "length (cm)"), P("anotador 1", "annotator 1"), P("anotador 2", "annotator 2")],
                    "linhas": [[1, 11.2, P("vermelho", "red"), P("vermelho", "red")], [2, 7.9, P("branco", "white"), P("branco", "white")], [3, 9.6, P("vermelho", "red"), P("branco", "white")]],
                    "legenda": P("Duas pessoas rotulando as mesmas folhas de mangue", "Two people labelling the same mangrove leaves")}),
    ], [
        banca(("Cada ficha abaixo saiu do catálogo da estação. Que problema ela tem?", "Each record below came from the station catalogue. What problem does it have?"),
              {"tipo": "classificar", "categorias": [{"id": "dup", "texto": P("Duplicata", "Duplicate")}, {"id": "imp", "texto": P("Valor impossível", "Impossible value")},
                                                    {"id": "rot", "texto": P("Rótulo duvidoso", "Doubtful label")}, {"id": "ok", "texto": P("Parece ok", "Looks fine")}], "itens": [
                  {"texto": P("Duas fichas idênticas da mesma folha, com o mesmo horário de entrada", "Two identical records of the same leaf, with the same entry time"), "certa": "dup", "fb": P("Mesma folha, mesmo horário: foi cadastrada duas vezes.", "Same leaf, same time: it was entered twice.")},
                  {"texto": P("Salinidade da água igual a **-3**", "Water salinity equal to **-3**"), "certa": "imp", "fb": P("Não existe salinidade negativa. Provavelmente um sensor com defeito.", "There is no negative salinity. Probably a faulty sensor.")},
                  {"texto": P("Caranguejo-uçá de **4 kg** na ficha de pesagem", "A mangrove crab of **4 kg** on the weighing sheet"), "certa": "imp", "fb": P("Um caranguejo-uçá pesa centenas de gramas. 4 kg é erro de digitação ou de unidade.", "A mangrove crab weighs a few hundred grams. 4 kg is a typo or a unit mix-up.")},
                  {"texto": P("Folha marcada “vermelho” por um anotador e “branco” pelo outro", "Leaf marked “red” by one annotator and “white” by the other"), "certa": "rot", "fb": P("Se duas pessoas discordam, o rótulo dessa folha é incerto.", "If two people disagree, that leaf's label is uncertain.")},
                  {"texto": P("Água a 29 °C às duas da tarde, num dia de verão", "Water at 29 °C at two in the afternoon, on a summer day"), "certa": "ok", "fb": P("Valor plausível para um manguezal no verão.", "A plausible value for a mangrove in summer.")}]},
              [("Para cada ficha: isso poderia acontecer de verdade?", "For each record: could this really happen?"), ("Repetido é duplicata; fisicamente impossível é valor impossível; pessoas discordando é rótulo duvidoso.", "Repeated is a duplicate; physically impossible is an impossible value; people disagreeing is a doubtful label."),
               ("Numa ficha de alunos, “idade: 230 anos” é impossível, e o mesmo aluno cadastrado duas vezes é duplicata.", "In a student file, “age: 230 years” is impossible, and the same student entered twice is a duplicate.")],
              ("Olhar a tabela antes de treinar acha problemas que nenhum modelo conserta sozinho.", "Looking at the table before training finds problems no model fixes on its own.")),
        numero(("Os dois anotadores rotularam as mesmas 200 folhas e deram a mesma resposta em 170. Qual é a **concordância** entre eles, em %?", "The two annotators labelled the same 200 leaves and gave the same answer on 170. What is their **agreement**, in %?"), 85,
               [("Concordância é a fração de folhas com a mesma resposta.", "Agreement is the share of leaves with the same answer."), ("Divida as folhas em que concordaram pelo total e passe para porcentagem.", "Divide the leaves they agreed on by the total and turn it into a percentage."),
                ("Se dois juízes concordam em 45 de 50 provas, a concordância é 90%.", "If two judges agree on 45 of 50 exams, their agreement is 90%.")],
               ("170 de 200: 85%. Em 30 folhas, pelo menos um dos dois errou.", "170 out of 200: 85%. On 30 leaves, at least one of them was wrong."), tol=0.01, unidade=("%", "%"),
               erros=[(15, "Essa é a discordância. A pergunta é sobre quantas eles concordaram.", "That is the disagreement. The question asks how many they agreed on."), (0.85, "Certo como fração. Escreva em porcentagem: 85.", "Right as a fraction. Write it as a percentage: 85.")]),
        escolha(("Com 85% de concordância entre pessoas, a Nina treinou um modelo de folhas e mediu **99%** de acurácia. O que pensar?", "With 85% agreement between people, Nina trained a leaf model and measured **99%** accuracy. What should we think?"), [
            op("Desconfiar: nem as pessoas concordam tanto assim", "Be suspicious: not even people agree that much", "Isso. Se os próprios rótulos discordam em 15%, passar muito disso pede investigação.", "Yes. If the labels themselves disagree on 15%, scoring far above that calls for an investigation.", True),
            op("Comemorar: o modelo já enxerga melhor que os anotadores", "Celebrate: the model already sees better than the annotators", "Ele foi avaliado com rótulos dessas mesmas pessoas. Não tem como medir que é melhor que elas.", "It was scored against those same people's labels. There is no way to measure that it beats them."),
            op("Ignorar a concordância: ela não tem relação com o modelo", "Ignore the agreement: it has nothing to do with the model", "Tem tudo a ver: o modelo é treinado e medido com esses rótulos.", "It has everything to do with it: the model is trained and scored on those labels."),
            op("Apagar as 30 folhas difíceis e repetir a conta toda", "Delete the 30 hard leaves and redo the whole calculation", "Apagar os casos difíceis deixa a prova mais fácil e o número mais bonito, não mais verdadeiro.", "Deleting the hard cases makes the exam easier and the number prettier, not truer.")],
            [("Contra quais rótulos o 99% foi medido?", "Against which labels was the 99% measured?"), ("A concordância entre pessoas dá uma ideia do teto realista.", "Agreement between people gives an idea of the realistic ceiling."),
             ("Se dois médicos concordam em 80% dos raios-X, um sistema com 99% “contra os médicos” é suspeito.", "If two doctors agree on 80% of X-rays, a system scoring 99% “against the doctors” is suspicious.")],
            ("Rótulo é feito por gente. A concordância entre pessoas é um bom termômetro do quanto dá para acertar.", "Labels are made by people. Agreement between people is a good gauge of how much can be gotten right.")),
    ], ("Antes de treinar, olhe a tabela: duplicatas, valores impossíveis e rótulos duvidosos. A **concordância** entre anotadores dá o teto realista.", "Before training, look at the table: duplicates, impossible values and doubtful labels. Annotator **agreement** gives the realistic ceiling.")),

    licao(("Treino, validação e teste", "Train, validation and test"), 4, [
        ideia(("Três pilhas, três papéis", "Three piles, three jobs"), [
            ("O **treino** é onde o modelo aprende. A **validação** é onde a gente compara modelos e ajustes. O **teste** é a prova final: fica guardado e é usado **uma vez**.",
             "The **training set** is where the model learns. The **validation set** is where we compare models and settings. The **test set** is the final exam: it stays locked away and is used **once**."),
            ("Uma divisão comum é 60% treino, 20% validação e 20% teste. Com poucos dados, 70/15/15 ou validação cruzada, que vem mais adiante.",
             "A common split is 60% train, 20% validation and 20% test. With little data, 70/15/15 or cross-validation, which comes later.")],
            termo=(("Conjunto de teste", "Test set"), ("Dados separados no começo e usados só no fim, uma vez, para estimar como o modelo vai se sair em dados novos.", "Data set aside at the start and used only at the end, once, to estimate how the model will do on new data."))),
        ideia(("A gaveta trancada", "The locked drawer"), [
            ("Testei 30 configurações direto no teste e fiquei com a melhor: 94%! Assim eu já sei o resultado final, certo?",
             "I tried 30 settings straight on the test set and kept the best one: 94%! That way I already know the final result, right?"),
            ("Errado, Nina. Se o teste ajudou a escolher, ele virou validação. A estação precisa de um número que não tenha participado de nenhuma escolha.",
             "Wrong, Nina. If the test set helped you choose, it became validation. The station needs a number that took part in no choice at all.")], quem="tavares"),
    ], [
        banca(("Coloque o trabalho com treino, validação e teste na ordem certa.", "Put the work with train, validation and test in the right order."),
              {"tipo": "ordenar", "cartoes": [
                  {"texto": P("Separar o teste e guardar na gaveta", "Split off the test set and lock it away"), "fb": P("Primeiro de tudo, antes de olhar qualquer resultado.", "First of all, before looking at any result.")},
                  {"texto": P("Treinar os modelos candidatos no treino", "Train the candidate models on the training set"), "fb": P("Os modelos aprendem só com o treino.", "The models learn only from the training set.")},
                  {"texto": P("Comparar os candidatos na validação", "Compare the candidates on the validation set"), "fb": P("A validação é a régua para escolher.", "Validation is the ruler for choosing.")},
                  {"texto": P("Avaliar o escolhido no teste, uma única vez", "Score the chosen one on the test set, a single time"), "fb": P("Só depois de tudo decidido a gaveta abre.", "Only once everything is decided does the drawer open.")},
                  {"texto": P("Relatar o número do teste ao lado da baseline", "Report the test number beside the baseline"), "fb": P("O relatório honesto fecha o ciclo.", "The honest report closes the loop.")}]},
              [("Em que momento a gente pode olhar o teste?", "At what moment are we allowed to look at the test set?"), ("Escolher vem antes de provar. O teste é a prova.", "Choosing comes before proving. The test is the proof."),
               ("Numa receita: separar os ingredientes, testar temperos provando a panela, e só servir o prato ao convidado no fim.", "In a recipe: set out the ingredients, try seasonings by tasting the pot, and serve the guest only at the end.")],
              ("Separar, treinar, comparar, provar uma vez, relatar. A ordem é o que deixa o número final honesto.", "Split, train, compare, prove once, report. The order is what keeps the final number honest."),
              previsao=(("Antes de ordenar: quantas vezes o teste deve ser usado?", "Before ordering: how many times should the test set be used?"),
                        [("Uma vez, no fim", "Once, at the end"), ("Uma vez por modelo testado", "Once per model tried"), ("Sempre que o resultado mudar", "Whenever the result changes")], 0,
                        ("Uma vez. Cada olhada a mais transforma o teste em validação.", "Once. Every extra look turns the test set into validation."))),
        escolha(("Por que os 94% que a Nina achou testando 30 configurações no teste são **otimistas**?", "Why are the 94% Nina found by trying 30 settings on the test set **optimistic**?"), [
            op("O teste ajudou a escolher, então deixou de ser dado novo", "The test helped choose, so it stopped being new data", "Isso. Entre 30 tentativas, a melhor teve também um pouco de sorte naquelas linhas.", "Yes. Among 30 attempts, the best one also got a bit lucky on those particular rows.", True),
            op("Trinta configurações são poucas para achar o modelo ideal", "Thirty settings are too few to find the ideal model", "O problema não é a quantidade de tentativas, é onde elas foram medidas.", "The problem is not the number of attempts, it is where they were measured."),
            op("O teste tem menos linhas que o treino, por isso o número oscila", "The test has fewer rows than training, so the number wobbles", "Um teste menor oscila mais, mas isso não deixa o número sistematicamente otimista.", "A smaller test wobbles more, but that does not make the number systematically optimistic."),
            op("Faltou embaralhar as linhas antes de cada uma das tentativas", "The rows should have been shuffled before each attempt", "Embaralhar não resolve: a escolha continuaria olhando o teste.", "Shuffling does not help: the choice would still be looking at the test set.")],
            [("Se você joga 30 moedas e escolhe a que deu mais caras, ela é uma moeda especial?", "If you toss 30 coins and pick the one with the most heads, is it a special coin?"), ("Escolher o melhor entre muitos, no mesmo conjunto, infla o resultado nesse conjunto.", "Picking the best of many, on the same set, inflates the result on that set."),
             ("Quem faz 30 versões de uma prova e entrega só a de maior nota não sabe quanto realmente aprendeu.", "Someone who takes 30 versions of an exam and hands in only the best one does not know how much they really learned.")],
            ("Escolha na validação. O teste só mede o que já foi escolhido.", "Choose on validation. The test only measures what was already chosen.")),
        numero(("A estação tem 1000 leituras e vai dividir em 70% treino, 15% validação e 15% teste. Quantas leituras vão para a **validação**?", "The station has 1000 readings and will split them 70% train, 15% validation and 15% test. How many readings go to **validation**?"), 150,
               [("Qual fatia é a da validação?", "Which slice belongs to validation?"), ("Multiplique o total pela fração da validação.", "Multiply the total by the validation fraction."), ("Com 400 linhas e 25% de validação, são 100 linhas.", "With 400 rows and 25% validation, that is 100 rows.")],
               ("15% de 1000: 150 leituras para comparar modelos.", "15% of 1000: 150 readings to compare models."), unidade=("leituras", "readings"),
               erros=[(700, "Esse é o treino. A pergunta é sobre a validação.", "That is the training set. The question is about validation."), (300, "Essa é a validação junto com o teste. Só a validação, por favor.", "That is validation and test together. Validation only, please.")]),
    ], ("**Treino** ensina, **validação** escolhe, **teste** prova. O teste é usado uma vez, no fim; se ajudou a escolher, virou validação.", "**Train** teaches, **validation** chooses, **test** proves. The test is used once, at the end; if it helped choose, it became validation.")),

    licao(("Dividir em Python", "Splitting in Python"), 6, [
        ideia(("Duas tesouradas", "Two cuts"), [
            ("O `train_test_split` corta os dados em dois. Para ter três pilhas, a gente corta duas vezes: primeiro separa o teste, depois divide o resto em treino e validação.",
             "`train_test_split` cuts the data in two. To get three piles, we cut twice: first split off the test set, then split the rest into train and validation."),
            ("O `random_state` fixa o sorteio: rodando de novo, a divisão é a mesma.", "`random_state` fixes the draw: run it again and the split is the same.")],
            trecho=P('from sklearn.model_selection import train_test_split\n\nx_resto, x_teste, y_resto, y_teste = train_test_split(X, y, test_size=0.2, random_state=0)',
                     'from sklearn.model_selection import train_test_split\n\nX_rest, X_test, y_rest, y_test = train_test_split(X, y, test_size=0.2, random_state=0)')),
        ideia(("Classe rara, sorteio perigoso", "Rare class, risky draw"), [
            ("Quando só 10% das conchas estão doentes, um sorteio azarado pode jogar quase todas as doentes no teste, ou nenhuma.",
             "When only 10% of the shells are sick, an unlucky draw can throw almost all the sick ones into the test set, or none."),
            ("Com `stratify=y`, a divisão mantém a mesma proporção de cada classe nas duas pilhas. É a **divisão estratificada**.",
             "With `stratify=y`, the split keeps the same share of each class in both piles. That is a **stratified split**.")], quem="tavares"),
    ], [
        codigo(("Divida as 100 leituras em 60 de treino, 20 de validação e 20 de teste: complete as duas tesouradas.", "Split the 100 readings into 60 train, 20 validation and 20 test: fill in the two cuts."),
               '''import numpy as np
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(7)
leituras = rng.normal(28, 2, size=(100, 2))  # temperatura e salinidade (inventadas) || temperature and salinity (made up)
alerta = (leituras[:, 0] > 29).astype(int)

# 1ª tesourada: separa o teste || 1st cut: split off the test set
x_resto, x_teste, y_resto, y_teste = train_test_split(leituras, alerta, test_size=___, random_state=0)
# 2ª tesourada: divide o resto em treino e validação || 2nd cut: split the rest into train and validation
x_treino, x_val, y_treino, y_val = train_test_split(x_resto, y_resto, test_size=___, random_state=0)

print("treino:", len(x_treino), "| «validação|validation»:", len(x_val), "| teste:", len(x_teste))
plotar(x_treino, nome="treino")
plotar(x_val, tinta="ambar", nome="«validação|validation»")
plotar(x_teste, tinta="vermelho", nome="teste")''',
               '''import numpy as np
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(7)
leituras = rng.normal(28, 2, size=(100, 2))  # temperatura e salinidade (inventadas) || temperature and salinity (made up)
alerta = (leituras[:, 0] > 29).astype(int)

# 1ª tesourada: separa o teste || 1st cut: split off the test set
x_resto, x_teste, y_resto, y_teste = train_test_split(leituras, alerta, test_size=0.2, random_state=0)
# 2ª tesourada: divide o resto em treino e validação || 2nd cut: split the rest into train and validation
x_treino, x_val, y_treino, y_val = train_test_split(x_resto, y_resto, test_size=0.25, random_state=0)

print("treino:", len(x_treino), "| «validação|validation»:", len(x_val), "| teste:", len(x_teste))
plotar(x_treino, nome="treino")
plotar(x_val, tinta="ambar", nome="«validação|validation»")
plotar(x_teste, tinta="vermelho", nome="teste")''',
               [('len(x_teste) == 20', "O teste deveria ter 20 leituras: 20% de 100, ou seja, `test_size=0.2` na primeira tesourada.", "The test set should have 20 readings: 20% of 100, so `test_size=0.2` in the first cut."),
                ('len(x_val) == 20', "Sobraram 80. Para a validação ter 20, ela é **um quarto** do resto: `test_size=0.25` na segunda tesourada.", "80 are left. For validation to have 20, it is **a quarter** of the rest: `test_size=0.25` in the second cut."),
                ('len(x_treino) == 60', "O treino deveria ficar com 60 leituras.", "The training set should end up with 60 readings."),
                ('len(_camadas) == 3', "Deixe as três camadas na prancha: treino, validação e teste.", "Keep the three layers on the board: train, validation and test.")],
               [("Depois da primeira tesourada, quantas leituras sobram para dividir?", "After the first cut, how many readings are left to split?"), ("`test_size` é a fração do que entra no corte, não do total original.", "`test_size` is the fraction of what goes into the cut, not of the original total."),
                ("Para 30 de 200 no teste: `test_size=0.15`. Se sobram 170 e você quer 34 de validação, `34 / 170 = 0.2`.", "For 30 of 200 in the test set: `test_size=0.15`. If 170 are left and you want 34 for validation, `34 / 170 = 0.2`.")],
               ("60, 20 e 20. As três pilhas se misturam na prancha porque o sorteio foi justo: nenhuma região ficou só para uma delas.", "60, 20 and 20. The three piles mix on the board because the draw was fair: no region went to just one of them."),
               pacotes=["sklearn"], pecas=["0.2", "0.25", "0.5", "random_state=0"],
               painel={"eixos": {"x": P("temperatura (°C)", "temperature (°C)"), "y": P("salinidade", "salinity")}}),
        codigo(("Só 10 das 100 conchas estão doentes. Faça uma divisão **estratificada** para que o teste tenha a mesma proporção de doentes que o treino.", "Only 10 of the 100 shells are sick. Make a **stratified** split so the test set has the same share of sick shells as the training set."),
               '''from sklearn.model_selection import train_test_split

largura = [[40 + i % 7] for i in range(100)]
doente = [1 if i % 10 == 3 else 0 for i in range(100)]  # 10 doentes em 100 || 10 sick out of 100

x_treino, x_teste, y_treino, y_teste = train_test_split(largura, doente, test_size=0.2, random_state=0, stratify=___)

print("«doentes no treino|sick in train»:", sum(y_treino), "| «doentes no teste|sick in test»:", sum(y_teste))
plotar(["treino", "teste"], [sum(y_treino) / len(y_treino), sum(y_teste) / len(y_teste)], tipo="barras", nome="«fração de doentes|share of sick»")''',
               '''from sklearn.model_selection import train_test_split

largura = [[40 + i % 7] for i in range(100)]
doente = [1 if i % 10 == 3 else 0 for i in range(100)]  # 10 doentes em 100 || 10 sick out of 100

x_treino, x_teste, y_treino, y_teste = train_test_split(largura, doente, test_size=0.2, random_state=0, stratify=doente)

print("«doentes no treino|sick in train»:", sum(y_treino), "| «doentes no teste|sick in test»:", sum(y_teste))
plotar(["treino", "teste"], [sum(y_treino) / len(y_treino), sum(y_teste) / len(y_teste)], tipo="barras", nome="«fração de doentes|share of sick»")''',
               [('sum(y_teste) == 2', "O teste deveria ter 2 doentes em 20 (10%). Estratifique pelo alvo: `stratify=doente`.", "The test set should have 2 sick shells out of 20 (10%). Stratify by the target: `stratify=sick`."),
                ('sum(y_treino) == 8', "O treino deveria ficar com 8 doentes em 80.", "The training set should keep 8 sick shells out of 80."),
                ('len(_camadas) == 1', "Deixe o gráfico de barras na prancha.", "Keep the bar chart on the board.")],
               [("A proporção de qual coluna precisa ser mantida?", "Which column's proportion has to be kept?"), ("`stratify` recebe o alvo, a lista com as classes de cada exemplo.", "`stratify` takes the target, the list with each example's class."),
                ("Para manter a proporção de espécies num conjunto de flores: `stratify=especie`.", "To keep the share of species in a flower dataset: `stratify=species`.")],
               ("10% de doentes nas duas pilhas. Sem estratificar, este mesmo sorteio mandava 5 das 10 doentes para o teste.", "10% sick in both piles. Without stratifying, this same draw sent 5 of the 10 sick shells to the test set."),
               pacotes=["sklearn"], pecas=["doente", "largura", "0.1", "True"],
               painel={"eixos": {"x": P("pilha", "pile"), "y": P("fração de doentes", "share of sick")}}),
        escolha(("Por que estratificar importa mais quando a classe é **rara**?", "Why does stratifying matter more when the class is **rare**?"), [
            op("Com poucos casos, o sorteio pode deixar o teste quase sem eles", "With few cases, the draw can leave the test with almost none", "Isso. Com 10 doentes, um sorteio azarado manda 0 ou 6 para o teste, e a medida fica sem sentido.", "Yes. With 10 sick shells, an unlucky draw sends 0 or 6 to the test set, and the score becomes meaningless.", True),
            op("Porque estratificar aumenta o número de exemplos da classe rara", "Because stratifying increases the number of rare-class examples", "Estratificar não cria exemplos. Só reparte os que já existem na mesma proporção.", "Stratifying creates no examples. It only shares out the existing ones in the same proportion."),
            op("Porque sem estratificar o modelo não consegue aprender classes raras", "Because without stratifying the model cannot learn rare classes", "O modelo pode aprender igual. O problema é a medida ficar torta.", "The model can learn just the same. The problem is the score coming out skewed."),
            op("Porque a estratificação dispensa o uso de uma baseline", "Because stratification makes a baseline unnecessary", "Baseline continua obrigatória. Estratificar só reparte as classes.", "A baseline is still required. Stratifying only shares out the classes.")],
            [("Quantas doentes caberiam no teste num sorteio azarado?", "How many sick shells could land in the test set in an unlucky draw?"), ("Estratificar mantém a proporção de cada classe igual nas pilhas.", "Stratifying keeps each class's share equal across the piles."),
             ("Numa urna com 95 bolas brancas e 5 pretas, tirar 20 ao acaso pode não trazer nenhuma preta.", "From an urn with 95 white balls and 5 black ones, drawing 20 at random may bring no black ball at all.")],
            ("Classe rara pede `stratify=y`: cada pilha fica com a sua parte justa dos casos raros.", "A rare class calls for `stratify=y`: each pile gets its fair share of the rare cases.")),
    ], ("`train_test_split` duas vezes dá treino, validação e teste. `random_state` fixa o sorteio e `stratify=y` mantém a proporção das classes.", "`train_test_split` twice gives train, validation and test. `random_state` fixes the draw and `stratify=y` keeps the class proportions.")),
]

DESAFIO = licao(("Os dias de coleta", "The collection days"), 8, [
    ideia(("Leituras gêmeas", "Twin readings"), [
        ("A estação mediu a água em 12 dias, oito vezes por dia. Leituras do mesmo dia são quase gêmeas: mesma maré, mesmo sol, mesma chuva.",
         "The station measured the water on 12 days, eight times a day. Readings from the same day are almost twins: same tide, same sun, same rain."),
        ("A Nina sorteou leituras soltas e mediu 97% na validação. Mas o modelo vai ser usado em **dias novos**. Quero treino, validação e teste com dias inteiros, sem misturar. Os dados são inventados, mas o problema é bem real.",
         "Nina drew individual readings at random and measured 97% on validation. But the model will be used on **new days**. I want train, validation and test made of whole days, never mixed. The data is made up, but the problem is very real.")], quem="tavares",
        termo=(("Vazamento por grupo", "Group leakage"), ("Quando exemplos de um mesmo grupo (dia, paciente, local) caem no treino e no teste: o modelo reconhece o grupo em vez de aprender a regra.", "When examples from the same group (day, patient, place) land in both train and test: the model recognises the group instead of learning the rule."))),
], [
    banca(("Quais destas divisões vazam informação para o teste?", "Which of these splits leak information into the test set?"),
          {"tipo": "classificar", "categorias": [{"id": "vaza", "texto": P("Vaza", "Leaks")}, {"id": "ok", "texto": P("Não vaza", "No leak")}], "itens": [
              {"texto": P("Sortear leituras soltas para treino e teste, misturando os dias", "Draw individual readings for train and test, mixing the days"), "certa": "vaza", "fb": P("Gêmeas do mesmo dia ficam dos dois lados: o teste vira reconhecimento.", "Twins from the same day end up on both sides: the test becomes recognition.")},
              {"texto": P("Guardar os dias 11 e 12 inteiros para o teste", "Keep days 11 and 12 whole for the test set"), "certa": "ok", "fb": P("Dias inteiros e posteriores: é exatamente a situação de uso.", "Whole, later days: exactly the situation the model will face.")},
              {"texto": P("A mesma leitura, duplicada, aparece no treino e no teste", "The same reading, duplicated, shows up in train and test"), "certa": "vaza", "fb": P("O modelo vê a resposta do teste durante o treino.", "The model sees the test answer during training.")},
              {"texto": P("Treinar com janeiro a outubro e testar em novembro e dezembro", "Train on January to October and test on November and December"), "certa": "ok", "fb": P("Respeita o tempo: o passado prevê o futuro.", "It respects time: the past predicts the future.")},
              {"texto": P("Escolher quais dias vão para o teste depois de ver onde o modelo vai melhor", "Pick which days go to the test after seeing where the model does best"), "certa": "vaza", "fb": P("O teste foi escolhido olhando o resultado. Deixou de ser prova.", "The test was chosen by looking at the result. It is no longer an exam.")}]},
          [("O teste parece com o que o modelo vai encontrar de verdade?", "Does the test look like what the model will really meet?"), ("Vaza quando algo do teste (a mesma leitura, o mesmo dia, o resultado) influencia o treino ou a escolha.", "It leaks when something from the test (the same reading, the same day, the result) influences training or choice."),
           ("Fotos do mesmo paciente no treino e no teste: o modelo aprende o paciente, não a doença.", "Scans of the same patient in train and test: the model learns the patient, not the disease.")],
          ("Divida pelo que vai ser novo de verdade: dias, pacientes, locais. E respeite a ordem do tempo.", "Split by what will truly be new: days, patients, places. And respect the order of time.")),
    codigo(("Use os dias 1 a 8 para treino, 9 e 10 para validação e 11 e 12 para teste. Confira que nenhum dia aparece em duas pilhas.", "Use days 1 to 8 for training, 9 and 10 for validation and 11 and 12 for testing. Check that no day appears in two piles."),
           '''import pandas as pd

dados = pd.read_csv("leituras.csv")

treino = dados[dados["dia"] <= 8]
validacao = dados[(dados["dia"] >= 9) & (dados["dia"] <= ___)]
teste = dados[dados["dia"] >= ___]

# dias que aparecem no treino e também no teste (deveria ser nenhum) || days in both train and test (should be none)
dias_comuns = set(treino["dia"]) & set(teste["dia"])
print("treino:", len(treino), "| «validação|validation»:", len(validacao), "| teste:", len(teste), "| «dias em comum|shared days»:", dias_comuns)

conjunto = ["treino" if d <= 8 else "validacao" if d <= 10 else "teste" for d in dados["dia"]]
plotar(dados["dia"], dados["temperatura"], classes=conjunto)''',
           '''import pandas as pd

dados = pd.read_csv("leituras.csv")

treino = dados[dados["dia"] <= 8]
validacao = dados[(dados["dia"] >= 9) & (dados["dia"] <= 10)]
teste = dados[dados["dia"] >= 11]

# dias que aparecem no treino e também no teste (deveria ser nenhum) || days in both train and test (should be none)
dias_comuns = set(treino["dia"]) & set(teste["dia"])
print("treino:", len(treino), "| «validação|validation»:", len(validacao), "| teste:", len(teste), "| «dias em comum|shared days»:", dias_comuns)

conjunto = ["treino" if d <= 8 else "validacao" if d <= 10 else "teste" for d in dados["dia"]]
plotar(dados["dia"], dados["temperatura"], classes=conjunto)''',
           [('len(validacao) == 16', "A validação são os dias 9 e 10: 16 leituras. O limite de cima é `10`.", "Validation is days 9 and 10: 16 readings. The upper limit is `10`."),
            ('len(teste) == 16', "O teste são os dias 11 e 12: 16 leituras. Comece no `11`.", "The test set is days 11 and 12: 16 readings. Start at `11`."),
            ('len(dias_comuns) == 0 and not set(validacao["dia"]) & set(teste["dia"])', "Há dias em duas pilhas ao mesmo tempo. Cada dia vai inteiro para uma pilha só.", "Some days are in two piles at once. Each day goes whole into one pile only."),
            ('len(treino) + len(validacao) + len(teste) == len(dados)', "Sobrou ou repetiu leitura: as três pilhas juntas devem ter as 96.", "Readings were left out or repeated: the three piles together must hold all 96."),
            ('len(_camadas) == 1', "Deixe o gráfico das leituras por dia na prancha.", "Keep the chart of readings by day on the board.")],
           [("Quais dias sobram depois do treino, e como eles se dividem?", "Which days are left after training, and how are they shared out?"), ("Filtre pela coluna `dia` com `>=` e `<=`: dias inteiros, nunca leituras soltas.", "Filter on the `day` column with `>=` and `<=`: whole days, never loose readings."),
            ("Para semanas 1 a 10, com 9 e 10 no teste: `dados[dados[\"semana\"] >= 9]`.", "For weeks 1 to 10, with 9 and 10 in the test: `data[data[\"week\"] >= 9]`.")],
           ("64, 16 e 16, sem nenhum dia em comum. Na prancha, cada dia forma um bloquinho de leituras parecidas: é por isso que misturar vazava.", "64, 16 and 16, with no shared day. On the board, each day forms a little block of similar readings: that is why mixing leaked."),
           pacotes=["pandas"], pecas=["10", "11", "12", "9"], arquivos=arq(leituras=csv(["dia", "hora", "temperatura", "salinidade", "turbidez"], _LEITURAS)),
           painel={"eixos": {"x": P("dia de coleta", "collection day"), "y": P("temperatura (°C)", "temperature (°C)")}}),
    escolha(("Com o sorteio que mistura dias, a validação deu 97%. Com dias inteiros, 78%. Que número vai para o relatório do Dr. Tavares?", "With the draw that mixes days, validation gave 97%. With whole days, 78%. Which number goes into Dr. Tavares's report?"), [
        op("78%, porque mede o modelo em dias que ele nunca viu", "78%, because it scores the model on days it never saw", "Isso. A estação vai usar o modelo em dias novos, e é isso que esse número mede.", "Yes. The station will use the model on new days, and that is what this number measures.", True),
        op("97%, porque o sorteio usou leituras de mais dias diferentes", "97%, because the draw used readings from more different days", "Usou, e por isso mesmo vazou: gêmeas do mesmo dia nos dois lados.", "It did, and that is exactly why it leaked: twins from the same day on both sides."),
        op("A média dos dois, 87,5%, para equilibrar otimismo e pessimismo", "The mean of both, 87.5%, to balance optimism and pessimism", "Misturar um número vazado com um honesto não dá um número honesto.", "Mixing a leaked number with an honest one does not give an honest number."),
        op("Nenhum: é preciso abrir o teste agora para decidir qual vale", "Neither: the test set must be opened now to decide which counts", "O teste não serve para escolher o jeito de validar. Ele fica para o fim.", "The test is not for choosing how to validate. It stays for the end.")],
        [("Onde o modelo vai ser usado de verdade?", "Where will the model really be used?"), ("A validação boa imita a situação de uso: aqui, dias novos.", "Good validation mimics real use: here, new days."),
         ("Um modelo de voz testado com frases das mesmas pessoas do treino parece ótimo, até ouvir uma voz nova.", "A voice model tested on sentences from the same people as in training looks great, until it hears a new voice.")],
        ("Valide do jeito que o modelo vai ser usado. Número bonito com vazamento não vale nada.", "Validate the way the model will be used. A pretty number with leakage is worth nothing.")),
], ("Exemplos do mesmo grupo (dia, local, paciente) vão inteiros para uma pilha só. Respeite o tempo: treine no passado, teste no futuro.", "Examples from the same group (day, place, patient) go whole into a single pile. Respect time: train on the past, test on the future."))
DESAFIO["entrega"] = P("A estação agora tem treino, validação e teste feitos de dias inteiros, e o teste está trancado na gaveta. Falta preparar as colunas para o modelo: é o próximo passo.",
                       "The station now has train, validation and test sets made of whole days, and the test set is locked in the drawer. The columns still need preparing for the model: that is the next step.")
