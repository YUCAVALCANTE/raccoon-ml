"""Mundo 18 · Challenge: projeto final reproduzível, do dado ao relatório de limites, com o UCI Wine (CC BY 4.0)."""
from base import P, banca, codigo, escolha, ideia, licao, numero, op, glossario

glossario({"rodar": "run", "primeira": "first", "segunda": "second", "imputar": "impute", "escala": "scaler", "doente": "sick",
           "notas": "scores", "nota": "score", "candidatos": "candidates", "escolhido": "chosen", "final": "final", "logistica": "logistic",
           "sem_escala": "unscaled", "base_cv": "baseline_cv", "nota_teste": "test_score", "limites": "limits", "fonte": "source",
           "salinidade": "salinity", "nota_sem": "score_unscaled", "nota_com": "score_scaled", "metrica": "metric"})

MUNDO = {"numero": "18", "nome": "Challenge", "lugar": "m18", "ato": 4,
         "titulo": P("Do dado ao relatório", "From data to report"),
         "abertura": P("Tudo o que a estação aprendeu cabe num projeto só: pergunta, baseline, pipeline sem vazamento, comparação honesta, teste usado uma vez e um relatório que diz o que o modelo não sabe.",
                       "Everything the station learned fits in one project: question, baseline, leak-free pipeline, honest comparison, a test used once and a report that says what the model does not know."),
         "competencia": P("Entregar um projeto de ML reproduzível, do dado cru ao relatório de limites", "Deliver a reproducible ML project, from raw data to a limitations report")}

# O projeto final usa um conjunto público e licenciado que já vem no scikit-learn.
FONTE = P("UCI Wine: Aeberhard e Forina (1991), UCI Machine Learning Repository, doi:10.24432/C5PC7J. Licença CC BY 4.0. Vem com o scikit-learn (`load_wine`).",
          "UCI Wine: Aeberhard and Forina (1991), UCI Machine Learning Repository, doi:10.24432/C5PC7J. Licence CC BY 4.0. Ships with scikit-learn (`load_wine`).")

VINHO = '''from sklearn.datasets import load_wine
from sklearn.model_selection import cross_val_score, train_test_split

# UCI Wine (Aeberhard e Forina, 1991), licença CC BY 4.0, vem com o scikit-learn || UCI Wine (Aeberhard and Forina, 1991), licence CC BY 4.0, ships with scikit-learn
dados = load_wine(as_frame=True)
x, y = dados.data, dados.target'''

SEPARA = '''x_treino, x_teste, y_treino, y_teste = train_test_split(x, y, test_size=0.25, stratify=y, random_state=1)'''

