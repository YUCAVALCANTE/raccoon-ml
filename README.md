# Raccoon.ml

**Learn patterns. Test predictions.**

Curso de machine learning clássico com Python, grátis e jogável no navegador. Na estação Mosaic, um laboratório no manguezal, o mão-pelada Raccoon, a aprendiz Nina e o Dr. Tavares mostram quais padrões ajudam a prever e quais apareceram só por acaso, sem nunca espiar a prova antes da hora.

Jogar: https://yucavalcante.com/raccoon-ml/ · Ementa: https://yucavalcante.com/raccoon-ml/ementa/ · Aulas abertas: https://yucavalcante.com/raccoon-ml/aulas/

Faz parte da [Code Fauna](https://yucavalcante.com/code-fauna/). O currículo segue o [GDD do Raccoon.ml](https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/raccoon-ml.md) no hub.

## O que tem

- **18 mundos em 4 alas**: a pergunta e a baseline, dados e divisão sem vazamento, pré-processamento, regressão, classificação, árvores, SVM, Naive Bayes, k-means, PCA, métricas, validação cruzada, hiperparâmetros com pipeline, classes raras, explicação e equidade, séries temporais, mudança de distribuição e o projeto final.
- **72 lições e missões, 210 exercícios**: cartões curtos, perguntas, bancadas interativas (limiar de decisão, reta à mão, k do kNN, corte de árvore, k-means passo a passo, ordenar, classificar) e missões com Python de verdade (Pyodide com numpy, pandas e scikit-learn, rodando num worker).
- **Projeto final** com rubrica (formulação, pipeline, avaliação, relatório; nota mínima 75) e download do `pipeline.py` e do `README.md`.
- XP, níveis, sequência de dias, revisão espaçada, caderno de conceitos, carimbos, diagnóstico "Já sei um pouco", sons e certificado com código de validação (conta Code Fauna).
- Português e inglês em tudo; acessibilidade WCAG 2.2 AA testada no CI (ver `ACESSIBILIDADE.md`).


## A Passarela do Mangue: nível avançado

Depois do laboratório, a passarela entra no mangue à noite. Em `#/passarela` há 13 etiquetas de espécime penduradas no corrimão, cada uma com um caso inteiro (62 exercícios): a pessoa escreve funções de verdade, e o jogo as testa com dados que ela não viu. É opcional.

| Missão | Abre com | O que se pratica |
| --- | --- | --- |
| Boosting do zero e HistGradientBoosting | Mundo 06 | gradient boosting escrito à mão, curva por rodada, HistGradientBoosting com NaN |
| XGBoost: profundidade, taxa e parada antecipada | Mundo 13 | XGBoost: max_depth, learning_rate, early stopping com eval_set, scale_pos_weight |
| LightGBM: categorias nativas e num_leaves | Mundo 13 | LightGBM: categoria nativa, num_leaves escolhido por validação cruzada |
| DBSCAN: grupos de qualquer forma e o ruído | Mundo 09 | DBSCAN: eps pelo cotovelo da distância ao k-ésimo vizinho, min_samples, ruído -1 |
| Isolation Forest: o estranho sem rótulo | Mundo 14 | Isolation Forest: score_samples, contamination, corte escolhido com poucos rótulos |
| Limpar a planilha suja com pandas | Mundo 02 | limpeza com pandas: vírgula decimal, códigos de falha, linhas repetidas |
| Descida do gradiente sem biblioteca | Mundo 04 | descida do gradiente com numpy, taxa e padronização |
| O pipeline que vaza: seleção, grupos e a coluna que sabe a resposta | Mundo 12 | três vazamentos: seleção antes da validação, GroupKFold, coluna do futuro |
| Calibração, curva PR e Brier | Mundo 14 | tabela de calibração, Brier, curva PR, CalibratedClassifierCV |
| Comparação pareada, RandomizedSearchCV e validação aninhada | Mundo 12 | comparação pareada por dobra, bootstrap, RandomizedSearchCV, validação aninhada |
| Lags e backtest dia a dia | Mundo 16 | lags com shift, linha de base da semana passada, backtest dia a dia |
| Modelo em produção: joblib, prever() e PSI | Mundo 17 | joblib, prever() que recusa entrada ruim, PSI |
| Ponta da passarela: projeto aberto com boosting | Mundo 18 | projeto aberto com rubrica própria: avaliação, modelo (boosting vale), limiar pelo custo e relatório |

- Uma etiqueta abre quando o mundo ligado a ela termina, em qualquer ordem. Nada do avançado tranca o curso.
- Dá XP na primeira vez. **Não conta** no percentual, nos carimbos nem no certificado, que continuam só com os 18 mundos.
- XGBoost (~6 MB) e LightGBM (~5,6 MB) só baixam nas missões que usam cada um.
- Conteúdo em `ferramentas/avancado/a01.py` a `a13.py`; `python3 ferramentas/gerar_avancado.py` grava `conteudo/avancado/`. Testes: `testes/avancado.py` (soluções, alternativas e erros conhecidos, com as versões do Pyodide), `testes/avancado_pyodide.mjs` (tempo no Pyodide de verdade) e `testes/passarela.mjs` (a tela).

## Como rodar e testar

```bash
python3 -m http.server 8765               # na raiz do repositório
npm i --no-save playwright axe-core
mkdir -p code-fauna/js && printf '' > code-fauna/js/medicao.js   # contador comum do hub, vazio no teste local
node testes/e2e.js http://localhost:8765/           # ementa, aulas, 404, celular, movimento reduzido
node testes/jogo.mjs http://localhost:8765/         # joga as 72 lições e missões (SEM_PYTHON=1 sem acesso ao Pyodide)
node testes/conta.mjs http://localhost:8765/        # biblioteca de login e fluxo da conta
node testes/acessibilidade.mjs http://localhost:8765/
python3 testes/solucoes.py                          # roda cada solução com numpy 2.0, pandas 2.2 e scikit-learn 1.6
```

## Onde fica cada coisa

- Lições e missões: `ferramentas/mundos/m01.py` a `m18.py` (regras em `ferramentas/AUTORIA.md`); `python3 ferramentas/gerar_conteudo.py` grava `conteudo/jogo/`.
- Página do jogo e 404: `ferramentas/gerar_pagina.py`; ementa: `ferramentas/gerar_ementa.py` (textos em `ementa/fonte/`); aulas abertas: `ferramentas/gerar_aulas.py`.
- Arte (cenas, bichos, ícones): `python3 ferramentas/arte/gerar_arte.py`.
- Jogo: `js/jogo/`, Python no navegador: `js/python/`, estilo: `css/jogo.css`.
- Banco (Supabase): `supabase/esquema.sql` (tabela `progresso_ml`, certificado `ml`, sigla RML, mínimo 72).

Todos os geradores têm `--conferir`, que o CI usa para barrar página desatualizada. Não edite HTML gerado à mão.

## Dados e créditos

- A estação Mosaic, as leituras dos sensores e os registros das lições são inventados para ensinar.
- O projeto final usa o conjunto Wine do scikit-learn (`load_wine`), de Forina et al., UCI Machine Learning Repository, CC BY 4.0, doi:10.24432/C5PC7J.
- Fontes: Inter, IBM Plex Mono e Source Serif 4, sob SIL Open Font License (`fontes/LICENCA-*.txt`).
- Pyodide (MPL-2.0) e supabase-js (MIT, `js/vendor/`).

## Licenças

Código sob AGPL-3.0 (`LICENSE`); conteúdo educacional e arte sob CC BY-NC-SA 4.0 (`LICENSE-CONTEUDO`). Nome e logo seguem a política de marca da Code Fauna.
