# Como escrever um mundo do Raccoon.ml

Cada mundo é um arquivo `ferramentas/mundos/mNN.py`. O modelo é `m01.py`: leia-o inteiro antes de começar.
`python3 ferramentas/gerar_conteudo.py --so NN` gera só o seu mundo e mostra o relatório de respostas;
`/home/user/pyml/bin/python testes/solucoes.py NN` roda as soluções das missões de código com as mesmas
versões do navegador (Pyodide 0.27.2: numpy 2.0.2, pandas 2.2.3, scikit-learn 1.6.1).

## A história

- **Estação Mosaic**: estação de pesquisa num manguezal do litoral brasileiro. Cataloga o que a maré traz
  (folhas, conchas, caranguejos, algas), mede a água, a maré, o clima e a energia da própria estação.
  Os dados são inventados, mas plausíveis; diga isso quando parecer real demais.
- **Raccoon** (`quem="raccoon"`, padrão): mão-pelada (*Procyon cancrivorus*), o guia. Curioso, prático, pergunta
  “e quanto acerta quem só chuta?”. Fala em primeira pessoa.
- **Nina** (`quem="nina"`): gambá-de-orelha-branca, analista nova. Animada, comete os erros clássicos
  (comemora 99% de acurácia, olha o teste cedo demais, vaza informação) e aprende com eles.
- **Dr. Tavares** (`quem="tavares"`): morcego-fruteiro, chefe da estação. Faz os pedidos das missões,
  exige baseline, teste usado uma vez só e relatório honesto.

## Fronteira com o Axolotl.dl

Raccoon é ML clássico: regressão, árvores e florestas, SVM, Bayes, kNN, clustering, PCA, métricas, validação,
pré-processamento, pipelines. **Não** ensine redes neurais, backprop, embeddings, transformers: isso é o Axolotl.dl.
Pode citar de passagem (“redes neurais ficam para outro jogo da Code Fauna”).

## Pedagogia (vale para todo mundo)

- Ciclo do GDD: **observar → prever → experimentar → interpretar → transferir**. Use `previsao=` nas bancadas
  para a pessoa prever antes de mexer.
- Baseline sempre ao lado de qualquer resultado; o **teste é usado uma vez**, no fim; vazamento (leakage)
  aparece e é pego nas missões; nem todo problema é overfitting (há casos de underfitting, de dado ruim, de
  métrica errada). Referências: Lones, “How to avoid machine learning pitfalls” (arXiv 2108.02497);
  “Machine Learning Students Overfit to Overfitting” (arXiv 2209.03032).
- Português do Brasil claro, frases curtas, “você”. Termo técnico em inglês aparece com a tradução
  (`termo=` no cartão). Sem travessão (—) no meio de frase; use vírgula, dois-pontos ou ponto.
- Tudo bilíngue: `(pt, en)` em todo texto. O inglês é natural, não tradução palavra por palavra.

## Estrutura de um mundo

```python
MUNDO = {"numero": "NN", "nome": "Data", "lugar": "mNN", "ato": 1,
         "titulo": P(...), "abertura": P(...), "competencia": P(...)}
LICOES = [licao(...), licao(...), licao(...)]   # 3 lições
DESAFIO = licao(...)                             # a missão do mundo
DESAFIO["entrega"] = P(...)                      # o que a missão deixou pronto na estação
```

- `licao(titulo, minutos, cartoes, exercicios, diario, quem="raccoon")`. Cada lição: **2 cartões** `ideia(...)`
  e **3 exercícios**. A missão: 1 ou 2 cartões e 2 ou 3 exercícios, com **pelo menos um de código**.
- A 3ª lição de cada mundo costuma ser a de Python. Cada mundo tem **pelo menos 2 exercícios de código**
  (3ª lição + missão) e **pelo menos 1 bancada**.
- A missão do mundo é a que está na ementa (`ementa/fonte/site.json`, campo `missao`). Os mundos 05, 10, 14 e 18
  fecham um ato: a missão termina com uma pergunta em que a pessoa escolhe a melhor **explicação do raciocínio**.
- `diario`: uma ou duas frases com a regra da lição; vai para o caderno de conceitos.
- `ideia(titulo, [textos], quem=, termo=((termo), (definição)), tabela={...}, trecho=P(código pt, código en))`.

## Exercícios

Toda pergunta tem **3 pistas** em degraus: (1) uma pergunta que faz pensar, (2) a regra, (3) um exemplo resolvido
*parecido, mas não igual*. E uma explicação curta depois da resposta.

### escolha
Sempre **4 opções** (`op(pt, en, fb_pt, fb_en, ok=True)` na certa; cada errada tem retorno que explica o erro).
Escreva a certa primeiro; o gerador sorteia o lugar. **Respostas sem padrão**: os distratores são tão específicos,
plausíveis e longos quanto a certa; a certa NÃO pode ser a mais longa em mais de 1 de cada 3 perguntas do mundo
(o `--so` mostra). Nada de “todas as anteriores”. Erros clássicos de verdade como distratores.

### numero
`numero(pergunta, valor, pistas, explica, tol=, unidade=, erros=[(valor, fb_pt, fb_en)])`: `erros` dá retorno
específico para os enganos previsíveis (trocar precisão por recall, esquecer de dividir…).

### bancada (sem código)
`banca(pergunta, {def}, pistas, explica, previsao=(pergunta, [opções (pt,en)], índice_certa, explica))`.
Tipos de bancada disponíveis (só estes):

- `classificar`: `{"tipo": "classificar", "categorias": [{"id", "texto": P}], "itens": [{"texto": P, "certa": id, "fb": P}]}`
  (3 a 6 itens; serve também para treino/validação/teste, vazou/não vazou etc.).