LICOES = [
    licao(("Mesmo resultado amanhã", "Same result tomorrow"), 4, [
        ideia(("O 0.94 que virou 0.91", "The 0.94 that became 0.91"), [
            ("Rodei meu caderno de novo para mostrar ao Dr. Tavares e a acurácia mudou de 0.94 para 0.91. Eu não mexi em nada!",
             "I ran my notebook again to show Dr. Tavares and the accuracy changed from 0.94 to 0.91. I did not touch anything!"),
            ("Mexeu, sim: o acaso. A divisão de treino e teste, as árvores da floresta e o embaralhamento das dobras são sorteios. Sem `random_state`, cada rodada sorteia de novo.",
             "Something did change: chance. The train/test split, the forest's trees and fold shuffling are all random draws. Without `random_state`, every run draws again.")], quem="nina",
            termo=(("Reprodutibilidade", "Reproducibility"), ("Outra pessoa, com o mesmo código e os mesmos dados, chega aos mesmos números.", "Someone else, with the same code and data, gets the same numbers."))),
        ideia(("O que anotar", "What to write down"), [
            ("Um resultado reproduzível leva junto: a semente de cada sorteio, as **versões** do Python e das bibliotecas, a fonte e a data dos dados, e um código que roda de cima a baixo sem ajuda.",
             "A reproducible result comes with: the seed of every random draw, the **versions** of Python and the libraries, the data source and date, and code that runs top to bottom unaided."),
            ("Versões importam: um padrão que muda de uma versão para outra muda o número no fim.", "Versions matter: a default that changes between versions changes the final number.")], quem="tavares",
            trecho=P('import sklearn\nprint("scikit-learn", sklearn.__version__)\nmodelo = RandomForestClassifier(n_estimators=30, random_state=42)',
                     'import sklearn\nprint("scikit-learn", sklearn.__version__)\nmodel = RandomForestClassifier(n_estimators=30, random_state=42)')),
    ], [
        escolha(("Por que a acurácia da Nina mudou de 0.94 para 0.91 sem ela mexer no código?", "Why did Nina's accuracy change from 0.94 to 0.91 without her touching the code?"), [
            op("Os sorteios da divisão e das árvores não tinham semente fixa", "The split and tree draws had no fixed seed", "Isso. Cada rodada sorteou outro teste e outras árvores.", "Yes. Each run drew a different test set and different trees.", True),
            op("O modelo continuou aprendendo entre uma rodada e outra, com os dados da primeira", "The model kept learning between runs, using data from the first one", "Um modelo do scikit-learn não guarda nada entre rodadas de um caderno reiniciado.", "A scikit-learn model keeps nothing between runs of a restarted notebook."),
            op("O computador fez uma conta errada, o que acontece com números de ponto flutuante", "The computer miscalculated, which happens with floating-point numbers", "Arredondamento não mexe 3 pontos na acurácia. O acaso dos sorteios, sim.", "Rounding does not move accuracy by 3 points. Random draws do."),
            op("O teste vazou na primeira rodada, e a segunda mostra o número verdadeiro", "The test leaked in the first run, and the second shows the true number", "Nada vazou. As duas são estimativas legítimas com sorteios diferentes.", "Nothing leaked. Both are legitimate estimates with different draws.")],
            [("Quais etapas do código sorteiam alguma coisa?", "Which steps of the code draw something at random?"),
             ("Divisão, bootstrap das árvores, embaralhamento: todos precisam de `random_state` para repetir.", "Splitting, tree bootstrapping, shuffling: all need `random_state` to repeat."),
             ("Embaralhar um baralho duas vezes dá ordens diferentes, a menos que você sempre comece da mesma semente.", "Shuffling a deck twice gives different orders, unless you always start from the same seed.")],
            ("Fixe `random_state` em tudo que sorteia. E lembre: a diferença entre 0.94 e 0.91 também mostra quanto o número varia com o acaso.", "Fix `random_state` in everything that draws. And remember: the gap between 0.94 and 0.91 also shows how much the number varies by chance.")),
        banca(("Cada hábito ajuda ou atrapalha a reproduzir o resultado?", "Does each habit help or hurt reproducing the result?"),
              {"tipo": "classificar", "categorias": [{"id": "sim", "texto": P("Ajuda a reproduzir", "Helps reproduce")}, {"id": "nao", "texto": P("Atrapalha", "Hurts")}], "itens": [
                  {"texto": P("`random_state` fixo na divisão e no modelo", "`random_state` fixed in the split and the model"), "certa": "sim", "fb": P("Mesmos sorteios, mesmos números.", "Same draws, same numbers.")},
                  {"texto": P("Imprimir as versões do scikit-learn e do numpy no relatório", "Printing the scikit-learn and numpy versions in the report"), "certa": "sim", "fb": P("Quem repetir sabe com que ferramentas o número saiu.", "Whoever repeats it knows which tools produced the number.")},
                  {"texto": P("Um script que lê o arquivo cru e roda de cima a baixo", "A script that reads the raw file and runs top to bottom"), "certa": "sim", "fb": P("Nada depende de passos feitos à mão e esquecidos.", "Nothing depends on manual, forgotten steps.")},
                  {"texto": P("Células do caderno rodadas fora de ordem até dar certo", "Notebook cells run out of order until it works"), "certa": "nao", "fb": P("A ordem que deu certo não fica registrada em lugar nenhum.", "The order that worked is not recorded anywhere.")},
                  {"texto": P("Baixar “a versão mais nova” dos dados, sem anotar data nem versão", "Downloading “the latest version” of the data, without noting date or version"), "certa": "nao", "fb": P("Amanhã a versão mais nova é outra, e o número muda.", "Tomorrow the latest version is different, and the number changes.")}]},
              [("Daqui a um ano, outra pessoa conseguiria refazer exatamente isso?", "A year from now, could someone else redo exactly this?"),
               ("Ajuda: sementes, versões, dados identificados, código que roda sozinho. Atrapalha: passos manuais e coisas sem registro.", "Helps: seeds, versions, identified data, code that runs on its own. Hurts: manual steps and unrecorded things."),
               ("Uma receita que diz “farinha, um pouco” não se repete; “200 g de farinha de trigo tipo 1” se repete.", "A recipe saying “some flour” cannot be repeated; “200 g of plain wheat flour” can.")],
              ("Reproduzir é poder refazer: sementes fixas, versões anotadas, dados identificados e um código que roda do início ao fim.", "Reproducing means being able to redo: fixed seeds, recorded versions, identified data and code that runs from start to finish.")),
        codigo(("Fixe a semente nos dois sorteios para que as duas rodadas deem o mesmo número, e imprima as versões.", "Fix the seed in both random draws so the two runs give the same number, and print the versions."),
               '''import numpy as np
import sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(18)
x = rng.normal(0, 1, (200, 4))
y = (x[:, 0] + 0.5 * x[:, 1] + rng.normal(0, 1, 200) > 0).astype(int)

def rodar():
    x_treino, x_teste, y_treino, y_teste = train_test_split(x, y, test_size=0.3, ___)
    modelo = RandomForestClassifier(n_estimators=30, ___).fit(x_treino, y_treino)
    return modelo.score(x_teste, y_teste)

primeira, segunda = rodar(), rodar()
print("«primeira rodada|first run»:", round(primeira, 3), "| «segunda rodada|second run»:", round(segunda, 3))
print("numpy", np.__version__, "| scikit-learn", sklearn.__version__)''',
               '''import numpy as np
import sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(18)
x = rng.normal(0, 1, (200, 4))
y = (x[:, 0] + 0.5 * x[:, 1] + rng.normal(0, 1, 200) > 0).astype(int)

def rodar():
    x_treino, x_teste, y_treino, y_teste = train_test_split(x, y, test_size=0.3, random_state=42)
    modelo = RandomForestClassifier(n_estimators=30, random_state=42).fit(x_treino, y_treino)
    return modelo.score(x_teste, y_teste)

primeira, segunda = rodar(), rodar()
print("«primeira rodada|first run»:", round(primeira, 3), "| «segunda rodada|second run»:", round(segunda, 3))
print("numpy", np.__version__, "| scikit-learn", sklearn.__version__)''',
               [('len(re.findall(r"random_state *=", _codigo)) >= 2', "Os dois sorteiam: a divisão e a floresta. Fixe `random_state` nos dois.", "Both draw at random: the split and the forest. Fix `random_state` in both."),
                ('primeira == segunda', "As duas rodadas ainda deram números diferentes. Use a semente nos dois lugares.", "The two runs still gave different numbers. Use the seed in both places."),
                ('"scikit-learn" in _saida and sklearn.__version__ in _saida', "Mantenha a linha que imprime as versões.", "Keep the line that prints the versions.")],
               [("Quais duas chamadas sorteiam alguma coisa?", "Which two calls draw something at random?"),
                ("As duas aceitam o mesmo argumento: `random_state=` com um número inteiro.", "Both accept the same argument: `random_state=` with an integer."),
                ("Num `KFold(n_splits=5, shuffle=True, random_state=0)`, a semente também fixa o embaralhamento.", "In `KFold(n_splits=5, shuffle=True, random_state=0)`, the seed also fixes the shuffle.")],
               ("Duas rodadas, o mesmo número, e as versões impressas ao lado. Qualquer pessoa com esse código chega ao mesmo resultado.", "Two runs, the same number, and the versions printed beside it. Anyone with this code gets the same result."),
               pacotes=["sklearn"], pecas=["random_state=42", "shuffle=True", "n_jobs=1"], semPrancha=True),
    ], ("Fixe `random_state` em tudo que sorteia, anote as versões e a origem dos dados, e deixe um código que roda de cima a baixo.", "Fix `random_state` in everything that draws, record versions and the data's origin, and leave code that runs top to bottom.")),

    licao(("Um Pipeline do dado cru à previsão", "One Pipeline from raw data to prediction"), 5, [
        ideia(("Uma peça só", "A single piece"), [
            ("Um `Pipeline` encadeia as etapas: preencher faltantes, padronizar, modelo. No `fit`, cada etapa aprende **só com o treino**; no `predict`, aplica o que aprendeu ao dado novo.",
             "A `Pipeline` chains the steps: fill missing values, standardise, model. On `fit`, each step learns **from training only**; on `predict`, it applies what it learned to new data."),
            ("Dentro do `cross_val_score`, o pipeline inteiro é reajustado em cada dobra. A média do imputador e a escala nunca veem a validação. E o que vai para a estação é um objeto só, do dado cru à previsão.",
             "Inside `cross_val_score`, the whole pipeline is refitted on every fold. The imputer's median and the scaler never see validation. And what ships to the station is a single object, from raw data to prediction.")],
            termo=(("Pipeline", "Pipeline"), ("Uma sequência de etapas de pré-processamento e um modelo que se comporta como um modelo só: fit, predict, score.", "A sequence of preprocessing steps and a model that behaves as one model: fit, predict, score."))),
        ideia(("A ordem do projeto", "The project's order"), [
            ("A ordem importa tanto quanto as peças. O teste vai para a gaveta logo no começo e só sai no fim, uma vez.",
             "The order matters as much as the pieces. The test goes in a drawer at the very start and only comes out at the end, once."),
            ("Entre uma coisa e outra: baseline, pipeline, comparação por validação cruzada no treino, e o escolhido treinado com o treino inteiro.",
             "In between: baseline, pipeline, comparison by cross-validation on training, and the winner trained on the whole training set.")], quem="tavares"),
    ], [
        banca(("Ponha em ordem as etapas do projeto final.", "Put the final project's steps in order."),
              {"tipo": "ordenar", "cartoes": [
                  {"texto": P("Definir a pergunta, o alvo e a métrica", "Define the question, the target and the metric"), "fb": P("Sem saber o que é acertar, nenhum número quer dizer nada.", "Without knowing what success is, no number means anything.")},
                  {"texto": P("Separar o teste e guardar na gaveta", "Split off the test set and put it in a drawer"), "fb": P("Antes de olhar qualquer coisa que possa influenciar escolhas.", "Before looking at anything that could influence choices.")},
                  {"texto": P("Medir a baseline no treino", "Measure the baseline on training"), "fb": P("A régua mínima, medida com a mesma métrica.", "The minimum bar, measured with the same metric.")},
                  {"texto": P("Comparar pipelines por validação cruzada no treino", "Compare pipelines by cross-validation on training"), "fb": P("Cada pipeline traz o próprio pré-processamento, reajustado em cada dobra.", "Each pipeline carries its own preprocessing, refitted on every fold.")},
                  {"texto": P("Treinar o escolhido com o treino inteiro", "Train the winner on the whole training set"), "fb": P("A escolha está feita; agora ele aprende com tudo o que pode.", "The choice is made; now it learns from everything it can.")},
                  {"texto": P("Avaliar no teste uma vez e escrever o relatório", "Evaluate on the test once and write the report"), "fb": P("O teste confirma; o relatório conta o resultado e os limites.", "The test confirms; the report gives the result and the limits.")}]},
              [("Qual etapa precisa vir antes de qualquer escolha?", "Which step must come before any choice?"),
               ("Pergunta, gaveta do teste, baseline, comparação no treino, treino final, teste e relatório.", "Question, test in the drawer, baseline, comparison on training, final training, test and report."),
               ("Numa prova: estudar com exercícios (treino), fazer simulados (validação), e a prova de verdade uma vez só (teste).", "For an exam: study with exercises (training), take mock exams (validation), and the real exam only once (test).")],
              ("O teste sai da gaveta uma vez, no fim. Todas as escolhas acontecem antes, só com o treino.", "The test comes out of the drawer once, at the end. Every choice happens before, with training only."),
              previsao=(("Em que momento o conjunto de teste deve ser separado?", "When should the test set be split off?"),
                        [("logo no começo, antes de qualquer escolha", "at the very start, before any choice"), ("depois de escolher o modelo", "after choosing the model"), ("no fim, junto com o relatório", "at the end, with the report")], 0,
                        ("Separado cedo, ele não influencia nenhuma escolha e continua sendo dado novo de verdade.", "Split early, it influences no choice and stays truly new data."))),
        escolha(("Nina padronizou a tabela inteira com `StandardScaler().fit(x)` e só depois rodou a validação cruzada. Qual é o problema?", "Nina standardised the whole table with `StandardScaler().fit(x)` and only then ran cross-validation. What is the problem?"), [
            op("A média e o desvio já incluíam as dobras de validação", "The mean and std already included the validation folds", "Isso. Um pouco da validação entrou no treino. Dentro do Pipeline, a escala se reajusta em cada dobra.", "Yes. A bit of validation got into training. Inside a Pipeline, scaling is refitted on every fold.", True),
            op("Padronizar antes deixa o modelo mais lento, porque os números ficam todos decimais", "Standardising first makes the model slower, because every number becomes a decimal", "Velocidade não é o problema. O problema é o que a escala aprendeu.", "Speed is not the problem. The problem is what the scaler learned."),
            op("O StandardScaler só pode ser usado com regressão, nunca com classificação", "StandardScaler can only be used for regression, never for classification", "Ele serve para os dois. O problema é ajustar com dados que deviam ser novos.", "It works for both. The problem is fitting it on data that should be new."),
            op("Nenhum: padronizar não usa o alvo, então não há como vazar informação", "None: standardising does not use the target, so nothing can leak", "Não usa o alvo, mas usa os X da validação. Isso já é ver um pouco do que devia ser novo.", "It does not use the target, but it uses validation X. That is already seeing some of what should be new.")],
            [("Quais linhas entraram no cálculo da média?", "Which rows went into computing the mean?"),
             ("Toda etapa que aprende com os dados (imputar, escalar, selecionar) precisa aprender só com o treino de cada dobra.", "Every step that learns from data (impute, scale, select) must learn only from each fold's training part."),
             ("Calcular a nota de corte de um vestibular usando também as notas de quem ainda vai fazer a prova.", "Setting an exam's pass mark using the scores of people who have not taken it yet.")],
            ("Pré-processamento que aprende com dados vai dentro do Pipeline: assim ele é reajustado em cada dobra e nunca vê a validação.", "Preprocessing that learns from data goes inside the Pipeline: then it is refitted on every fold and never sees validation.")),
        codigo(("A balança falhou em 20 fichas de conchas. Monte um pipeline que preencha os faltantes com a mediana, padronize e classifique, e valide o pipeline inteiro.", "The scale failed on 20 shell records. Build a pipeline that fills the gaps with the median, standardises and classifies, and validate the whole pipeline."),
               '''import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(18)
n = 200
dados = pd.DataFrame({"largura": rng.normal(42, 4, n).round(1), "peso": rng.normal(9, 1.5, n).round(2), "salinidade": rng.normal(30, 4, n).round(1)})
doente = (((dados["largura"] - 42) / 4 - (dados["peso"] - 9) / 1.5 + rng.normal(0, 0.8, n)) > 0.8).astype(int)
dados.loc[rng.choice(n, 20, replace=False), "peso"] = np.nan  # a balança falhou || the scale failed

pipeline = Pipeline([
    ("imputar", ___),
    ("escala", StandardScaler()),
    ("modelo", LogisticRegression()),
])
notas = cross_val_score(___, dados, doente, cv=5)
print("«faltantes|missing»:", int(dados["peso"].isna().sum()), "| «acurácia por dobra|accuracy per fold»:", notas.round(3), "| «média|mean»:", round(notas.mean(), 3))''',
               '''import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(18)
n = 200
dados = pd.DataFrame({"largura": rng.normal(42, 4, n).round(1), "peso": rng.normal(9, 1.5, n).round(2), "salinidade": rng.normal(30, 4, n).round(1)})
doente = (((dados["largura"] - 42) / 4 - (dados["peso"] - 9) / 1.5 + rng.normal(0, 0.8, n)) > 0.8).astype(int)
dados.loc[rng.choice(n, 20, replace=False), "peso"] = np.nan  # a balança falhou || the scale failed

pipeline = Pipeline([
    ("imputar", SimpleImputer(strategy="median")),
    ("escala", StandardScaler()),
    ("modelo", LogisticRegression()),
])
notas = cross_val_score(pipeline, dados, doente, cv=5)
print("«faltantes|missing»:", int(dados["peso"].isna().sum()), "| «acurácia por dobra|accuracy per fold»:", notas.round(3), "| «média|mean»:", round(notas.mean(), 3))''',
               [('isinstance(pipeline.steps[0][1], SimpleImputer)', "A primeira etapa preenche os faltantes: `SimpleImputer(strategy=\"median\")`.", "The first step fills the gaps: `SimpleImputer(strategy=\"median\")`."),
                ('pipeline.steps[0][1].strategy == "median"', "Use a mediana: `strategy=\"median\"`.", "Use the median: `strategy=\"median\"`."),
                ('_perto(notas.mean(), 0.86, 0.01)', "Valide o pipeline inteiro: `cross_val_score(pipeline, dados, doente, cv=5)`.", "Validate the whole pipeline: `cross_val_score(pipeline, data, sick, cv=5)`.")],
               [("Que etapa vem antes da escala quando há buracos na tabela? E o que vai para o `cross_val_score`?", "Which step comes before scaling when the table has holes? And what goes into `cross_val_score`?"),
                ("`SimpleImputer(strategy=\"median\")` preenche; o `cross_val_score` recebe o `pipeline`, não só o modelo.", "`SimpleImputer(strategy=\"median\")` fills in; `cross_val_score` gets the `pipeline`, not just the model."),
                ("Com a média em vez da mediana seria `SimpleImputer(strategy=\"mean\")`; a mediana aguenta melhor valores extremos.", "With the mean instead of the median it would be `SimpleImputer(strategy=\"mean\")`; the median copes better with extreme values.")],
               ("86% por validação cruzada, contra 75.5% de quem diz sempre “saudável”. A mediana e a escala foram recalculadas em cada dobra, só com o treino dela.", "86% by cross-validation, against 75.5% for always saying “healthy”. The median and the scaling were recomputed on every fold, from its training part only."),
               pacotes=["sklearn"], pecas=['SimpleImputer(strategy="median")', "pipeline", 'SimpleImputer(strategy="most_frequent")', "LogisticRegression()"], semPrancha=True),
    ], ("Um `Pipeline` junta pré-processamento e modelo numa peça só; validado inteiro, ele não vaza. O teste fica na gaveta até o fim.", "A `Pipeline` joins preprocessing and model in one piece; validated as a whole, it does not leak. The test stays in the drawer until the end.")),

    licao(("O relatório de limites", "The limitations report"), 5, [
        ideia(("O cartão do modelo", "The model card"), [
            ("Nenhum modelo sai da estação sem um **cartão**: para que serve, com que dados foi feito (fonte, licença, período), que métrica e que baseline, onde erra mais e para que **não** deve ser usado.",
             "No model leaves the station without a **card**: what it is for, what data built it (source, licence, period), which metric and which baseline, where it fails most and what it must **not** be used for."),
            ("Junto vão a semente e as versões, para quem quiser refazer.", "The seed and the versions go along, for anyone who wants to redo it.")], quem="tavares",
            termo=(("Cartão do modelo (model card)", "Model card"), ("Um documento curto que acompanha o modelo: uso previsto, dados, avaliação, limites e versões.", "A short document that goes with the model: intended use, data, evaluation, limits and versions."))),
        ideia(("Números com contexto", "Numbers with context"), [
            ("Um número sem contexto engana. Com 45 vinhos no teste, cada erro mexe mais de 2 pontos na acurácia. Por isso reporto também a média e o desvio da validação cruzada.",
             "A number without context misleads. With 45 wines in the test, each error moves accuracy by more than 2 points. That is why I also report the cross-validation mean and spread."),
            ("Limite bom é concreto: diz o que ficou de fora dos dados e o que acontece se alguém usar o modelo lá.", "A good limit is concrete: it says what was left out of the data and what happens if someone uses the model there.")]),
    ], [
        banca(("Em que parte do cartão do modelo vai cada frase?", "Which part of the model card does each sentence go in?"),
              {"tipo": "classificar", "categorias": [{"id": "uso", "texto": P("Uso previsto", "Intended use")}, {"id": "dados", "texto": P("Dados", "Data")}, {"id": "aval", "texto": P("Avaliação", "Evaluation")}, {"id": "lim", "texto": P("Limites", "Limits")}], "itens": [
                  {"texto": P("Dizer o cultivar de um vinho da mesma região a partir da análise química", "Tell a wine's cultivar, from the same region, from its chemical analysis"), "certa": "uso", "fb": P("Para que o modelo serve, e em que contexto.", "What the model is for, and in which context.")},
                  {"texto": P("UCI Wine: 178 vinhos, 13 medidas químicas, licença CC BY 4.0", "UCI Wine: 178 wines, 13 chemical measurements, licence CC BY 4.0"), "certa": "dados", "fb": P("Fonte, tamanho e licença dos dados.", "The data's source, size and licence.")},
                  {"texto": P("Acurácia balanceada de 0.98 na validação cruzada, contra 0.33 da baseline", "Balanced accuracy of 0.98 in cross-validation, against 0.33 for the baseline"), "certa": "aval", "fb": P("Métrica, validação e baseline ao lado.", "Metric, validation and the baseline beside it.")},
                  {"texto": P("Um vinho de outro cultivar vai ser forçado a uma das três classes", "A wine from another cultivar will be forced into one of the three classes"), "certa": "lim", "fb": P("O que acontece fora do que os dados cobrem.", "What happens outside what the data covers.")},
                  {"texto": P("Não serve para avaliar qualidade nem preço do vinho", "It is not for judging the wine's quality or price"), "certa": "lim", "fb": P("Um uso que alguém poderia tentar, e que o modelo não sustenta.", "A use someone might try, which the model does not support.")}]},
              [("A frase responde “para quê?”, “com o quê?”, “quão bem?” ou “onde não?”?", "Does the sentence answer “what for?”, “with what?”, “how well?” or “where not?”?"),
               ("Uso: para que serve. Dados: fonte e licença. Avaliação: métrica e baseline. Limites: o que fica fora e o que não fazer.", "Use: what it is for. Data: source and licence. Evaluation: metric and baseline. Limits: what is left out and what not to do."),
               ("Na bula de um remédio: indicação (uso), composição (dados), estudos (avaliação), contraindicações (limites).", "On a medicine leaflet: indication (use), composition (data), trials (evaluation), contraindications (limits).")],
              ("Um cartão do modelo responde: para quê, com que dados, quão bem (com baseline) e onde não usar.", "A model card answers: what for, with what data, how well (with a baseline) and where not to use it.")),
        numero(("O teste tem 45 vinhos. Quantos **pontos percentuais** de acurácia vale um único erro a mais?", "The test has 45 wines. How many **percentage points** of accuracy is one extra error worth?"), 2.22,
               [("Cada vinho é que fração do teste?", "Each wine is what fraction of the test?"),
                ("Um erro muda a acurácia em 1/45; em pontos percentuais, 100/45.", "One error changes accuracy by 1/45; in percentage points, 100/45."),
                ("Com 20 exemplos no teste, cada erro vale 100/20 = 5 pontos.", "With 20 test examples, each error is worth 100/20 = 5 points.")],
               ("100 / 45 ≈ 2.2 pontos. Com um teste pequeno, 98% e 96% podem ser a mesma coisa: por isso o relatório traz a validação cruzada com o desvio.", "100 / 45 ≈ 2.2 points. With a small test, 98% and 96% can be the same thing: that is why the report includes cross-validation with its spread."), tol=0.03, unidade=("pontos", "points"),
               erros=[(0.022, "Isso é a fração. Em pontos percentuais, multiplique por 100.", "That is the fraction. In percentage points, multiply by 100."),
                      (45, "Esse é o tamanho do teste. Quanto vale cada um dos 45?", "That is the test size. How much is each of the 45 worth?")]),
        escolha(("Qual frase de limite é a mais útil no cartão do modelo de vinhos?", "Which limitation sentence is most useful on the wine model's card?"), [
            op("Só viu 3 cultivares de uma região: outro cultivar vira um dos 3, sem aviso", "Saw only 3 cultivars from one region: any other becomes one of the 3, silently", "Isso: concreta, diz o que ficou fora e o que acontece se alguém insistir.", "Yes: concrete, it says what was left out and what happens if someone insists.", True),
            op("Como qualquer modelo de machine learning, este modelo também pode errar às vezes", "Like any machine learning model, this model can also be wrong sometimes", "Verdade, mas vaga: não diz onde, quanto, nem para quem.", "True, but vague: it does not say where, how much, or for whom."),
            op("O modelo acertou 98% e por isso funciona para qualquer vinho do mundo", "The model scored 98% and therefore works for any wine in the world", "Isso é o contrário de um limite: uma promessa que os dados não sustentam.", "That is the opposite of a limit: a promise the data does not support."),
            op("A regressão logística usou o solver lbfgs com no máximo mil iterações", "The logistic regression used the lbfgs solver with at most a thousand iterations", "Detalhe de configuração, útil na seção de versões, mas não diz nada sobre limites de uso.", "A configuration detail, useful in the versions section, but it says nothing about limits of use.")],
            [("Qual frase ajuda alguém a decidir se pode usar o modelo no caso dele?", "Which sentence helps someone decide whether they can use the model in their case?"),
             ("Limite útil: concreto, ligado aos dados, e diz a consequência.", "A useful limit: concrete, tied to the data, and states the consequence."),
             ("“Testado só em adultos; em crianças a dose não foi estudada” ajuda. “Pode ter efeitos colaterais” quase não ajuda.", "“Tested only in adults; the dose has not been studied in children” helps. “May have side effects” barely helps.")],
            ("Um bom limite diz o que os dados não cobrem e o que acontece se o modelo for usado ali.", "A good limit says what the data does not cover and what happens if the model is used there.")),
    ], ("O cartão do modelo diz: para quê, com que dados (fonte e licença), quão bem (com baseline e incerteza), onde não usar, e com que versões e sementes.", "The model card says: what for, with what data (source and licence), how well (with baseline and uncertainty), where not to use it, and with which versions and seeds.")),
]

