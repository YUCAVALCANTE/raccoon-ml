"""As cenas dos 18 mundos: cada mundo é um canto do laboratório da estação Mosaic, à noite, montado em recorte de
papel (peças com sombra de papel levantado, hachura de gravura, alfinetes de entomologia, etiquetas de catálogo,
fita crepe e carimbo). A parede é índigo tingido, a bancada é de madeira clara e a luz do lampião é âmbar.
O objeto do meio conta o assunto do mundo; os bichos entram vivos pela página, não aqui."""
import math
import random

from papel import (AMB, AMBE, CINZA, CINZAE, CREME, ESC, IND, INDC, KRAFT, TINTA, alfinete, carimbo, defs, etiqueta,
                   fita, grupo, hachura, peca)

W, H = 560, 420
VERDE, VERDEE, ROSA, VERM = "#6f8f4e", "#4f6b38", "#e7cdb4", "#c8473a"
MADEIRA, MADEIRAE, MADEIRAC = "#c9a06a", "#5a3c28", "#e6c48e"


def fundo(k, chao=330, janela=False, R=None):
    s = (f'<radialGradient id="halo{k}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{AMB}" stop-opacity=".34"/>'
         f'<stop offset="1" stop-color="{AMB}" stop-opacity="0"/></radialGradient>')
    s += f'<rect width="{W}" height="{H}" fill="{IND}" filter="url(#t{k})"/>'
    s += f'<circle cx="300" cy="120" r="300" fill="url(#halo{k})"/>'
    if janela:
        s += grupo(k, '<path d="M24 40 L150 36 L152 190 L26 194Z" fill="#6b4a30"/>')
        s += f'<path d="M36 50 L140 47 L141 180 L37 183Z" fill="{ESC}"/>'
        s += peca(k, "M112 74 a14 14 0 1 0 0.1 0Z", CREME)
        s += grupo(k, '<path d="M36 150 Q52 120 66 146 Q80 116 96 144 Q112 118 126 146 Q134 132 141 140 L141 180 L37 183Z" fill="#0f1436"/>', "m")
        s += grupo(k, '<path d="M86 48 L90 48 L91 181 L87 181Z M36 112 L141 110 L141 115 L36 117Z" fill="#6b4a30"/>')
    s += grupo(k, f'<path d="M-10 {chao} L570 {chao-6} L570 {chao+22} L-10 {chao+28}Z" fill="{MADEIRA}"/>'
                  f'<path d="M-10 {chao+28} L570 {chao+22} L570 430 L-10 430Z" fill="{MADEIRAE}"/>')
    s += f'<path d="M-10 {chao+28} L570 {chao+22}" stroke="{MADEIRAC}" stroke-width="1.6" opacity=".7"/>'
    return s


def quadro(k, x, y, w, h, cor=CREME, pinos=True, ang=0):
    """Prancha de papel presa na parede, com alfinete nos cantos."""
    c = (x + w / 2, y + h / 2)
    s = f'<g transform="rotate({ang} {c[0]} {c[1]})">' + grupo(k, f'<path d="M{x} {y+2} L{x+w} {y} L{x+w+2} {y+h} L{x+1} {y+h+2}Z" fill="{cor}"/>')
    if pinos:
        s += alfinete(x + 8, y + 8, AMB, 10) + alfinete(x + w - 8, y + 6, AMB, 10)
    return s + '</g>'


def eixos(x0, y0, x1, y1):
    return f'<path d="M{x0} {y1} V{y0} M{x0} {y1} H{x1}" stroke="{TINTA}" stroke-width="1.8" opacity=".75" fill="none"/>'


def folha(k, x, y, cor=VERDE, ang=0, t=1):
    return f'<g transform="translate({x} {y}) rotate({ang}) scale({t})">' + peca(k, "M-14 0 c8 -11 22 -11 28 0 c-6 10 -20 11 -28 0Z", cor) + f'<path d="M-13 0 H13" stroke="{VERDEE}" stroke-width="1"/></g>'


def vieira(k, x, y, cor=CREME, t=1, ang=0):
    raios = "".join(f'<path d="M0 6 L{-12 + i*6:.1f} {-11 + abs(i-2)*2.2:.1f}" stroke="#a88f78" stroke-width="1"/>' for i in range(5))
    return (f'<g transform="translate({x} {y}) rotate({ang}) scale({t})">' + peca(k, "M0 6 L-13 -6 C-11 -17 11 -17 13 -6 Z", cor) + raios
            + f'<path d="M-5 6 h10 v-3 h-10Z" fill="{cor}"/></g>')


