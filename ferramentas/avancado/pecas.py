"""Peças do nível avançado, a Passarela do Mangue. Usa as mesmas peças dos mundos (ferramentas/base.py), mais o exercício de
escrever uma função inteira, com casos de teste escondidos, soluções alternativas e erros conhecidos (só para o CI)."""
import base
from base import P, arq, cod, codigo, csv, escolha, glossario, ideia, numero, op  # noqa: F401

SK, XGB, LGB, NP = ("sklearn",), ("xgboost",), ("lightgbm",), ("numpy",)


def ex(titulo, texto, trecho, quem=None, **mais):
    """Cartão com exemplo resolvido: o trecho vem do mesmo código em português, traduzido pelo glossário."""
    return ideia(titulo, texto, quem, trecho=cod(trecho), **mais)


def troca(sol, *pares):
    """Uma variação da solução oficial, trocando pedaços do código."""
    for a, b in pares:
        assert a in sol, f"trecho não existe na solução: {a}"
        sol = sol.replace(a, b)
    return sol


def escreva(nome, pergunta, base_, solucao, verifica, pistas, certo, provas="", erradas=(), outras=(), **mais):
    """A pessoa escreve a função `nome`. erradas: [(pares de troca ou código, número do teste que deve falhar)]; outras: soluções
    diferentes que também precisam passar. As duas listas não vão para o jogo: testes/avancado.py lê daqui."""
    v = [(f'callable(globals().get("{nome}"))', f"Falta a função `{nome}`. Mantenha o nome e os parâmetros do enunciado.", f"The function `{base._nome(nome)}` is missing. Keep the name and parameters given in the task."), *verifica]
    mais.setdefault("semPrancha", True)
    e = codigo(pergunta, base_, solucao, v, pistas, certo, **mais)
    if provas:
        e["provas"] = cod(provas)
    fonte = lambda x: cod(x if isinstance(x, str) else troca(solucao, *x))
    e["_erradas"] = [(fonte(c), n) for c, n in erradas]
    e["_outras"] = [fonte(c) for c in outras]
    return e


def missao(titulo, minutos, mundo, resumo, cartoes, exercicios, diario, quem="raccoon", **mais):
    return {"titulo": P(*titulo), "minutos": minutos, "mundo": mundo, "resumo": P(*resumo), "quem": quem, "cartoes": cartoes, "exercicios": exercicios, "diario": P(*diario), **mais}