DESAFIO = licao(("O pipeline da estação", "The station's pipeline"), 15, [
    ideia(("O projeto que vai para as outras estações", "The project that goes to the other stations"), [
        ("Nosso catálogo é inventado, então o exemplo que vamos publicar para outras estações copiarem usa dados públicos: o **UCI Wine**, 178 vinhos de três cultivares de uma mesma região, com 13 medidas químicas. Fonte: Aeberhard e Forina (1991), UCI Machine Learning Repository, licença **CC BY 4.0**. Ele já vem no scikit-learn.",
         "Our catalogue is made up, so the example we will publish for other stations to copy uses public data: **UCI Wine**, 178 wines from three cultivars of the same region, with 13 chemical measurements. Source: Aeberhard and Forina (1991), UCI Machine Learning Repository, licence **CC BY 4.0**. It ships with scikit-learn."),
        ("A pergunta: dá para dizer o cultivar a partir da análise química? Quero baseline, pré-processamento dentro do Pipeline, dois modelos comparados por validação cruzada só no treino, uma métrica justificada, o teste usado uma vez e o relatório de limites.",
         "The question: can we tell the cultivar from the chemical analysis? I want a baseline, preprocessing inside the Pipeline, two models compared by cross-validation on training only, a justified metric, the test used once and the limitations report.")], quem="tavares"),
    ideia(("A métrica", "The metric"), [
        ("As três classes têm tamanhos diferentes (59, 71 e 48 vinhos), e errar qualquer cultivar custa o mesmo. Vou usar a **acurácia balanceada**: a média do recall de cada classe. Assim a classe menor pesa tanto quanto a maior, e a baseline fica em 1/3.",
         "The three classes have different sizes (59, 71 and 48 wines), and getting any cultivar wrong costs the same. I will use **balanced accuracy**: the mean recall over classes. That way the smallest class weighs as much as the largest, and the baseline sits at 1/3.")]),
], [
    codigo(("Formulação: veja o tamanho e as classes, separe o teste **estratificado** e meça a baseline por validação cruzada **só no treino**.", "Framing: check the size and the classes, split off a **stratified** test set and measure the baseline by cross-validation **on training only**."),
           VINHO + '''
from sklearn.dummy import DummyClassifier

print("«linhas e colunas|rows and columns»:", x.shape)
print("«vinhos por classe|wines per class»:", y.value_counts().sort_index().to_dict())

x_treino, x_teste, y_treino, y_teste = train_test_split(x, y, test_size=0.25, stratify=___, random_state=1)
base = DummyClassifier(strategy="most_frequent")
base_cv = cross_val_score(base, ___, ___, cv=5, scoring="balanced_accuracy").mean()
print("«treino|train»:", len(x_treino), "| «teste (na gaveta)|test (in the drawer)»:", len(x_teste))
print("«baseline, acurácia balanceada|baseline, balanced accuracy»:", round(base_cv, 3))''',
           VINHO + '''
from sklearn.dummy import DummyClassifier

print("«linhas e colunas|rows and columns»:", x.shape)
print("«vinhos por classe|wines per class»:", y.value_counts().sort_index().to_dict())

x_treino, x_teste, y_treino, y_teste = train_test_split(x, y, test_size=0.25, stratify=y, random_state=1)
base = DummyClassifier(strategy="most_frequent")
base_cv = cross_val_score(base, x_treino, y_treino, cv=5, scoring="balanced_accuracy").mean()
print("«treino|train»:", len(x_treino), "| «teste (na gaveta)|test (in the drawer)»:", len(x_teste))
print("«baseline, acurácia balanceada|baseline, balanced accuracy»:", round(base_cv, 3))''',
           [('y_teste.value_counts().sort_index().tolist() == [15, 18, 12]', "Estratifique pela classe: `stratify=y`, para o teste ter a mesma proporção de cultivares.", "Stratify by class: `stratify=y`, so the test has the same cultivar proportions."),
            ('re.search(r"cross_val_score\\(base, *x_treino, *y_treino", _codigo)', "A baseline também se mede só no treino: `cross_val_score(base, x_treino, y_treino, ...)`. O teste fica na gaveta.", "The baseline is also measured on training only: `cross_val_score(baseline, X_train, y_train, ...)`. The test stays in the drawer."),
            ('_perto(base_cv, 1 / 3, 0.01)', "A baseline da acurácia balanceada deveria dar 0.333.", "The balanced-accuracy baseline should come out at 0.333.")],
           [("Qual coluna o teste precisa imitar na proporção? E quais dados podem entrar na validação cruzada?", "Which column should the test mimic in proportion? And which data may go into cross-validation?"),
            ("`stratify=y` mantém as proporções. A validação cruzada só recebe `x_treino, y_treino`.", "`stratify=y` keeps the proportions. Cross-validation only gets `X_train, y_train`.")
            , ("Num projeto de regressão, a baseline seria `DummyRegressor()` com `cross_val_score(base, x_treino, y_treino, ...)`.", "In a regression project, the baseline would be `DummyRegressor()` with `cross_val_score(baseline, X_train, y_train, ...)`.")],
           ("178 vinhos, 13 medidas, 3 classes. O teste (45 vinhos) foi para a gaveta com as mesmas proporções, e a régua é 0.333: quem chuta a classe mais comum acerta uma classe em três.", "178 wines, 13 measurements, 3 classes. The test (45 wines) went into the drawer with the same proportions, and the bar is 0.333: guessing the most common class gets one class in three."),
           pacotes=["sklearn"], pecas=["y", "x_treino, y_treino", "x, y", "x_teste, y_teste"], semPrancha=True, criterio="formulacao"),
    codigo(("Pipeline: monte os dois candidatos com a padronização **dentro** do Pipeline e veja, na validação cruzada do treino, o que acontece com o kNN sem ela.", "Pipeline: build both candidates with standardisation **inside** the Pipeline and see, in cross-validation on training, what happens to kNN without it."),
           VINHO + '''
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

''' + SEPARA + '''
candidatos = {
    "logistica": Pipeline([("escala", StandardScaler()), ("modelo", ___)]),
    "knn": Pipeline([("escala", ___), ("modelo", KNeighborsClassifier(n_neighbors=5))]),
}
sem_escala = KNeighborsClassifier(n_neighbors=5)
nota_sem = cross_val_score(sem_escala, x_treino, y_treino, cv=5, scoring="balanced_accuracy").mean()
nota_com = cross_val_score(candidatos["knn"], x_treino, y_treino, cv=5, scoring="balanced_accuracy").mean()
print("«kNN sem escala|kNN unscaled»:", round(nota_sem, 3), "| «kNN no Pipeline|kNN in the Pipeline»:", round(nota_com, 3))
plotar(["«sem escala|unscaled»", "Pipeline"], [nota_sem, nota_com], tipo="barras", nome="kNN")''',
           VINHO + '''
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

''' + SEPARA + '''
candidatos = {
    "logistica": Pipeline([("escala", StandardScaler()), ("modelo", LogisticRegression(max_iter=1000))]),
    "knn": Pipeline([("escala", StandardScaler()), ("modelo", KNeighborsClassifier(n_neighbors=5))]),
}
sem_escala = KNeighborsClassifier(n_neighbors=5)
nota_sem = cross_val_score(sem_escala, x_treino, y_treino, cv=5, scoring="balanced_accuracy").mean()
nota_com = cross_val_score(candidatos["knn"], x_treino, y_treino, cv=5, scoring="balanced_accuracy").mean()
print("«kNN sem escala|kNN unscaled»:", round(nota_sem, 3), "| «kNN no Pipeline|kNN in the Pipeline»:", round(nota_com, 3))
plotar(["«sem escala|unscaled»", "Pipeline"], [nota_sem, nota_com], tipo="barras", nome="kNN")''',
           [('all(isinstance(m.steps[0][1], StandardScaler) for m in candidatos.values())', "Os dois pipelines começam pela padronização: `(\"escala\", StandardScaler())`.", "Both pipelines start with standardisation: `(\"scaler\", StandardScaler())`."),
            ('isinstance(candidatos["logistica"].steps[-1][1], LogisticRegression)', "O modelo do primeiro candidato é a regressão logística: `LogisticRegression(max_iter=1000)`.", "The first candidate's model is logistic regression: `LogisticRegression(max_iter=1000)`."),
            ('_perto(nota_sem, 0.671, 0.02) and _perto(nota_com, 0.947, 0.02)', "O kNN sem escala deveria dar cerca de 0.67 e o do Pipeline, 0.95. Não mude o resto.", "Unscaled kNN should give about 0.67 and the Pipeline one 0.95. Do not change the rest."),
            ('len(_camadas) == 1', "Deixe as barras na prancha.", "Keep the bars on the board.")],
           [("Que etapa vem antes do modelo nos dois pipelines? E qual é o modelo do candidato \"logistica\"?", "Which step comes before the model in both pipelines? And what is the \"logistic\" candidate's model?"),
            ("A etapa é `StandardScaler()`; o modelo é `LogisticRegression(max_iter=1000)`.", "The step is `StandardScaler()`; the model is `LogisticRegression(max_iter=1000)`."),
            ("Um terceiro candidato seria `Pipeline([(\"escala\", StandardScaler()), (\"modelo\", SVC())])`.", "A third candidate would be `Pipeline([(\"scaler\", StandardScaler()), (\"model\", SVC())])`.")],
           ("Sem escala, o kNN mede distância quase só pela prolina, que vai até 1680, e cai para 0.67. No Pipeline, a escala é reajustada em cada dobra, só com o treino dela, e ele sobe para 0.95.", "Unscaled, kNN measures distance almost only by proline, which goes up to 1680, and drops to 0.67. In the Pipeline, scaling is refitted on every fold, from its training part only, and it rises to 0.95."),
           pacotes=["sklearn"], pecas=["StandardScaler()", "LogisticRegression(max_iter=1000)", "StandardScaler().fit(x)", "KNeighborsClassifier()"],
           painel={"eixos": {"x": P("kNN", "kNN"), "y": P("acurácia balanceada", "balanced accuracy")}}, criterio="pipeline"),
    codigo(("Avaliação: compare os candidatos por validação cruzada no treino, escolha o melhor, treine com o treino inteiro e use o teste **uma vez**.", "Evaluation: compare the candidates by cross-validation on training, pick the best, train it on the whole training set and use the test **once**."),
           VINHO + '''
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

''' + SEPARA + '''
candidatos = {
    "logistica": Pipeline([("escala", StandardScaler()), ("modelo", LogisticRegression(max_iter=1000))]),
    "knn": Pipeline([("escala", StandardScaler()), ("modelo", KNeighborsClassifier(n_neighbors=5))]),
}
notas = {}
for nome, m in candidatos.items():
    notas[nome] = cross_val_score(m, x_treino, y_treino, cv=5, scoring="___").mean()
escolhido = max(notas, key=notas.get)

final = candidatos[escolhido].fit(x_treino, y_treino)
nota_teste = balanced_accuracy_score(y_teste, final.predict(___))  # «a única vez|the only time»
print("«validação cruzada no treino|cross-validation on training»:", {k: round(float(v), 3) for k, v in notas.items()})
print("«escolhido|chosen»:", escolhido, "| «teste, uma vez|test, once»:", round(nota_teste, 3))
plotar(list(notas), list(notas.values()), tipo="barras", nome="«validação cruzada|cross-validation»")''',
           VINHO + '''
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

''' + SEPARA + '''
candidatos = {
    "logistica": Pipeline([("escala", StandardScaler()), ("modelo", LogisticRegression(max_iter=1000))]),
    "knn": Pipeline([("escala", StandardScaler()), ("modelo", KNeighborsClassifier(n_neighbors=5))]),
}
notas = {}
for nome, m in candidatos.items():
    notas[nome] = cross_val_score(m, x_treino, y_treino, cv=5, scoring="balanced_accuracy").mean()
escolhido = max(notas, key=notas.get)

final = candidatos[escolhido].fit(x_treino, y_treino)
nota_teste = balanced_accuracy_score(y_teste, final.predict(x_teste))  # «a única vez|the only time»
print("«validação cruzada no treino|cross-validation on training»:", {k: round(float(v), 3) for k, v in notas.items()})
print("«escolhido|chosen»:", escolhido, "| «teste, uma vez|test, once»:", round(nota_teste, 3))
plotar(list(notas), list(notas.values()), tipo="barras", nome="«validação cruzada|cross-validation»")''',
           [('_usa(_codigo, "balanced_accuracy")', "Use a métrica justificada no cartão: `scoring=\"balanced_accuracy\"`.", "Use the metric justified on the card: `scoring=\"balanced_accuracy\"`."),
            ('_perto(notas["logistica"], 0.978, 0.01) and _perto(notas["knn"], 0.947, 0.01)', "As notas de validação cruzada deveriam ser 0.978 e 0.947.", "The cross-validation scores should be 0.978 and 0.947."),
            ('escolhido == "logistica"', "Não mude a escolha: o melhor na validação cruzada é o escolhido.", "Do not change the choice: the best in cross-validation is the chosen one."),
            ('_perto(nota_teste, 0.981, 0.01)', "O teste entra só no fim: `final.predict(x_teste)`.", "The test only comes in at the end: `final.predict(X_test)`."),
            ('len(_camadas) == 1', "Deixe as barras na prancha.", "Keep the bars on the board.")],
           [("Qual métrica o cartão justificou? E quais dados ainda não foram usados?", "Which metric did the card justify? And which data has not been used yet?"),
            ("`scoring=\"balanced_accuracy\"` na validação cruzada; no fim, `final.predict(x_teste)`.", "`scoring=\"balanced_accuracy\"` in cross-validation; at the end, `final.predict(X_test)`."),
            ("Numa regressão seria `scoring=\"neg_mean_absolute_error\"` e, no fim, `mean_absolute_error(y_teste, final.predict(x_teste))`.", "In a regression it would be `scoring=\"neg_mean_absolute_error\"` and, at the end, `mean_absolute_error(y_test, final.predict(X_test))`.")],
           ("Logística 0.978 contra kNN 0.947 na validação cruzada; a logística foi escolhida sem o teste. No teste, usado uma vez, 0.981: confirma o que a validação dizia.", "Logistic 0.978 against kNN 0.947 in cross-validation; logistic was chosen without the test. On the test, used once, 0.981: it confirms what validation said."),
           pacotes=["sklearn"], pecas=['"balanced_accuracy"', '"accuracy"', "x_teste", "x_treino"],
           painel={"eixos": {"x": P("candidato", "candidate"), "y": P("acurácia balanceada", "balanced accuracy")}}, criterio="avaliacao"),
    codigo(("Relatório: rode o projeto de ponta a ponta e imprima o relatório final. Complete a previsão do teste e escreva o **terceiro limite**.", "Report: run the project end to end and print the final report. Complete the test prediction and write the **third limitation**."),
           VINHO + '''
import sklearn
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

''' + SEPARA + '''
metrica = "balanced_accuracy"
base_cv = cross_val_score(DummyClassifier(strategy="most_frequent"), x_treino, y_treino, cv=5, scoring=metrica).mean()
candidatos = {
    "logistica": Pipeline([("escala", StandardScaler()), ("modelo", LogisticRegression(max_iter=1000))]),
    "knn": Pipeline([("escala", StandardScaler()), ("modelo", KNeighborsClassifier(n_neighbors=5))]),
}
notas = {nome: cross_val_score(m, x_treino, y_treino, cv=5, scoring=metrica) for nome, m in candidatos.items()}
escolhido = max(notas, key=lambda k: notas[k].mean())
final = candidatos[escolhido].fit(x_treino, y_treino)
nota_teste = balanced_accuracy_score(y_teste, final.___(x_teste))

limites = [
    "«Só 178 vinhos de 3 cultivares de uma região; um cultivar novo será forçado a uma das 3 classes.|Only 178 wines from 3 cultivars of one region; a new cultivar will be forced into one of the 3 classes.»",
    "«O teste tem 45 vinhos: cada erro vale 2.2 pontos, então 0.98 e 0.96 são quase o mesmo resultado.|The test has 45 wines: each error is worth 2.2 points, so 0.98 and 0.96 are almost the same result.»",
    ___,
]
print("«RELATÓRIO: cultivar do vinho pela análise química|REPORT: wine cultivar from chemical analysis»")
print("«Dados: UCI Wine (Aeberhard e Forina, 1991), licença CC BY 4.0|Data: UCI Wine (Aeberhard and Forina, 1991), licence CC BY 4.0»;", len(x), "«vinhos|wines»,", x.shape[1], "«medidas|measurements»")
print("«Métrica: acurácia balanceada (3 classes de tamanhos diferentes, erros com o mesmo custo)|Metric: balanced accuracy (3 classes of different sizes, errors with equal cost)»")
print("«Baseline (classe mais comum)|Baseline (most common class)»:", round(base_cv, 3))
for nome, n in notas.items():
    print(f"«Validação cruzada no treino|Cross-validation on training», {nome}: {n.mean():.3f} ± {n.std():.3f}")
print("«Escolhido|Chosen»:", escolhido, "| «teste, usado uma vez|test, used once»:", round(nota_teste, 3))
print("«Limites|Limitations»:")
for item in limites:
    print("-", item)
print("«Reprodução|Reproduction»: random_state=1, scikit-learn", sklearn.__version__)''',
           VINHO + '''
import sklearn
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

''' + SEPARA + '''
metrica = "balanced_accuracy"
base_cv = cross_val_score(DummyClassifier(strategy="most_frequent"), x_treino, y_treino, cv=5, scoring=metrica).mean()
candidatos = {
    "logistica": Pipeline([("escala", StandardScaler()), ("modelo", LogisticRegression(max_iter=1000))]),
    "knn": Pipeline([("escala", StandardScaler()), ("modelo", KNeighborsClassifier(n_neighbors=5))]),
}
notas = {nome: cross_val_score(m, x_treino, y_treino, cv=5, scoring=metrica) for nome, m in candidatos.items()}
escolhido = max(notas, key=lambda k: notas[k].mean())
final = candidatos[escolhido].fit(x_treino, y_treino)
nota_teste = balanced_accuracy_score(y_teste, final.predict(x_teste))

limites = [
    "«Só 178 vinhos de 3 cultivares de uma região; um cultivar novo será forçado a uma das 3 classes.|Only 178 wines from 3 cultivars of one region; a new cultivar will be forced into one of the 3 classes.»",
    "«O teste tem 45 vinhos: cada erro vale 2.2 pontos, então 0.98 e 0.96 são quase o mesmo resultado.|The test has 45 wines: each error is worth 2.2 points, so 0.98 and 0.96 are almost the same result.»",
    "«O modelo mostra associação entre química e cultivar; não serve para julgar qualidade nem preço.|The model shows an association between chemistry and cultivar; it is not for judging quality or price.»",
]
print("«RELATÓRIO: cultivar do vinho pela análise química|REPORT: wine cultivar from chemical analysis»")
print("«Dados: UCI Wine (Aeberhard e Forina, 1991), licença CC BY 4.0|Data: UCI Wine (Aeberhard and Forina, 1991), licence CC BY 4.0»;", len(x), "«vinhos|wines»,", x.shape[1], "«medidas|measurements»")
print("«Métrica: acurácia balanceada (3 classes de tamanhos diferentes, erros com o mesmo custo)|Metric: balanced accuracy (3 classes of different sizes, errors with equal cost)»")
print("«Baseline (classe mais comum)|Baseline (most common class)»:", round(base_cv, 3))
for nome, n in notas.items():
    print(f"«Validação cruzada no treino|Cross-validation on training», {nome}: {n.mean():.3f} ± {n.std():.3f}")
print("«Escolhido|Chosen»:", escolhido, "| «teste, usado uma vez|test, used once»:", round(nota_teste, 3))
print("«Limites|Limitations»:")
for item in limites:
    print("-", item)
print("«Reprodução|Reproduction»: random_state=1, scikit-learn", sklearn.__version__)''',
           [('_perto(nota_teste, 0.981, 0.01)', "Complete a previsão do teste: `final.predict(x_teste)`.", "Complete the test prediction: `final.predict(X_test)`."),
            ('len(limites) == 3 and all(isinstance(t, str) and len(t) >= 20 for t in limites)', "O terceiro limite precisa ser uma frase (entre aspas) que diga algo concreto que o modelo não sabe ou não deve fazer.", "The third limitation must be a sentence (in quotes) saying something concrete the model does not know or must not do."),
            ('"CC BY 4.0" in _saida and "0.333" in _saida', "Mantenha no relatório a fonte com a licença e a baseline.", "Keep the source with its licence and the baseline in the report.")],
           [("Que método do modelo final dá as previsões? E que limite um usuário do modelo precisaria saber?", "Which method of the final model gives the predictions? And which limitation would a user of the model need to know?"),
            ("`final.predict(x_teste)`. O limite é uma string: algo concreto sobre os dados, o uso ou a interpretação.", "`final.predict(X_test)`. The limitation is a string: something concrete about the data, the use or the interpretation."),
            ("Exemplo de outro projeto: `\"Medido só no verão; no inverno o erro não foi avaliado.\"`", "An example from another project: `\"Measured only in summer; the error in winter was not evaluated.\"`")],
           ("O relatório está pronto: pergunta, dados com fonte e licença, métrica justificada, baseline, validação cruzada com desvio, teste usado uma vez, limites e versões. Qualquer estação pode refazer e chegar aos mesmos números.",
            "The report is ready: question, data with source and licence, justified metric, baseline, cross-validation with spread, test used once, limitations and versions. Any station can redo it and get the same numbers."),
           pacotes=["sklearn"], pecas=["predict", "score", '"«Não serve para vinhos de outras regiões.|Not for wines from other regions.»"'], semPrancha=True,
           criterio="relatorio", exporta=True, fonte=FONTE),
    escolha(("Para fechar a estação: qual explicação resume melhor o **raciocínio** do projeto?", "To close the station: which explanation best sums up the project's **reasoning**?"), [
        op("O teste ficou guardado; escolhas por validação no treino, com o pré-processamento no Pipeline e a baseline como régua",
           "The test stayed put; choices by validation on training, preprocessing in the Pipeline and the baseline as the bar",
           "Isso: cada número foi medido em dado que não influenciou a escolha, e a baseline dá a régua.", "Yes: every number was measured on data that did not influence the choice, and the baseline gives the bar.", True),
        op("Testamos os dois modelos no teste e ficamos com o melhor, porque o teste é o dado mais honesto que existe",
           "We tried both models on the test and kept the best, because the test is the most honest data there is",
           "Escolher pelo teste o transforma em validação: o número final fica otimista.", "Choosing by the test turns it into validation: the final number becomes optimistic."),
        op("Padronizamos a tabela inteira antes de separar, para que treino e teste ficassem na mesma escala",
           "We standardised the whole table before splitting, so that train and test were on the same scale",
           "Assim a escala aprende com o teste. No Pipeline, ela aprende só com o treino e aplica ao resto.", "That way the scaler learns from the test. In the Pipeline, it learns from training only and applies to the rest."),
        op("Usamos a acurácia comum porque o 0.98 dela dispensa baseline e deixa claro que o modelo é ótimo",
           "We used plain accuracy because its 0.98 needs no baseline and makes it clear the model is great",
           "Nenhum número dispensa a baseline, e com classes desiguais a acurácia balanceada é a escolha justificada.", "No number skips the baseline, and with uneven classes balanced accuracy is the justified choice.")],
        [("Em que momento cada conjunto de dados foi usado, e para quê?", "When was each set of data used, and for what?"),
         ("Bom raciocínio: teste guardado, escolhas na validação do treino, pré-processamento no Pipeline, métrica justificada e baseline ao lado.", "Good reasoning: test kept aside, choices on training validation, preprocessing in the Pipeline, a justified metric and the baseline beside it."),
         ("Um juiz que vê as provas antes do julgamento não julga melhor; julga com vantagem que ninguém mais tem.", "A judge who sees the evidence before the trial does not judge better; they judge with an advantage nobody else has.")],
        ("Um pipeline que não se engana: pergunta e métrica claras, baseline, pré-processamento no Pipeline, escolhas na validação do treino, teste uma vez e limites escritos.", "A pipeline that does not fool itself: clear question and metric, baseline, preprocessing in the Pipeline, choices on training validation, the test once and written limitations."),
        criterio="avaliacao"),
], ("Projeto reproduzível: pergunta e métrica, teste na gaveta, baseline, Pipeline sem vazamento, comparação por validação cruzada no treino, teste uma vez e relatório de limites com fonte, licença e versões.",
    "A reproducible project: question and metric, test in the drawer, baseline, leak-free Pipeline, comparison by cross-validation on training, the test once and a limitations report with source, licence and versions."))
DESAFIO["projeto"] = True
DESAFIO["entrega"] = P("O pipeline da estação está publicado: do dado cru ao relatório, com fonte, licença, sementes e limites. Outras estações já estão refazendo e chegando aos mesmos números. A Mosaic agora entrega modelos que não se enganam.",
                       "The station's pipeline is published: from raw data to report, with source, licence, seeds and limitations. Other stations are already redoing it and getting the same numbers. Mosaic now delivers models that do not fool themselves.")