def frasco(k, x, y, w=46, h=60, cor="#9fb3d9", tampa=AMBE, rot=None, conteudo=""):
    s = grupo(k, f'<path d="M{x} {y} L{x+w} {y} L{x+w+2} {y+h} C{x+w+2} {y+h+8} {x-2} {y+h+8} {x-2} {y+h}Z" fill="{cor}" fill-opacity=".55"/>'
                 f'<path d="M{x-4} {y-12} L{x+w+4} {y-12} L{x+w+4} {y+2} L{x-4} {y+2}Z" fill="{tampa}"/>', "v")
    s += conteudo
    s += f'<path d="M{x+6} {y+8} V{y+h-6}" stroke="#fff" stroke-width="3" opacity=".35"/>'
    if rot:
        s += etiqueta(k, x + 3, y + h * .45, w - 6, 16, rot, 0, 8)
    return s


def bandeja(k, x, y, w=150, rot=None, itens="", cor="#26307a"):
    s = grupo(k, f'<path d="M{x} {y} L{x+w} {y-3} L{x+w-7} {y+30} L{x+7} {y+33}Z" fill="{cor}"/>'
                 f'<path d="M{x} {y} L{x+w} {y-3} L{x+w} {y+4} L{x} {y+7}Z" fill="#46529a"/>')
    s += itens
    if rot:
        s += etiqueta(k, x + w / 2 - 40, y + 36, 80, 20, rot, -1, 9)
    return s


def pinos_dispersao(R, x0, y0, x1, y1, n, f, cor, cor2=None, sep=None):
    """Pontos alfinetados; f(u) dá a altura (0 a 1) para u em 0..1. sep: função que decide a classe."""
    s = ""
    for _ in range(n):
        u = R.random()
        v = min(.95, max(.05, f(u) + R.gauss(0, .07)))
        x, y = x0 + u * (x1 - x0), y1 - v * (y1 - y0)
        c = cor2 if sep and sep(u, v) else cor
        s += f'<ellipse cx="{x+1.6:.1f}" cy="{y+2:.1f}" rx="3.6" ry="2.6" fill="#05061a" opacity=".35"/><circle cx="{x:.1f}" cy="{y:.1f}" r="3.8" fill="{c}"/><circle cx="{x-1.2:.1f}" cy="{y-1.3:.1f}" r="1" fill="#fff" opacity=".7"/>'
    return s


def pino(x, y, c, r=3.8):
    return f'<ellipse cx="{x+1.6:.1f}" cy="{y+2:.1f}" rx="{r-.2:.1f}" ry="{r*.7:.1f}" fill="#05061a" opacity=".35"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/><circle cx="{x-1.2:.1f}" cy="{y-1.3:.1f}" r="1" fill="#fff" opacity=".7"/>'


def lampiao(k, x, y0=0, y=60, luz=True):
    s = f'<path d="M{x} {y0} V{y}" stroke="{TINTA}" stroke-width="2.4"/>'
    if luz:
        s += f'<path d="M{x} {y+26} L{x-120} 330 L{x+120} 330Z" fill="{AMB}" opacity=".12"/>'
    return s + grupo(k, f'<path d="M{x-18} {y} L{x+18} {y} L{x+25} {y+18} L{x-25} {y+18}Z" fill="#3b2c2a"/><path d="M{x-13} {y+18} C{x-13} {y+32} {x+13} {y+32} {x+13} {y+18}Z" fill="{AMB}"/>')


def texto(x, y, t, tam=12, cor=TINTA, anc="middle", serif=False, peso=400, ang=0):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    fam = "Source Serif 4, DejaVu Serif, Georgia, serif" if serif else "IBM Plex Mono, DejaVu Sans Mono, monospace"
    return f'<text x="{x}" y="{y}" text-anchor="{anc}" font-family="{fam}" font-size="{tam}" font-weight="{peso}" fill="{cor}" transform="rotate({ang} {x} {y})">{t}</text>'


# ---------------- os 18 cantos ----------------