- `ordenar`: `{"tipo": "ordenar", "cartoes": [{"texto": P, "fb": P}]}` na ordem CERTA (o jogo embaralha).
- `tabela`: `{"tipo": "tabela", "colunas": [P|str], "linhas": [[...]], "legenda": P}` (só mostra; use antes de uma pergunta).
- `limiar`: escolher o limiar de decisão de um classificador.
  `{"tipo": "limiar", "itens": [[probabilidade, 0|1], ...] (12 a 40), "inicial": 0.5, "passo": 0.05,
    "rotulos": {"pos": P, "neg": P}, "meta": {"recall_min": 0.8} | {"precisao_min": 0.9} | {"custo": {"fn": 10, "fp": 1}, "custo_max": 25}}`
  Mostra matriz de confusão, precisão, recall (e custo). Confira que a meta é alcançável com algum limiar múltiplo do passo.
- `reta`: ajustar inclinação e intercepto à mão.
  `{"tipo": "reta", "pontos": [[x, y], ...], "eixos": {"x": P, "y": P}, "a": {"min", "max", "passo", "inicial"},
    "b": {"min", "max", "passo", "inicial"}, "meta": {"mae_max": v}}` (y = a·x + b; mostra o MAE).
- `vizinhos`: escolher o k do kNN olhando treino e validação.
  `{"tipo": "vizinhos", "treino": [[x, y, "a"|"b"], ...], "val": [[x, y, "a"|"b"], ...], "classes": {"a": P, "b": P},
    "eixos": {...}, "ks": [1, 3, 5, 7, 9, 15], "aceita": [k, ...]}` (mostra acurácia de treino e de validação
  para o k escolhido, calculadas no navegador com distância euclidiana e voto da maioria; empate: o vizinho mais perto).
  Calcule `aceita` (os k de melhor validação) com o mesmo critério.
- `corte`: o primeiro corte de uma árvore de decisão num atributo.
  `{"tipo": "corte", "pontos": [[x, "a"|"b"], ...], "classes": {...}, "eixo": P, "passo": 1, "inicial": v,
    "meta": {"erros_max": n}}` (à esquerda do corte vale a classe da maioria de lá, idem à direita; mostra erros e Gini).
- `centros`: rodar o k-means à mão.
  `{"tipo": "centros", "pontos": [[x, y], ...], "centros": [[x, y], ...], "eixos": {...}}` (botões “atribuir” e
  “mover os centros”; termina quando nada muda).

### codigo (Python no navegador)
`codigo(pergunta, base, solucao, verifica, pistas, certo, pacotes=["sklearn"], pecas=[...], arquivos=arq(...), painel={"eixos": {...}})`

- Código escrito **uma vez, em português**; vira inglês pelo glossário (nomes de variável, coluna, arquivo e até
  palavras dentro de strings). Palavras novas: `glossario({"pt": "en", ...})` no topo do seu arquivo. Não redefina
  uma palavra que já existe em `base.py` com outra tradução. Para um trecho que não deve passar pelo glossário:
  `«português|english»`. Comentários: `# português || english` (sem `||` o comentário fica igual nas duas línguas,
  então use sempre). Não use `classe` como nome de variável (vira `class`, palavra reservada); use em strings/colunas.
- `base`: o código com lacunas `___` (1 a 3 lacunas, no que a lição ensinou). `solucao`: completo.
- `verifica`: lista de `(expressão Python, retorno pt, retorno en)`, do erro mais comum ao mais fino; a primeira que
  der falso aparece para a pessoa. Podem usar as variáveis do código e: `_saida` (o que foi impresso), `_camadas`
  (o que foi para a prancha), `_codigo` (o texto), `_perto(a, b, tol=.01)` (tolerância relativa) e
  `_usa(_codigo, "nome", ...)` (o código usa esse nome). O código inicial **não pode passar**.
- `pacotes`: `["sklearn"]` (traz numpy e pandas), `["pandas"]` ou `[]`. Dados pequenos (até ~300 linhas), modelos
  leves (florestas com até 50 árvores, grades com até ~12 combinações): o Python do navegador é lento.
  Fixe `random_state` em tudo que sorteia.
- Dados: em listas no próprio código, gerados no código com `numpy.random.default_rng(semente)`, ou arquivos com
  `arquivos=arq(nome=csv(colunas, linhas))` (gere as linhas no seu módulo com `random.Random(semente)`; nomes de
  colunas passam pelo glossário). Conjuntos que já vêm no scikit-learn e funcionam sem internet:
  `load_iris`, `load_wine`, `load_breast_cancer`, `load_diabetes`, `load_digits`.
- Prancha (gráfico ao lado do código): `plotar(x, y, classes=None, tipo="pontos"|"linha"|"barras", tinta=, nome=)`
  e `fronteira(modelo, X)` (pinta a região de cada classe para X com duas colunas). Tintas: `"indigo"`, `"ambar"`,
  `"kraft"`, `"tinta"`, `"cinza"`, `"vermelho"`. Sem gráfico: `semPrancha=True`. `painel={"eixos": {"x": P, "y": P}}`
  dá nome aos eixos.
- `pecas`: 3 a 5 trechos que a pessoa pode tocar para inserir (inclua distratores plausíveis).
- Rode `testes/solucoes.py NN` até passar nas duas línguas.

## Conferência antes de entregar

1. `python3 ferramentas/gerar_conteudo.py --so NN` sem erro; certa mais longa em no máximo 1/3 das perguntas.
2. `/home/user/pyml/bin/python testes/solucoes.py NN` sem erro (soluções passam, código inicial não passa).
3. Leia o inglês gerado (`conteudo/jogo/mundo-NN.json`) procurando palavra em português que escapou do glossário.
