#!/usr/bin/env python3
"""Grava a arte do jogo em img/: as cenas dos 18 mundos, o laboratório da capa e os três bichos.

  python3 ferramentas/arte/gerar_arte.py
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from bichos import gamba, morcego, raccoon  # noqa: E402
from cena import cena  # noqa: E402
from mundos import svg_mundo  # noqa: E402
from papel import defs  # noqa: E402

IMG = AQUI.parent.parent / "img"

# caixa de cada bicho (x, y, largura, altura), medida no navegador
CAIXAS = {"raccoon": (-8, 26, 316, 216), "nina": (-12, 74, 346, 140), "nina-prateleira": (-12, 74, 346, 172), "tavares": (10, 4, 262, 218)}


def bicho(nome):
    k = {"raccoon": "br", "nina": "bn", "nina-prateleira": "bp", "tavares": "bt"}[nome]
    corpo = {"raccoon": lambda: raccoon(k, carta=False), "nina": lambda: gamba(k), "nina-prateleira": lambda: gamba(k, prateleira=True), "tavares": lambda: morcego(k, galho=True)}[nome]()
    x, y, w, h = CAIXAS[nome]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}">{defs(k, .8)}<g class="corpo">{corpo}</g></svg>\n'


def main():
    (IMG / "cenas").mkdir(parents=True, exist_ok=True)
    (IMG / "bichos").mkdir(parents=True, exist_ok=True)
    for n in range(1, 19):
        (IMG / "cenas" / f"m{n:02d}.svg").write_text(svg_mundo(n) + "\n", encoding="utf-8")
    capa = cena("cp", bichos=False).replace('role="img" aria-label="Laboratório da estação Mosaic à noite"', 'width="1440" height="860"')
    (IMG / "cenas" / "capa.svg").write_text(capa + "\n", encoding="utf-8")
    for nome in CAIXAS:
        (IMG / "bichos" / f"{nome}.svg").write_text(bicho(nome), encoding="utf-8")
    (IMG / "icone.svg").write_text(icone(), encoding="utf-8")
    print("arte gravada em img/")


def icone():
    """Rosto do mão-pelada de frente, em papel recortado sobre índigo."""
    from papel import AMB, CREME, IND, TINTA, peca
    from bichos import PELO, PELOC, PELOE
    k = "ic"
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256">{defs(k, .9)}'
    s += f'<rect width="256" height="256" rx="56" fill="{IND}"/><circle cx="128" cy="118" r="104" fill="{AMB}" opacity=".18"/>'
    s += peca(k, "M58 84 L44 30 L102 58Z M198 84 L212 30 L154 58Z", PELOE)
    s += f'<path d="M60 74 L52 42 L88 60Z M196 74 L204 42 L168 60Z" fill="{CREME}"/>'
    s += peca(k, "M128 46 C184 46 214 92 214 132 C214 176 176 214 128 214 C80 214 42 176 42 132 C42 92 72 46 128 46Z", PELO)
    s += f'<path d="M128 50 C122 70 122 96 128 112 C134 96 134 70 128 50Z" fill="{PELOE}"/>'
    s += f'<path d="M52 128 C70 104 104 106 128 124 C152 106 186 104 204 128 C196 150 168 156 146 146 C138 142 132 140 128 140 C124 140 118 142 110 146 C88 156 60 150 52 128Z" fill="{TINTA}"/>'
    s += f'<path d="M64 108 C80 92 104 94 116 106 M192 108 C176 92 152 94 140 106" stroke="{CREME}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    s += peca(k, "M128 150 C158 150 176 170 176 186 C176 204 150 214 128 214 C106 214 80 204 80 186 C80 170 98 150 128 150Z", PELOC)
    s += f'<path d="M114 160 C114 152 142 152 142 160 C142 170 132 176 128 176 C124 176 114 170 114 160Z" fill="{TINTA}"/>'
    for x in (94, 162):
        s += f'<circle cx="{x}" cy="128" r="11" fill="#2a1a12"/><circle cx="{x+3}" cy="124" r="4" fill="{AMB}"/><circle cx="{x-3}" cy="122" r="2" fill="#fff"/>'
    return s + '</svg>\n'


if __name__ == "__main__":
    main()