def m01(k, R):
    """Problem: a ficha da pergunta, o pote da baseline (todas iguais) e a concha diferente sob a lupa."""
    s = fundo(k, janela=True) + lampiao(k, 330)
    s += quadro(k, 190, 60, 200, 150, CREME, ang=-2)
    s += f'<g transform="rotate(-2 290 135)">' + "".join(f'<path d="M204 {98+i*18} H378" stroke="#9db0d6" stroke-width="1"/>' for i in range(6))
    s += f'<path d="M204 86 H378" stroke="{VERM}" stroke-width="1.4"/>' + texto(290, 80, "PERGUNTA Nº 1", 11, TINTA, peso=600)
    s += texto(212, 112, "alvo: doente?", 13, TINTA, "start", True) + texto(212, 148, "exemplos: 1000", 12, TINTA, "start", True) + texto(212, 166, "palpite: saudável", 12, TINTA, "start", True)
    s += '</g>' + carimbo(362, 184, "BASELINE · 99%", 30, -14)
    s += frasco(k, 66, 252, 70, 74, rot="99% IGUAIS", conteudo="".join(vieira(k, 78 + (i % 4) * 15, 316 - (i // 4) * 12, CREME, .55) for i in range(16)))
    s += vieira(k, 300, 314, "#7a5a48", 1.1, 8)
    s += grupo(k, f'<circle cx="300" cy="308" r="38" fill="#cfe0f2" fill-opacity=".28"/>', "v") + f'<circle cx="300" cy="308" r="38" fill="none" stroke="#3b2c2a" stroke-width="7"/><path d="M328 336 L380 372" stroke="#3b2c2a" stroke-width="11" stroke-linecap="round"/>'
    s += etiqueta(k, 410, 300, 120, 24, "nº 001 · rara", 3, 9) + alfinete(418, 304, VERM, 9)
    return s


def m02(k, R):
    """Data: três bandejas (treino, validação, teste) e o calendário com os dias de coleta pintados."""
    s = fundo(k) + lampiao(k, 420)
    s += quadro(k, 60, 40, 250, 176, CREME, ang=1)
    s += f'<g transform="rotate(1 185 128)">' + texto(185, 70, "COLETAS · DEZEMBRO", 11, TINTA, peso=600)
    cores = [INDC] * 7 + [AMB] * 2 + [VERM] * 3
    R.shuffle(cores)
    cores = [INDC, INDC, INDC, INDC, INDC, INDC, INDC, AMB, AMB, VERM, VERM, VERM]
    for i in range(12):
        x, y = 78 + (i % 6) * 37, 86 + (i // 6) * 54
        s += f'<rect x="{x}" y="{y}" width="31" height="44" fill="{cores[i]}" fill-opacity=".55" stroke="{TINTA}" stroke-width=".8"/>' + texto(x + 15.5, y + 16, f"{i+1:02d}", 10)
    s += '</g>'
    fich = lambda x, y, n, c: "".join(f'<rect x="{x+i*9}" y="{y-i*3}" width="34" height="24" fill="{CREME}" stroke="{c}" stroke-width="2" filter="url(#m{k})"/>' for i in range(n))
    s += bandeja(k, 30, 290, 170, "TREINO", fich(52, 284, 7, INDC))
    s += bandeja(k, 222, 286, 140, "VALIDAÇÃO", fich(250, 280, 2, AMB))
    s += bandeja(k, 384, 282, 150, "TESTE", fich(412, 276, 3, VERM) + grupo(k, '<path d="M392 268 L526 262 L528 300 L394 306Z" fill="#efe6d1" fill-opacity=".5"/>', "v"))
    s += fita(470, 262, 70, 16, -6) + texto(462, 248, "LACRADO", 10, VERM, peso=700, ang=-6)
    return s


def m03(k, R):
    """Features: réguas de escalas diferentes e a cartela de furos do one-hot."""
    s = fundo(k) + lampiao(k, 120)
    for i, (w, rot, c) in enumerate([(300, "mm", CREME), (120, "m", "#e7d3a6"), (210, "ppm", KRAFT)]):
        y = 70 + i * 52
        s += grupo(k, f'<path d="M230 {y} L{230+w} {y-2} L{230+w} {y+26} L230 {y+28}Z" fill="{c}"/>')
        s += "".join(f'<path d="M{236+j*12} {y} v{10 if j % 5 == 0 else 6}" stroke="{TINTA}" stroke-width="1"/>' for j in range(int(w / 12)))
        s += texto(240, y + 22, rot, 10, TINTA, "start")
    s += texto(380, 238, "z = (x − média) / desvio", 13, CREME, serif=True)
    s += quadro(k, 40, 200, 160, 110, "#d8c49a", ang=-3)
    s += f'<g transform="rotate(-3 120 255)">' + texto(120, 226, "ZONA", 10, TINTA, peso=600)
    for i in range(3):
        for j in range(3):
            s += f'<circle cx="{78+j*42}" cy="{250+i*20}" r="6" fill="{TINTA if i == j else "none"}" stroke="{TINTA}" stroke-width="1.2"/>'
    s += texto(64, 254, "c", 9, TINTA, "end") + texto(64, 274, "m", 9, TINTA, "end") + texto(64, 294, "r", 9, TINTA, "end") + '</g>'
    s += frasco(k, 290, 262, 40, 56, "#c9d8a8", rot="?") + frasco(k, 350, 262, 40, 56, "#c9d8a8", rot="NaN")
    s += etiqueta(k, 410, 300, 120, 24, "mediana do treino", -2, 9)
    return s


def m04(k, R):
    """Regression: a prancha com o barbante âmbar esticado pelo meio da nuvem de pontos."""
    s = fundo(k, janela=True) + lampiao(k, 420)
    s += quadro(k, 180, 40, 340, 250, CREME, ang=-1)
    s += f'<g transform="rotate(-1 350 165)">' + eixos(208, 66, 500, 266)
    s += pinos_dispersao(R, 220, 80, 490, 260, 26, lambda u: .12 + .76 * u, IND)
    s += f'<path d="M214 252 L496 82" stroke="{AMB}" stroke-width="3.4"/>' + alfinete(214, 252, VERM, 9) + alfinete(496, 82, VERM, 9)
    s += texto(470, 284, "kWh", 10, TINTA) + texto(350, 60, "CONSUMO × TEMPERATURA", 10, TINTA, peso=600) + '</g>'
    s += grupo(k, f'<path d="M40 296 L150 292 L152 326 L42 330Z" fill="#3b4250"/>') + texto(96, 316, "432 kWh", 12, AMB, peso=600)
    return s


def m05(k, R):
    """Classification: dois tipos de alfinete e o papel vegetal âmbar cobrindo a região dos suspeitos."""
    s = fundo(k) + lampiao(k, 130)
    s += quadro(k, 70, 36, 420, 270, CREME, ang=1)
    s += f'<g transform="rotate(1 280 171)">' + eixos(98, 60, 470, 284)
    s += grupo(k, f'<path d="M300 60 C320 140 300 200 360 284 L470 284 L470 60Z" fill="{AMB}" fill-opacity=".4"/>', "v")
    s += f'<path d="M300 60 C320 140 300 200 360 284" stroke="{AMBE}" stroke-width="2.6" fill="none" stroke-dasharray="8 5"/>'
    for _ in range(18):
        s += pino(R.uniform(110, 290), R.uniform(80, 270), IND)
    for _ in range(12):
        s += pino(R.uniform(350, 460), R.uniform(76, 270), VERM)
    s += texto(380, 300, "SUSPEITA", 10, AMBE, peso=700) + texto(180, 300, "NORMAL", 10, IND, peso=700) + '</g>'
    return s


def m06(k, R):
    """Trees: uma árvore de barbante com perguntas penduradas e uma pequena floresta de papel na bancada."""
    s = fundo(k) + lampiao(k, 470)
    s += alfinete(280, 34, AMB, 12)
    s += f'<path d="M280 40 L170 120 M280 40 L390 120 M170 140 L110 214 M170 140 L230 214 M390 140 L450 214" stroke="#d9c7a6" stroke-width="2.2" fill="none"/>'
    s += etiqueta(k, 220, 30, 120, 26, "largura < 8?", 0, 10)
    s += etiqueta(k, 116, 116, 110, 26, "peso < 40?", -3, 10) + etiqueta(k, 336, 116, 110, 26, "cor = parda?", 3, 10)
    for x, c in [(110, VERDE), (230, CREME), (450, "#7a5a48")]:
        s += (folha(k, x, 232, c) if c == VERDE else vieira(k, x, 232, c, 1.1))
    s += etiqueta(k, 392, 218, 60, 22, "folha", 0, 9)
    for i, x in enumerate([90, 150, 210, 270, 330, 400, 460]):
        h = 44 + (i * 17) % 30
        s += grupo(k, f'<path d="M{x} 322 L{x-20} 322 L{x} {322-h} L{x+20} 322Z" fill="{[VERDEE, VERDE, "#5d7a42"][i % 3]}"/><path d="M{x-3} 322 h6 v8 h-6Z" fill="{MADEIRAE}"/>')
    s += etiqueta(k, 220, 360, 140, 22, "FLORESTA · 30 árvores", 0, 9)
    return s


def m07(k, R):
    """Margins: a rua mais larga entre duas turmas de alfinetes, marcada com fita, e os vetores de suporte circulados."""
    s = fundo(k, janela=True) + lampiao(k, 360)
    s += quadro(k, 170, 40, 360, 260, CREME, ang=-1)
    s += f'<g transform="rotate(-1 350 170)">' + eixos(196, 64, 510, 280)
    s += f'<path d="M220 270 L480 70" stroke="{AMB}" stroke-width="22" opacity=".35"/><path d="M204 252 L464 52 M236 288 L496 88" stroke="{AMBE}" stroke-width="2" stroke-dasharray="7 5" fill="none"/>'
    s += f'<path d="M220 270 L480 70" stroke="{AMBE}" stroke-width="2.6"/>'
    for x, y in [(230, 200), (250, 150), (270, 230), (290, 120), (220, 120), (300, 180), (260, 100), (320, 140)]:
        s += pino(x, y, IND)
    for x, y in [(380, 230), (420, 190), (440, 250), (470, 150), (400, 270), (360, 260), (480, 220)]:
        s += pino(x, y, VERM)
    for x, y in [(320, 140), (360, 260)]:
        s += f'<circle cx="{x}" cy="{y}" r="10" fill="none" stroke="{TINTA}" stroke-width="1.6"/>'
    s += '</g>' + etiqueta(k, 30, 300, 120, 24, "C = 1 · RBF", -3, 10)
    return s


def m08(k, R):
    """Bayes: potes de contas (contagens) e a pilha de relatórios de campo."""
    s = fundo(k) + lampiao(k, 280)
    for i, (rot, n, c) in enumerate([("ALGA", 9, VERDE), ("MARÉ", 5, VERM), ("CHUVA", 7, INDC)]):
        x = 60 + i * 90
        contas = "".join(f'<circle cx="{x+10+(j % 4)*9}" cy="{312-(j//4)*9}" r="4" fill="{c}"/>' for j in range(n))
        s += frasco(k, x, 250, 50, 70, rot=rot, conteudo=contas)
    for i in range(5):
        s += f'<g transform="rotate({-6+i*3} 420 260)">' + grupo(k, f'<path d="M350 {200-i*6} L490 {196-i*6} L492 {300-i*6} L352 {304-i*6}Z" fill="{CREME}"/>', "m") + '</g>'
    s += "".join(f'<path d="M366 {226+i*14} H{470 - (i*23) % 50}" stroke="#7d8db8" stroke-width="2"/>' for i in range(5))
    s += texto(420, 184, "RELATÓRIOS DE CAMPO", 10, CREME, peso=600)
    s += quadro(k, 70, 50, 240, 120, "#d8c49a", ang=-2)
    s += texto(190, 100, "P(alga | maré)", 17, TINTA, serif=True, ang=-2) + texto(190, 132, "= P(maré | alga) · P(alga) / P(maré)", 9, TINTA, ang=-2)
    return s


def m09(k, R):
    """Clusters: conchas agrupadas em três rodas de barbante na bancada, sem etiqueta nenhuma."""
    s = fundo(k) + lampiao(k, 280)
    s += quadro(k, 150, 40, 260, 150, CREME, ang=1)
    s += f'<g transform="rotate(1 280 115)">' + texto(280, 70, "SENSORES · SEM RÓTULO", 10, TINTA, peso=600)
    for cx, cy, c in [(210, 130, IND), (290, 110, AMB), (360, 150, VERM)]:
        for _ in range(7):
            s += pino(cx + R.gauss(0, 13), cy + R.gauss(0, 10), c)
        s += f'<path d="M{cx-9} {cy-9} L{cx+9} {cy+9} M{cx+9} {cy-9} L{cx-9} {cy+9}" stroke="{TINTA}" stroke-width="2.6"/>'
    s += '</g>'
    for cx, c in [(110, CREME), (280, ROSA), (450, "#cbb59a")]:
        s += f'<ellipse cx="{cx}" cy="318" rx="74" ry="22" fill="none" stroke="#d9c7a6" stroke-width="2.4" stroke-dasharray="1 0"/>'
        for j in range(5):
            s += vieira(k, cx - 44 + j * 22, 316 + (j % 2) * 6, c, .8, (j - 2) * 12)
    return s


def m10(k, R):
    """Dimensions: o lampião projeta a sombra de uma nuvem de pontos na parede, e a sombra vira uma linha só."""
    s = fundo(k)
    s += f'<path d="M100 70 L520 120 L520 230 L100 300Z" fill="{AMB}" opacity=".14"/>'
    s += lampiao(k, 90, 0, 60, luz=False)
    s += grupo(k, f'<path d="M220 150 L300 130 L340 170 L340 250 L260 270 L220 230Z" fill="#9fb3d9" fill-opacity=".3"/>', "v")
    s += f'<path d="M220 150 L300 130 L340 170 L260 190Z M260 190 V270 M220 150 V230 L260 270 M340 170 V250 L260 270" stroke="#c9d6ee" stroke-width="1.3" fill="none" opacity=".8"/>'
    for i in range(16):
        u = i / 15
        s += pino(232 + u * 96 + R.gauss(0, 6), 236 - u * 70 + R.gauss(0, 8), CREME, 3.4)
    s += quadro(k, 410, 70, 110, 190, CREME, ang=0)
    s += f'<path d="M424 236 L506 96" stroke="{AMBE}" stroke-width="2"/>'
    for i in range(16):
        u = i / 15
        s += pino(428 + u * 74, 230 - u * 128 + R.gauss(0, 3), IND, 3.2)
    s += texto(465, 252, "PC1 · 82%", 9, TINTA, peso=600)
    s += etiqueta(k, 60, 300, 150, 24, "40 medições → 3", -2, 10)
    return s


def m11(k, R):
    """Metrics: a matriz de confusão em quatro gavetas numeradas e a régua do erro."""
    s = fundo(k, janela=True) + lampiao(k, 340)
    nums = [("VP", "8", VERDE), ("FN", "2", VERM), ("FP", "5", AMB), ("VN", "185", INDC)]
    for i, (rot, n, c) in enumerate(nums):
        x, y = 210 + (i % 2) * 150, 60 + (i // 2) * 110
        s += grupo(k, f'<path d="M{x} {y} L{x+136} {y-2} L{x+136} {y+96} L{x} {y+98}Z" fill="#4a3020"/>', "m")
        s += grupo(k, f'<path d="M{x+48} {y+70} L{x+88} {y+70} L{x+88} {y+76} L{x+48} {y+76}Z" fill="{AMBE}"/>', "m")
        s += etiqueta(k, x + 28, y + 14, 80, 46, "", 0) + texto(x + 68, y + 34, rot, 10, c if c != INDC else IND, peso=700) + texto(x + 68, y + 52, n, 14, TINTA, peso=600)
    s += texto(160, 120, "real +", 10, CREME, "end") + texto(160, 230, "real −", 10, CREME, "end")
    s += grupo(k, f'<path d="M30 300 L250 296 L250 318 L30 322Z" fill="{CREME}"/>')
    s += "".join(f'<path d="M{36+j*10} 298 v{8 if j % 5 == 0 else 4}" stroke="{TINTA}" stroke-width="1"/>' for j in range(21))
    s += texto(140, 318, "MAE · RMSE", 9, TINTA)
    s += carimbo(470, 300, "97% · E DAÍ?", 30, 10)
    return s


def m12(k, R):
    """Validation: cinco bandejas (as dobras), uma de cada vez acesa em âmbar, e o teste lacrado na prateleira."""
    s = fundo(k) + lampiao(k, 300)
    for i in range(5):
        x = 20 + i * 106
        s += bandeja(k, x, 290 - (i % 2) * 4, 96, f"DOBRA {i+1}", "".join(vieira(k, x + 20 + j * 18, 288 - (i % 2) * 4, AMB if i == 2 else CREME, .6) for j in range(4)), cor="#7a4f1a" if i == 2 else "#26307a")
    s += grupo(k, '<path d="M330 120 L520 116 L520 128 L330 132Z" fill="#6b4a30"/>')
    s += grupo(k, '<path d="M380 70 L470 68 L472 118 L382 120Z" fill="#4a3020"/>', "m") + fita(426, 92, 96, 18, -4, VERM, .75) + texto(426, 96, "TESTE", 10, CREME, peso=700, ang=-4)
    s += quadro(k, 50, 50, 230, 150, CREME, ang=-2)
    s += f'<g transform="rotate(-2 165 125)">' + eixos(74, 74, 260, 180)
    for i, v in enumerate([.71, .74, .69, .73, .72]):
        s += f'<rect x="{88+i*34}" y="{180 - v*130:.0f}" width="22" height="{v*130:.0f}" fill="{IND}" fill-opacity=".75"/>'
    s += f'<path d="M80 {180-.72*130:.0f} H256" stroke="{AMBE}" stroke-width="2" stroke-dasharray="6 4"/>' + texto(166, 196, "média 0,72 ± 0,02", 9, TINTA) + '</g>'
    return s


def m13(k, R):
    """Tuning: o painel de botões (hiperparâmetros) e o encanamento do pipeline, peça por peça."""
    s = fundo(k) + lampiao(k, 470)
    s += grupo(k, '<path d="M40 50 L300 46 L302 190 L42 194Z" fill="#3b4250"/>')
    for i, (rot, ang) in enumerate([("max_depth", -40), ("n_estimators", 30), ("min_leaf", 70)]):
        x = 86 + i * 82
        s += f'<circle cx="{x}" cy="112" r="26" fill="#262b36" stroke="{CINZA}" stroke-width="2"/><path d="M{x} 112 L{x + 20*math.sin(math.radians(ang)):.1f} {112 - 20*math.cos(math.radians(ang)):.1f}" stroke="{AMB}" stroke-width="4" stroke-linecap="round"/>'
        s += texto(x, 162, rot, 8, CREME)
    s += texto(170, 74, "GRADE · 6 COMBINAÇÕES", 9, AMB, peso=600)
    caixas = [("imputar", CREME), ("escalar", "#e7d3a6"), ("one-hot", KRAFT), ("floresta", VERDE)]
    for i, (rot, c) in enumerate(caixas):
        x = 40 + i * 128
        s += grupo(k, f'<path d="M{x} 248 L{x+96} 246 L{x+97} 300 L{x+1} 302Z" fill="{c}"/>') + texto(x + 48, 280, rot, 10, TINTA, peso=600)
        if i < 3:
            s += grupo(k, f'<path d="M{x+97} 268 L{x+128} 268 L{x+128} 280 L{x+97} 280Z" fill="#8a96a8"/>', "m")
    s += etiqueta(k, 190, 340, 180, 22, "Pipeline(...).fit(X_treino)", 0, 9)
    return s


def m14(k, R):
    """Imbalance: muitas conchas claras e uma só vermelha, a lupa em cima dela e o mostrador do limiar."""
    s = fundo(k, janela=True) + lampiao(k, 300)
    for i in range(34):
        x, y = 190 + (i % 12) * 28 + R.uniform(-4, 4), 262 + (i // 12) * 22 + R.uniform(-3, 3)
        s += vieira(k, x, y, CREME if i != 21 else VERM, .62, R.uniform(-20, 20))
    s += f'<circle cx="{190 + 9*28}" cy="{262+22}" r="30" fill="none" stroke="#3b2c2a" stroke-width="6"/><path d="M{190+9*28+22} {262+44} L{190+9*28+56} {262+80}" stroke="#3b2c2a" stroke-width="10" stroke-linecap="round"/>'
    s += grupo(k, '<path d="M200 40 L470 36 L472 200 L202 204Z" fill="#3b4250"/>')
    s += f'<path d="M260 170 A80 80 0 0 1 420 170" fill="none" stroke="{CINZA}" stroke-width="10"/><path d="M260 170 A80 80 0 0 1 290 110" fill="none" stroke="{VERM}" stroke-width="10"/>'
    s += f'<path d="M340 170 L300 116" stroke="{AMB}" stroke-width="4" stroke-linecap="round"/><circle cx="340" cy="170" r="7" fill="{AMB}"/>'
    s += texto(336, 66, "LIMIAR 0,10", 12, AMB, peso=600) + texto(336, 196, "custo: FN×10 + FP×1", 9, CREME)
    s += etiqueta(k, 40, 300, 120, 24, "1 em 100", -3, 10)
    return s


def m15(k, R):
    """Explain: a lupa sobre as barras de importância e a balança com os dois grupos."""
    s = fundo(k) + lampiao(k, 160)
    s += quadro(k, 230, 40, 290, 200, CREME, ang=1)
    s += f'<g transform="rotate(1 375 140)">' + texto(375, 68, "POR QUE O ALARME TOCOU?", 10, TINTA, peso=600)
    for i, (rot, v) in enumerate([("chuva", .9), ("salinidade", .5), ("turbidez", .32), ("hora", .1)]):
        y = 86 + i * 34
        s += texto(320, y + 16, rot, 10, TINTA, "end") + f'<rect x="328" y="{y}" width="{v*170:.0f}" height="22" fill="{AMB if i == 0 else IND}" fill-opacity=".8"/>'
    s += '</g>'
    s += f'<path d="M120 120 V300 M60 140 H180" stroke="#3b2c2a" stroke-width="5"/><path d="M90 300 H150" stroke="#3b2c2a" stroke-width="8"/>'
    s += f'<path d="M60 140 L40 210 H80Z M180 140 L160 196 H200Z" fill="none" stroke="#d9c7a6" stroke-width="1.6"/>'
    s += grupo(k, f'<path d="M34 210 C34 226 86 226 86 210Z" fill="{AMBE}"/><path d="M154 196 C154 212 206 212 206 196Z" fill="{IND}"/>', "m")
    s += texto(60, 244, "Ponta 44%", 9, CREME) + texto(180, 230, "Vila 6%", 9, CREME)
    s += etiqueta(k, 300, 300, 200, 24, "explicar ≠ causar", -2, 10)
    return s


def m16(k, R):
    """Forecast: a tábua de marés com o passado anotado e o futuro coberto por papel vegetal."""
    s = fundo(k, janela=True) + lampiao(k, 470)
    s += quadro(k, 170, 50, 360, 220, CREME, ang=-1)
    s += f'<g transform="rotate(-1 350 160)">' + eixos(194, 74, 510, 250)
    pts = " ".join(f"{196 + i*4},{170 - 50*math.sin(i/6.5) - 12*math.sin(i/1.7):.1f}" for i in range(78))
    s += f'<polyline points="{pts}" fill="none" stroke="{IND}" stroke-width="2.2"/>'
    s += grupo(k, '<path d="M420 74 L510 74 L510 250 L420 250Z" fill="#efe6d1" fill-opacity=".55"/>', "v")
    s += f'<path d="M420 70 V254" stroke="{VERM}" stroke-width="2"/>' + texto(420, 268, "hoje", 9, VERM) + texto(464, 96, "?", 22, AMBE, serif=True, peso=700) + '</g>'
    s += grupo(k, '<path d="M40 210 L150 206 L152 320 L42 324Z" fill="#f3ead6"/>')
    s += f'<path d="M40 228 L151 224" stroke="{VERM}" stroke-width="10"/>' + texto(96, 280, "seg", 16, TINTA, serif=True, peso=700)
    s += etiqueta(k, 300, 300, 200, 24, "TimeSeriesSplit · lag 7", 2, 9)
    return s


def m17(k, R):
    """Robustness: o sensor velho e o sensor novo lado a lado, com as leituras deslocadas, e a chuva na janela."""
    s = fundo(k, janela=True) + lampiao(k, 360)
    s += "".join(f'<path d="M{40+i*13} {56+(i*37) % 110} l-5 12" stroke="#9fb3d9" stroke-width="1.4" opacity=".8"/>' for i in range(8))
    s += quadro(k, 190, 50, 330, 190, CREME, ang=1)
    s += f'<g transform="rotate(1 355 145)">' + eixos(214, 76, 500, 220)
    for i, v in enumerate([.1, .3, .7, .95, .6, .25, .08]):
        s += f'<rect x="{224+i*20}" y="{220 - v*120:.0f}" width="16" height="{v*120:.0f}" fill="{IND}" fill-opacity=".7"/>'
        s += f'<rect x="{304+i*20}" y="{220 - v*110:.0f}" width="16" height="{v*110:.0f}" fill="{VERM}" fill-opacity=".45"/>'
    s += texto(290, 92, "antes", 10, IND, peso=600) + texto(420, 92, "depois", 10, VERM, peso=600) + '</g>'
    for x, c, rot in [(60, CINZA, "SENSOR v1"), (190, "#d9d4c4", "SENSOR v2")]:
        s += grupo(k, f'<path d="M{x} 260 L{x+70} 258 L{x+72} 322 L{x+2} 324Z" fill="{c}"/><path d="M{x+20} 258 V230 M{x+50} 258 V240" stroke="#3b2c2a" stroke-width="4"/>')
        s += f'<circle cx="{x+35}" cy="286" r="12" fill="#1b2150"/>' + etiqueta(k, x - 6, 330, 84, 18, rot, 0, 8)
    s += carimbo(450, 300, "DADO NOVO · MUDOU?", 34, -8)
    return s


def m18(k, R):
    """Challenge: a pasta do relatório com o carimbo de entregue, o diagrama do pipeline e a garrafa do conjunto Wine."""
    s = fundo(k) + lampiao(k, 300)
    s += grupo(k, f'<path d="M150 70 L420 64 L424 300 L154 306Z" fill="{KRAFT}"/>')
    s += grupo(k, f'<path d="M170 84 L404 80 L406 286 L172 290Z" fill="{CREME}"/>', "m")
    s += texto(288, 112, "PIPELINE DA ESTAÇÃO", 12, TINTA, peso=700)
    linhas = ["pergunta · dados · licença", "baseline 0,333", "CV: logística 0,978", "teste (uma vez) 0,981", "limites: 3"]
    s += "".join(texto(186, 146 + i * 26, t, 11, TINTA, "start", True) for i, t in enumerate(linhas))
    s += carimbo(370, 256, "ENTREGUE · MOSAIC", 34, -12)
    s += grupo(k, f'<path d="M462 160 L486 160 L488 200 C506 210 508 226 508 240 L508 318 L440 318 L440 240 C440 226 442 210 460 200Z" fill="#4a2030"/>', "m")
    s += etiqueta(k, 446, 250, 58, 30, "WINE", 0, 9) + texto(474, 300, "UCI", 8, CREME)
    s += etiqueta(k, 30, 300, 110, 24, "random_state=0", -3, 9)
    return s


CENAS = [m01, m02, m03, m04, m05, m06, m07, m08, m09, m10, m11, m12, m13, m14, m15, m16, m17, m18]


def svg_mundo(n):
    k = f"w{n:02d}"
    corpo = CENAS[n - 1](k, random.Random(n))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{defs(k, .7)}{corpo}</svg>'
