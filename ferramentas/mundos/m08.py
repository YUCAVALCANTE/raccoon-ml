"""Mundo 08 · Bayes: regra de Bayes com contagens, prior, independência condicional, MultinomialNB em texto curto e GaussianNB."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"relatorios": "reports", "novos": "new", "vetor": "vectorizer", "mare": "tide", "vermelha": "red", "juntas": "together", "independentes": "independent",
           "chama": "fiddler", "garra": "claw", "vocab": "vocab", "x_novos": "X_new"})


def _lista(pares):
    """Relatórios de campo: cada texto escrito nas duas línguas, palavra por palavra equivalente."""
    return "[\n    " + ",\n    ".join(f'"«{a}|{b}»"' for a, b in pares) + ",\n]"


# ---------- dados da lição 3 ----------
_L3_TREINO = _lista([
    ("água verde, espuma, cheiro forte", "green water, foam, strong smell"), ("peixes mortos, água verde", "dead fish, green water"),
    ("maré vermelha, espuma, calor", "red tide, foam, heat"), ("água turva, cheiro forte, peixes mortos", "murky water, strong smell, dead fish"),
    ("maré vermelha, peixes mortos", "red tide, dead fish"), ("espuma, água verde, calor", "foam, green water, heat"),
    ("água clara, garças, vento", "clear water, herons, wind"), ("maré alta, caranguejos ativos", "high tide, active crabs"),
    ("chuva fraca, água clara", "light rain, clear water"), ("garças, caranguejos ativos, maré baixa", "herons, active crabs, low tide"),
    ("vento forte, maré alta", "strong wind, high tide"), ("céu aberto, água clara, garças", "open sky, clear water, herons")])
_L3_NOVOS = _lista([("espuma, peixes mortos, maré alta", "foam, dead fish, high tide"), ("garças, água clara", "herons, clear water"), ("água verde, jacaré", "green water, alligator")])

# ---------- dados da missão ----------
_M_TREINO = _lista([
    ("maré vermelha, espuma, cheiro forte", "red tide, foam, strong smell"), ("maré vermelha, peixes mortos", "red tide, dead fish"),
    ("água verde, espuma", "green water, foam"), ("maré vermelha, água turva, calor", "red tide, murky water, heat"),
    ("peixes mortos, cheiro forte, calor", "dead fish, strong smell, heat"), ("maré vermelha, água verde", "red tide, green water"),
    ("maré vermelha, espuma, peixes mortos", "red tide, foam, dead fish"), ("água turva, espuma, calor", "murky water, foam, heat"),
    ("maré vermelha, cheiro forte", "red tide, strong smell"), ("maré vermelha, calor, água verde", "red tide, heat, green water"),
    ("peixes mortos, água turva", "dead fish, murky water"), ("maré vermelha, espuma", "red tide, foam"),
    ("água clara, garças, vento", "clear water, herons, wind"), ("maré alta, caranguejos ativos", "high tide, active crabs"),
    ("chuva fraca, água clara", "light rain, clear water"), ("garças, maré baixa", "herons, low tide"),
    ("vento forte, maré alta, chuva", "strong wind, high tide, rain"), ("céu aberto, água clara", "open sky, clear water"),
    ("caranguejos ativos, garças, céu aberto", "active crabs, herons, open sky"), ("maré baixa, água clara, vento", "low tide, clear water, wind"),
    ("chuva, água turva", "rain, murky water"), ("garças, caranguejos ativos", "herons, active crabs"),
    ("maré alta, céu aberto", "high tide, open sky"), ("água clara, chuva fraca, garças", "clear water, light rain, herons")])
_M_VAL = _lista([
    ("maré vermelha, peixes mortos, calor", "red tide, dead fish, heat"), ("espuma, água verde, cheiro forte", "foam, green water, strong smell"),
    ("água turva, peixes mortos", "murky water, dead fish"), ("maré vermelha, água turva", "red tide, murky water"),
    ("garças, água clara, vento", "herons, clear water, wind"), ("maré alta, caranguejos ativos, chuva", "high tide, active crabs, rain"),
    ("céu aberto, maré baixa", "open sky, low tide"), ("chuva, água turva, garças", "rain, murky water, herons")])

_CODIGO_L3 = '''from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# relatórios de campo (inventados); 1 = floração, 0 = normal || field reports (made up); 1 = bloom, 0 = normal
relatorios = ''' + _L3_TREINO + '''
rotulos = [1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]
relatorios_novos = ''' + _L3_NOVOS + '''

vetor = CountVectorizer()
x_treino = vetor.fit_transform(relatorios)
x_novos = vetor.transform(relatorios_novos)

modelo = {modelo}
modelo.fit(x_treino, rotulos)
previsoes = modelo.{metodo}(x_novos)
print("«previsões|predictions»:", previsoes.tolist())
print("«vocabulário|vocabulary»:", len(vetor.vocabulary_), "«palavras|words»")'''

_CODIGO_M = '''import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.dummy import DummyClassifier

# 1 = floração, 0 = normal || 1 = bloom, 0 = normal
relatorios_treino = ''' + _M_TREINO + '''
y_treino = [1] * 12 + [0] * 12
relatorios_val = ''' + _M_VAL + '''
y_val = [1, 1, 1, 1, 0, 0, 0, 0]

vetor = CountVectorizer(binary=True)  # 1 se a palavra aparece, 0 se não || 1 if the word appears, 0 if not
x_treino = vetor.fit_transform(relatorios_treino)
x_val = vetor.{transf}(relatorios_val)

modelo = {modelo}
modelo.fit(x_treino, y_treino)
acuracia = modelo.score(x_val, y_val)
base = DummyClassifier(strategy="most_frequent").fit(x_treino, y_treino).score(x_val, y_val)
print("Naive Bayes:", acuracia, "| baseline:", base)

# a suposição: dentro da classe floração, "maré" e "vermelha" aparecem de forma independente? || the assumption: within the bloom class, do "tide" and "red" appear independently?
m = x_treino.toarray()[np.array(y_treino) == 1]
vocab = vetor.vocabulary_
p_mare = m[:, vocab["«maré|tide»"]].mean()
p_vermelha = m[:, vocab["«vermelha|red»"]].mean()
p_juntas = (m[:, vocab["«maré|tide»"]] * m[:, vocab["«vermelha|red»"]]).mean()
independentes = {produto}
print("«se fossem independentes|if they were independent»:", round(independentes, 3), "| «de verdade|actually»:", round(p_juntas, 3))'''

MUNDO = {"numero": "08", "nome": "Bayes", "lugar": "m08", "ato": 2,
         "titulo": P("Contar para decidir", "Count to decide"),
         "abertura": P("Quantas vezes essa palavra apareceu em cada tipo de relatório? Com contagens e uma suposição ousada, dá para classificar texto em milissegundos.", "How often did this word show up in each kind of report? With counts and one bold assumption, you can classify text in milliseconds."),
         "competencia": P("Aplicar a regra de Bayes com contagens e o Naive Bayes, sabendo quando o pressuposto ingênuo quebra", "Apply Bayes' rule with counts and Naive Bayes, knowing when the naive assumption breaks")}

LICOES = [
    licao(("Contar para decidir", "Count to decide"), 4, [
        ideia(("A regra de Bayes com contagens", "Bayes' rule with counts"), [
            ("A equipe de campo escreve relatórios curtos: “água verde, espuma”. Alguns viram alerta de **floração de algas**. Pergunta: se um relatório fala em espuma, qual a chance de ser floração?",
             "The field team writes short reports: “green water, foam”. Some become **algae bloom** alerts. Question: if a report mentions foam, what is the chance it is a bloom?"),
            ("Sem fórmula: conte. Entre os relatórios **com espuma**, quantos eram floração? P(floração | espuma) = floração com espuma ÷ total com espuma.",
             "No formula needed: count. Among the reports **with foam**, how many were blooms? P(bloom | foam) = blooms with foam ÷ all reports with foam.")],
            tabela={"colunas": [P("relatórios", "reports"), P("com espuma", "with foam"), P("sem espuma", "without foam"), P("total", "total")],
                    "linhas": [[P("floração", "bloom"), 30, 10, 40], [P("normal", "normal"), 20, 140, 160], [P("total", "total"), 50, 150, 200]],
                    "legenda": P("200 relatórios de campo (inventados)", "200 field reports (made up)")}),
        ideia(("O prior pesa", "The prior matters"), [
            ("75% das florações têm espuma! Então todo relatório com espuma tem 75% de chance de ser floração, certo?",
             "75% of blooms have foam! So every report with foam has a 75% chance of being a bloom, right?"),
            ("Não. Floração é rara: só 40 de 200. Essa chance de base, antes de ler o relatório, é o **prior**. Como os normais são muitos, até os poucos normais com espuma pesam na conta.",
             "No. Blooms are rare: only 40 out of 200. That base chance, before reading the report, is the **prior**. Since normal reports are many, even the few normal ones with foam weigh in.")], quem="nina",
            termo=(("Prior (probabilidade a priori)", "Prior (prior probability)"), ("A chance de cada classe antes de olhar os atributos do exemplo. Aqui, 40/200 = 20% de floração.", "Each class's chance before looking at the example's features. Here, 40/200 = 20% bloom."))),
    ], [
        numero(("Pela tabela: entre os relatórios **com espuma**, qual a porcentagem de floração?", "From the table: among the reports **with foam**, what percentage are blooms?"), 60,
               [("Olhe só a coluna “com espuma”. Quantos são, e quantos desses são floração?", "Look only at the “with foam” column. How many are there, and how many of them are blooms?"), ("P(floração | espuma) = florações com espuma ÷ todos os relatórios com espuma.", "P(bloom | foam) = blooms with foam ÷ all reports with foam."), ("Se 12 de 20 alunos de óculos usam lente de contato à noite, a chance entre os de óculos é 12/20 = 60%.", "If 12 of 20 students who wear glasses use contacts at night, the chance among the glasses-wearers is 12/20 = 60%.")],
               ("30 de 50: 60%. Menos que os 75% da Nina, porque os normais com espuma (20) também entram no denominador.", "30 out of 50: 60%. Less than Nina's 75%, because normal reports with foam (20) also go into the denominator."), tol=0.5, unidade=("%", "%"),
               erros=[(75, "Essa é a chance de ter espuma **dado** que é floração (30/40). A pergunta é o contrário.", "That is the chance of foam **given** a bloom (30/40). The question is the reverse."), (15, "Você dividiu pelo total de 200. Conte só os relatórios com espuma.", "You divided by all 200. Count only the reports with foam."), (0.6, "Certo como fração. Escreva em porcentagem: 60.", "Right as a fraction. Write it as a percentage: 60.")]),
        escolha(("Por que o raciocínio da Nina (“75% das florações têm espuma, então espuma dá 75% de floração”) está errado?", "Why is Nina's reasoning (“75% of blooms have foam, so foam means a 75% bloom chance”) wrong?"), [
            op("Ela trocou P(espuma | floração) por P(floração | espuma) e esqueceu o prior", "She swapped P(foam | bloom) for P(bloom | foam) and forgot the prior", "Isso: as duas chances são diferentes, e a raridade da floração muda a conta.", "Yes: the two chances are different, and how rare blooms are changes the result.", True),
            op("Ela devia ter somado as chances de espuma nas duas classes em vez de dividir uma pela outra", "She should have added the foam chances of both classes instead of dividing one by the other", "Somar chances de classes diferentes não dá a resposta. A conta é florações com espuma sobre todos com espuma.", "Adding chances from different classes does not give the answer. It is blooms with foam over all with foam."),
            op("Nada errado: com 200 relatórios a diferença entre as duas chances desaparece sozinha", "Nothing wrong: with 200 reports the gap between the two chances disappears on its own", "Mais dados não igualam as duas chances. Elas medem coisas diferentes.", "More data does not make the two chances equal. They measure different things."),
            op("O erro é usar contagens em vez de médias", "The mistake is using counts instead of means", "Contar é exatamente o jeito certo aqui. O problema foi qual contagem dividir por qual.", "Counting is exactly right here. The problem was which count to divide by which.")],
            [("“Espuma entre florações” e “floração entre os com espuma” são o mesmo grupo?", "Are “foam among blooms” and “blooms among those with foam” the same group?"), ("A regra de Bayes liga as duas: P(floração | espuma) depende de P(espuma | floração) **e** do prior de floração.", "Bayes' rule links them: P(bloom | foam) depends on P(foam | bloom) **and** on the bloom prior."), ("Quase todo jogador de basquete é alto, mas a maioria das pessoas altas não joga basquete.", "Almost every basketball player is tall, but most tall people do not play basketball.")],
            ("P(A | B) não é P(B | A). Para passar de uma à outra, entra o prior.", "P(A | B) is not P(B | A). To go from one to the other, the prior comes in.")),
        banca(("Coloque em ordem os passos do Naive Bayes para classificar um relatório novo.", "Put the steps of Naive Bayes in order to classify a new report."),
              {"tipo": "ordenar", "cartoes": [
                  {"texto": P("Contar quantos relatórios de treino há de cada classe (o prior)", "Count how many training reports there are of each class (the prior)"), "fb": P("Primeiro a chance de base de cada classe.", "First, each class's base chance.")},
                  {"texto": P("Em cada classe, contar com que frequência cada palavra aparece", "Within each class, count how often each word appears"), "fb": P("As contagens por classe viram P(palavra | classe).", "Per-class counts become P(word | class).")},
                  {"texto": P("No relatório novo, multiplicar o prior pelas chances das palavras dele, classe por classe", "For the new report, multiply the prior by the chances of its words, class by class"), "fb": P("A multiplicação é onde entra a suposição ingênua.", "The multiplication is where the naive assumption comes in.")},
                  {"texto": P("Comparar as pontuações das classes", "Compare the class scores"), "fb": P("As pontuações só fazem sentido lado a lado.", "The scores only make sense side by side.")},
                  {"texto": P("Responder a classe de maior pontuação", "Answer the class with the highest score"), "fb": P("A maior pontuação é a previsão.", "The highest score is the prediction.")}]},
              [("O que dá para fazer antes de ver o relatório novo?", "What can you do before seeing the new report?"), ("Treino: contar classes e palavras. Previsão: multiplicar, comparar, escolher.", "Training: count classes and words. Prediction: multiply, compare, choose."), ("Para escolher um restaurante pelas avaliações: veja quantos de cada tipo existem, quantas notas boas cada um tem, combine e fique com o melhor.", "To pick a restaurant from reviews: see how many of each kind there are, how many good reviews each has, combine them and keep the best.")],
              ("Treinar um Naive Bayes é só contar. Prever é multiplicar as contagens e ficar com a maior.", "Training a Naive Bayes is just counting. Predicting is multiplying the counts and keeping the largest."),
              previsao=(("Antes de ordenar: treinar um Naive Bayes é demorado?", "Before ordering: is training a Naive Bayes slow?"),
                        [("Não: é basicamente contar", "No: it is basically counting"), ("Sim: ele ajusta pesos em várias rodadas", "Yes: it adjusts weights over many rounds"), ("Depende só do número de classes", "It depends only on the number of classes")], 0,
                        ("O treino é uma passada nos dados contando classes e palavras. Por isso o Naive Bayes é tão rápido.", "Training is one pass over the data counting classes and words. That is why Naive Bayes is so fast."))),
    ], ("P(classe | palavra) = contagem da palavra na classe ÷ contagem total da palavra. Não confunda com P(palavra | classe). O **prior** (chance de base) sempre entra.", "P(class | word) = count of the word in the class ÷ total count of the word. Do not confuse it with P(word | class). The **prior** (base chance) always comes in.")),

    licao(("Ingênuo de propósito", "Naive on purpose"), 5, [
        ideia(("A suposição ingênua", "The naive assumption"), [
            ("Para juntar várias palavras, o Naive Bayes **multiplica** as chances de cada uma, como se fossem independentes dentro da classe. Por isso “ingênuo”.",
             "To combine several words, Naive Bayes **multiplies** the chance of each one, as if they were independent within the class. Hence “naive”."),
            ("Pontuação de floração = prior × P(espuma | floração) × P(verde | floração) × … A classe de maior pontuação vence.",
             "Bloom score = prior × P(foam | bloom) × P(green | bloom) × … The class with the highest score wins.")],
            termo=(("Independência condicional", "Conditional independence"), ("Dentro de cada classe, saber um atributo não muda a chance do outro. É o que o Naive Bayes supõe, quase sempre de forma exagerada.", "Within each class, knowing one feature does not change the chance of another. It is what Naive Bayes assumes, almost always too strongly."))),
        ideia(("Quando quebra, e quando não importa", "When it breaks, and when it does not matter"), [
            ("“Maré” e “vermelha” quase sempre chegam juntas. O modelo conta a mesma pista duas vezes e fica **confiante demais**: probabilidades perto de 0 ou de 1.",
             "“Tide” and “red” almost always come together. The model counts the same clue twice and becomes **overconfident**: probabilities close to 0 or 1."),
            ("Mesmo assim, a classe de maior pontuação costuma continuar certa. Use o Naive Bayes para classificar e desconfie das probabilidades. E palavra nunca vista numa classe daria chance zero: a **suavização** (`alpha`) soma 1 em toda contagem.",
             "Even so, the highest-scoring class is often still right. Use Naive Bayes to classify and distrust its probabilities. And a word never seen in a class would give zero chance: **smoothing** (`alpha`) adds 1 to every count.")], quem="tavares"),
    ], [
        numero(("Prior de floração 0,2; P(espuma | floração) = 0,6; P(verde | floração) = 0,5. Qual é a pontuação ingênua de floração para “espuma, verde” (sem normalizar)?", "Bloom prior 0.2; P(foam | bloom) = 0.6; P(green | bloom) = 0.5. What is the naive bloom score for “foam, green” (unnormalised)?"), 0.06,
               [("O Naive Bayes soma ou multiplica as pistas?", "Does Naive Bayes add or multiply the clues?"), ("Pontuação = prior × P(palavra 1 | classe) × P(palavra 2 | classe).", "Score = prior × P(word 1 | class) × P(word 2 | class)."), ("Prior 0,5, chances 0,4 e 0,5: 0,5 × 0,4 × 0,5 = 0,1.", "Prior 0.5, chances 0.4 and 0.5: 0.5 × 0.4 × 0.5 = 0.1.")],
               ("0,2 × 0,6 × 0,5 = 0,06. Faz a mesma conta para “normal” e compara: a maior vence.", "0.2 × 0.6 × 0.5 = 0.06. Do the same for “normal” and compare: the larger wins."), tol=0.0005,
               erros=[(0.3, "Faltou o prior: multiplique também por 0,2.", "The prior is missing: also multiply by 0.2."), (1.3, "Você somou. O Naive Bayes multiplica.", "You added. Naive Bayes multiplies.")]),
        escolha(("Em qual par de atributos a suposição de independência, dentro da classe, quebra mais feio?", "For which pair of features does the within-class independence assumption break the worst?"), [
            op("Temperatura da água e temperatura do ar, medidas na mesma hora", "Water temperature and air temperature, measured at the same time", "Isso: uma acompanha a outra. Somar as duas é contar a mesma pista duas vezes.", "Yes: one tracks the other. Using both counts the same clue twice.", True),
            op("A palavra “garças” e a palavra “espuma” num relatório escrito pela equipe de campo", "The word “herons” and the word “foam” in a report written by the field team", "Não há motivo forte para uma puxar a outra. Esse par está mais perto da suposição.", "There is no strong reason for one to pull in the other. This pair is closer to the assumption."),
            op("O dia da semana e a altura da maré", "The weekday and the tide height", "Dia da semana não muda a maré: essas duas quase não dependem uma da outra.", "The weekday does not change the tide: these two barely depend on each other."),
            op("O número da ficha e a cor da tampa do frasco usado para guardar a amostra de água", "The record number and the colour of the cap of the jar used to store the water sample", "São quase aleatórios um em relação ao outro. Inúteis, talvez, mas não dependentes.", "They are nearly random with respect to each other. Useless, perhaps, but not dependent.")],
            [("Em qual par saber um valor já quase diz o outro?", "In which pair does knowing one value almost give away the other?"), ("A suposição quebra quando os atributos andam juntos dentro da mesma classe.", "The assumption breaks when features move together within the same class."), ("Altura e tamanho do sapato andam juntos: um modelo ingênuo que use os dois conta “pessoa grande” duas vezes.", "Height and shoe size move together: a naive model using both counts “big person” twice.")],
            ("Atributos que repetem a mesma informação deixam o Naive Bayes confiante demais.", "Features that repeat the same information make Naive Bayes overconfident.")),
        escolha(("A palavra “roxa” nunca apareceu nos relatórios normais de treino. Sem suavização, o que acontece com um relatório normal novo que diz “roxa”?", "The word “purple” never appeared in normal training reports. Without smoothing, what happens to a new normal report that says “purple”?"), [
            op("A pontuação de normal vira zero, não importa o resto do relatório", "The normal score becomes zero, whatever the rest of the report says", "Isso: P(roxa | normal) = 0 zera o produto inteiro. O `alpha` evita isso.", "Yes: P(purple | normal) = 0 wipes out the whole product. `alpha` prevents it.", True),
            op("O modelo ignora a palavra “roxa”", "The model ignores the word “purple”", "Ignorar é o que acontece com palavra fora do vocabulário. “Roxa” está no vocabulário, e em normal a chance dela é zero, que zera o produto.", "Ignoring is what happens to words outside the vocabulary. “Purple” is in the vocabulary, and its chance in normal reports is zero, which wipes out the product."),
            op("O modelo dá metade da chance para cada classe, porque a palavra não decide nada sozinha", "The model gives each class half the chance, because the word decides nothing by itself", "Não há esse empate automático. O zero derruba só a classe normal.", "There is no such automatic tie. The zero knocks out only the normal class."),
            op("O relatório vira normal com certeza, porque a palavra desconhecida reforça a classe maior", "The report becomes normal for sure, because the unknown word reinforces the larger class", "É o contrário: a palavra nunca vista em normal derruba a chance de normal.", "It is the opposite: a word never seen in normal reports kills the normal chance.")],
            [("Quanto vale P(roxa | normal) se a contagem é zero? E o produto?", "What is P(purple | normal) if the count is zero? And the product?"), ("Suavização de Laplace: soma `alpha` (em geral 1) a todas as contagens, para nenhuma chance ser zero.", "Laplace smoothing: add `alpha` (usually 1) to all counts, so no chance is zero."), ("Uma média feita multiplicando notas: um zero numa matéria zera tudo, mesmo com 10 nas outras.", "An average made by multiplying grades: one zero in a subject wipes out everything, even with 10 in the others.")],
            ("Contagem zero zera o produto. O `alpha` do Naive Bayes do scikit-learn já vem 1 por isso.", "A zero count wipes out the product. scikit-learn's Naive Bayes `alpha` defaults to 1 for that reason.")),
    ], ("O Naive Bayes **multiplica** as chances supondo independência dentro da classe. Atributos que andam juntos deixam as probabilidades exageradas. Contagem zero zera tudo: use **suavização** (`alpha`).", "Naive Bayes **multiplies** the chances, assuming independence within the class. Features that move together exaggerate the probabilities. A zero count wipes everything out: use **smoothing** (`alpha`).")),

    licao(("Bayes em Python", "Bayes in Python"), 7, [
        ideia(("Texto vira contagem", "Text becomes counts"), [
            ("O `CountVectorizer` aprende o **vocabulário** do treino e transforma cada relatório numa linha de contagens: uma coluna por palavra. O `MultinomialNB` faz as contas da regra de Bayes nessas contagens.",
             "`CountVectorizer` learns the training **vocabulary** and turns each report into a row of counts: one column per word. `MultinomialNB` runs Bayes' rule on those counts."),
            ("Vocabulário se aprende só no treino (`fit_transform`); os relatórios novos só passam por `transform`.", "The vocabulary is learned on training only (`fit_transform`); new reports only go through `transform`.")],
            trecho=P('from sklearn.feature_extraction.text import CountVectorizer\nfrom sklearn.naive_bayes import MultinomialNB\n\nvetor = CountVectorizer()\nx_treino = vetor.fit_transform(relatorios)\nmodelo = MultinomialNB().fit(x_treino, rotulos)',
                     'from sklearn.feature_extraction.text import CountVectorizer\nfrom sklearn.naive_bayes import MultinomialNB\n\nvectorizer = CountVectorizer()\nX_train = vectorizer.fit_transform(reports)\nmodel = MultinomialNB().fit(X_train, labels)')),
        ideia(("Dois sabores", "Two flavours"), [
            ("Para palavras, `MultinomialNB`. Para medições contínuas, como largura e comprimento, `GaussianNB`: ele supõe que, em cada classe, cada medição segue uma curva normal com média e desvio próprios.",
             "For words, `MultinomialNB`. For continuous measurements, like width and length, `GaussianNB`: it assumes that, in each class, each measurement follows a normal curve with its own mean and deviation."),
            ("Nos dois, o treino é contar ou tirar médias. Rapidíssimo, ótimo como primeiro modelo depois da baseline.", "In both, training is counting or taking means. Very fast, great as a first model after the baseline.")], quem="tavares"),
    ], [
        codigo(("Classifique três relatórios novos com Naive Bayes. Complete o modelo e o método que dá a resposta.", "Classify three new reports with Naive Bayes. Fill in the model and the method that gives the answer."),
               _CODIGO_L3.format(modelo="___()", metodo="___"),
               _CODIGO_L3.format(modelo="MultinomialNB()", metodo="predict"),
               [('_usa(_codigo, "MultinomialNB") and type(modelo).__name__ == "MultinomialNB"', "Para contagens de palavras, use `MultinomialNB()`.", "For word counts, use `MultinomialNB()`."),
                ('len(previsoes) == 3 and set(previsoes) <= {0, 1}', "A resposta de cada relatório vem de `modelo.predict(x_novos)`.", "Each report's answer comes from `model.predict(X_new)`."),
                ('list(previsoes) == [1, 0, 1]', "As previsões deveriam ser [1, 0, 1]. Não mude os relatórios.", "The predictions should be [1, 0, 1]. Do not change the reports."),
                ('"«previsões|predictions»" in _saida', "Não apague o `print` das previsões.", "Do not delete the predictions `print`.")],
               [("Qual Naive Bayes trabalha com contagens de palavras?", "Which Naive Bayes works with word counts?"), ("`MultinomialNB()` para contagens; `predict` devolve a classe de cada linha.", "`MultinomialNB()` for counts; `predict` returns each row's class."), ("Com o DummyClassifier era `modelo.predict(X)`. O ritual é o mesmo.", "With DummyClassifier it was `model.predict(X)`. Same ritual.")],
               ("[1, 0, 1]. O terceiro tem “jacaré”, que não está no vocabulário: o vetorizador ignora, e “água verde” decide. Treinar levou milissegundos.", "[1, 0, 1]. The third has “alligator”, which is not in the vocabulary: the vectorizer ignores it, and “green water” decides. Training took milliseconds."),
               pacotes=["sklearn"], pecas=["MultinomialNB", "GaussianNB", "predict", "fit"], semPrancha=True),
        codigo(("Agora medições: separe chama-maré de aratu pela largura da carapaça e pelo tamanho da garra, com `GaussianNB`, e compare com a baseline.", "Now measurements: tell fiddler crabs from mangrove tree crabs by shell width and claw size, with `GaussianNB`, and compare with the baseline."),
               '''import numpy as np
from sklearn.naive_bayes import GaussianNB
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import train_test_split

# caranguejos inventados: 1 = chama-maré (garra grande), 0 = aratu || made-up crabs: 1 = fiddler crab (big claw), 0 = mangrove tree crab
rng = np.random.default_rng(28)
n = 120
chama = (rng.random(n) < 0.4).astype(int)
largura = np.where(chama == 1, rng.normal(22, 3, n), rng.normal(30, 4, n))
garra = np.where(chama == 1, rng.normal(28, 5, n), rng.normal(14, 4, n))
X = np.column_stack([largura, garra])
x_treino, x_val, y_treino, y_val = train_test_split(X, chama, test_size=0.3, random_state=0)

modelo = ___
modelo.fit(x_treino, y_treino)
acuracia = modelo.score(___, ___)
base = DummyClassifier(strategy="most_frequent").fit(x_treino, y_treino).score(x_val, y_val)
print("GaussianNB:", round(acuracia, 3), "| baseline:", round(base, 3))
print("«médias por classe|means per class»:", modelo.theta_.round(1).tolist())

fronteira(modelo, X)
plotar(X[:, 0], X[:, 1], classes=chama)''',
               '''import numpy as np
from sklearn.naive_bayes import GaussianNB
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import train_test_split

# caranguejos inventados: 1 = chama-maré (garra grande), 0 = aratu || made-up crabs: 1 = fiddler crab (big claw), 0 = mangrove tree crab
rng = np.random.default_rng(28)
n = 120
chama = (rng.random(n) < 0.4).astype(int)
largura = np.where(chama == 1, rng.normal(22, 3, n), rng.normal(30, 4, n))
garra = np.where(chama == 1, rng.normal(28, 5, n), rng.normal(14, 4, n))
X = np.column_stack([largura, garra])
x_treino, x_val, y_treino, y_val = train_test_split(X, chama, test_size=0.3, random_state=0)

modelo = GaussianNB()
modelo.fit(x_treino, y_treino)
acuracia = modelo.score(x_val, y_val)
base = DummyClassifier(strategy="most_frequent").fit(x_treino, y_treino).score(x_val, y_val)
print("GaussianNB:", round(acuracia, 3), "| baseline:", round(base, 3))
print("«médias por classe|means per class»:", modelo.theta_.round(1).tolist())

fronteira(modelo, X)
plotar(X[:, 0], X[:, 1], classes=chama)''',
               [('type(modelo).__name__ == "GaussianNB"', "Para medições contínuas, use `GaussianNB()`.", "For continuous measurements, use `GaussianNB()`."),
                ('acuracia < 0.99', "A acurácia deve ser medida na validação: `x_val, y_val`.", "Accuracy must be measured on validation: `X_val, y_val`."),
                ('acuracia > base + 0.2', "O GaussianNB deveria ganhar com folga da baseline. Confira o `score(x_val, y_val)`.", "GaussianNB should beat the baseline comfortably. Check `score(X_val, y_val)`."),
                ('len(_camadas) == 2', "Deixe a fronteira e os pontos na prancha.", "Keep the boundary and the points on the board.")],
               [("Qual Naive Bayes supõe curvas normais em cada classe?", "Which Naive Bayes assumes normal curves in each class?"), ("`GaussianNB()`; a acurácia é `modelo.score(x_val, y_val)`.", "`GaussianNB()`; accuracy is `model.score(X_val, y_val)`."), ("No exercício anterior era `MultinomialNB()`. Troque o sabor, mantenha o ritual.", "In the previous exercise it was `MultinomialNB()`. Change the flavour, keep the ritual.")],
               ("Perto de 97% contra 64% da baseline. As médias por classe mostram o que o modelo aprendeu: chama-maré tem carapaça menor e garra bem maior.", "About 97% against the baseline's 64%. The per-class means show what the model learned: fiddler crabs have a smaller shell and a much bigger claw."),
               pacotes=["sklearn"], pecas=["GaussianNB()", "MultinomialNB()", "x_val, y_val", "x_treino, y_treino"], painel={"eixos": {"x": P("largura da carapaça (mm)", "shell width (mm)"), "y": P("garra (mm)", "claw (mm)")}}),
        escolha(("Um relatório novo diz “água verde, jacaré”, e “jacaré” nunca apareceu no treino. O que o `CountVectorizer` faz com essa palavra?", "A new report says “green water, alligator”, and “alligator” never appeared in training. What does `CountVectorizer` do with that word?"), [
            op("Ignora: só existem colunas para palavras do vocabulário aprendido no treino", "Ignores it: there are only columns for the words learned in training", "Isso: `transform` não cria colunas novas. A palavra some, e o resto decide.", "Yes: `transform` creates no new columns. The word disappears, and the rest decides.", True),
            op("Cria uma coluna nova para “jacaré” e treina o modelo outra vez com o relatório novo", "Creates a new column for “alligator” and retrains the model with the new report", "Isso mudaria o modelo a cada relatório. `transform` usa só o vocabulário do treino.", "That would change the model with every report. `transform` only uses the training vocabulary."),
            op("Dá erro, porque o vetorizador não aceita nenhuma palavra que não tenha visto antes", "Raises an error, because the vectorizer accepts no word it has not seen before", "Não dá erro: palavras desconhecidas são simplesmente descartadas.", "No error: unknown words are simply dropped."),
            op("Troca “jacaré” por “caranguejos”, a palavra mais parecida", "Swaps “alligator” for “crabs”, the closest word", "O vetorizador não sabe nada de significado: ele só conta palavras exatas.", "The vectorizer knows nothing about meaning: it only counts exact words.")],
            [("Quantas colunas tem a matriz depois do `fit_transform` no treino? Ela muda depois?", "How many columns does the matrix have after `fit_transform` on training? Does it change later?"), ("O vocabulário é fixado no `fit`. No `transform`, palavra fora do vocabulário não conta.", "The vocabulary is fixed at `fit`. At `transform`, a word outside the vocabulary does not count."), ("Uma planilha com colunas fixas: se chega um dado sem coluna, ele simplesmente não entra.", "A spreadsheet with fixed columns: if a value arrives with no column for it, it simply does not go in.")],
            ("O vocabulário vem do treino. Palavra nova é ignorada, e isso é bom: nada da validação vaza para o modelo.", "The vocabulary comes from training. A new word is ignored, and that is good: nothing from validation leaks into the model.")),
    ], ("`CountVectorizer` (vocabulário do treino) + `MultinomialNB` para texto; `GaussianNB` para medições. Rápidos e bons como primeiro modelo depois da baseline.", "`CountVectorizer` (training vocabulary) + `MultinomialNB` for text; `GaussianNB` for measurements. Fast and good as a first model after the baseline.")),
]

DESAFIO = licao(("Relatórios de campo", "Field reports"), 9, [
    ideia(("Classificar e conferir", "Classify and check"), [
        ("Quero um classificador de relatórios de campo: floração ou normal. E quero que você confira a suposição ingênua numa palavra que me preocupa: “maré vermelha” sempre vem junto.",
         "I want a field-report classifier: bloom or normal. And I want you to check the naive assumption on a phrase that worries me: “red tide” always comes as a pair."),
        ("Se as palavras fossem independentes dentro da classe floração, a chance de aparecerem juntas seria o produto das chances de cada uma. Compare com a frequência de verdade.",
         "If the words were independent within the bloom class, the chance of seeing them together would be the product of each one's chance. Compare that with the actual frequency.")], quem="tavares"),
], [
    codigo(("Complete o vetorizador na validação, o modelo e a conta de “se fossem independentes”.", "Fill in the vectorizer on validation, the model and the “if they were independent” calculation."),
           _CODIGO_M.format(transf="___", modelo="___()", produto="___"),
           _CODIGO_M.format(transf="transform", modelo="MultinomialNB()", produto="p_mare * p_vermelha"),
           [('type(modelo).__name__ == "MultinomialNB"', "Para palavras, `MultinomialNB()`.", "For words, `MultinomialNB()`."),
            ('_usa(_codigo, "transform") and len(vetor.vocabulary_) == x_treino.shape[1]', "Na validação, só `transform`: o vocabulário é o do treino.", "On validation, only `transform`: the vocabulary is the training one."),
            ('acuracia > base', "O modelo deveria ganhar da baseline na validação.", "The model should beat the baseline on validation."),
            ('_perto(independentes, p_mare * p_vermelha)', "Se fossem independentes, a chance de virem juntas seria o produto: `p_mare * p_vermelha`.", "If they were independent, the chance of both would be the product: `p_tide * p_red`."),
            ('p_juntas > independentes + 0.1', "Não mude os relatórios: “maré vermelha” precisa continuar vindo junta.", "Do not change the reports: “red tide” must keep coming as a pair.")],
           [("Que método usa o vocabulário já aprendido, sem aprender outro?", "Which method uses the vocabulary already learned, without learning a new one?"), ("`vetor.transform(relatorios_val)`, `MultinomialNB()` e, para independentes, P(A e B) = P(A) × P(B).", "`vectorizer.transform(reports_val)`, `MultinomialNB()` and, for independent events, P(A and B) = P(A) × P(B)."), ("Duas moedas independentes: P(cara e cara) = 0,5 × 0,5 = 0,25.", "Two independent coins: P(heads and heads) = 0.5 × 0.5 = 0.25.")],
           ("Acurácia de 100% na validação contra 50% da baseline (são só 8 relatórios, então é cedo para festa). E a suposição quebra: independentes dariam 0,44, mas juntas aparecem em 0,67 dos relatórios de floração.", "100% accuracy on validation against the baseline's 50% (only 8 reports, so it is early to celebrate). And the assumption breaks: independent would give 0.44, but they appear together in 0.67 of bloom reports."),
           pacotes=["sklearn"], pecas=["transform", "fit_transform", "MultinomialNB", "p_mare * p_vermelha", "p_mare + p_vermelha"], semPrancha=True),
    escolha(("Independentes dariam 0,44; juntas aparecem em 0,67. O que vai para o relatório?", "Independent would give 0.44; together they appear in 0.67. What goes into the report?"), [
        op("A suposição quebra: as probabilidades saem exageradas, mesmo com a classificação boa", "The assumption breaks: the probabilities come out exaggerated, even with good classification", "Isso: a pista “maré vermelha” é contada duas vezes. Classifica bem, mas a confiança é inflada.", "Yes: the “red tide” clue is counted twice. It classifies well, but the confidence is inflated.", True),
        op("O modelo está errado e precisa ser descartado, porque o Naive Bayes só funciona com independência perfeita", "The model is wrong and must be thrown away, because Naive Bayes only works with perfect independence", "A independência perfeita quase nunca existe, e o modelo classificou bem. O cuidado é com as probabilidades.", "Perfect independence almost never exists, and the model classified well. The caution is about the probabilities."),
        op("Nada a relatar: 0,44 e 0,67 estão perto o bastante", "Nothing to report: 0.44 and 0.67 are close enough", "É uma diferença grande, e vem da língua: “maré vermelha” é uma expressão, não duas pistas.", "It is a big gap, and it comes from language: “red tide” is one expression, not two clues."),
        op("A acurácia de 100% prova que a suposição vale, então as probabilidades do modelo podem ir direto para o alerta", "The 100% accuracy proves the assumption holds, so the model's probabilities can go straight into the alert", "Acurácia mede acerto da classe, não calibração. E 8 relatórios são poucos.", "Accuracy measures getting the class right, not calibration. And 8 reports are few.")],
        [("Se as palavras andam juntas, o modelo está contando a mesma pista quantas vezes?", "If the words move together, how many times is the model counting the same clue?"), ("Dependência entre atributos infla as probabilidades do Naive Bayes, mas a classe vencedora costuma continuar certa. Dá para juntar a expressão num token só (`ngram_range=(1, 2)`).", "Dependence between features inflates Naive Bayes probabilities, but the winning class often stays right. You can merge the phrase into one token (`ngram_range=(1, 2)`)."), ("Duas testemunhas que só repetem o que a primeira disse não valem como três testemunhas.", "Two witnesses who only repeat what the first one said are not worth three witnesses.")],
        ("Relatório honesto: classifica bem, a suposição quebra em “maré vermelha”, e as probabilidades não servem como confiança sem ajuste.", "Honest report: it classifies well, the assumption breaks on “red tide”, and the probabilities are not usable as confidence without adjustment.")),
], ("Naive Bayes classifica rápido e bem, mas confira a suposição: palavras que andam juntas inflam as probabilidades.", "Naive Bayes classifies quickly and well, but check the assumption: words that move together inflate the probabilities."))
DESAFIO["entrega"] = P("Os relatórios de campo agora chegam já classificados. O alerta usa a classe do Naive Bayes, e o relatório avisa: a probabilidade é exagerada porque “maré vermelha” conta duas vezes.", "Field reports now arrive already classified. The alert uses the Naive Bayes class, and the report warns: the probability is exaggerated because “red tide” counts twice.")
