"""As 13 miniaturas da Passarela do Mangue: cada etiqueta tem a sua, sem texto (servem nos dois idiomas). O fundo é a noite
na passarela (céu índigo, tábuas, luz de lampião); no meio, recortado em papel, o objeto que conta o caso da missão."""
import math
import random

from papel import AMB, AMBE, CREME, ESC, IND, INDC, KRAFT, TINTA, alfinete, defs, grupo, hachura, peca

W, H = 560, 420
MAD, MADE, MADC = "#c9a06a", "#5a3c28", "#e6c48e"
VERDE, VERDEE, VERM, AZUL = "#6f8f4e", "#4f6b38", "#c8473a", "#9fb3d9"


def fundo(k, R):
    s = (f'<linearGradient id="c{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121842"/><stop offset="1" stop-color="{IND}"/></linearGradient>'
         f'<radialGradient id="g{k}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{AMB}" stop-opacity=".32"/><stop offset="1" stop-color="{AMB}" stop-opacity="0"/></radialGradient>')
    s += f'<rect width="{W}" height="{H}" fill="url(#c{k})"/><rect width="{W}" height="{H}" fill="{IND}" opacity=".3" filter="url(#t{k})"/>'
    s += "".join(f'<circle cx="{R.uniform(0, W):.0f}" cy="{R.uniform(8, 150):.0f}" r="{R.uniform(1, 2.2):.1f}" fill="{CREME}" opacity="{R.uniform(.4, .8):.2f}"/>' for _ in range(14))
    s += f'<circle cx="280" cy="210" r="250" fill="url(#g{k})"/>'
    # tábuas da passarela, em perspectiva leve
    s += grupo(k, f'<path d="M-10 336 L570 330 L570 430 L-10 430Z" fill="{MAD}"/>')
    s += "".join(f'<path d="M{x} 334 L{x + (x - 280) * .18:.0f} 430" stroke="{MADE}" stroke-width="1.6" opacity=".55"/>' for x in range(20, 560, 56))
    s += f'<path d="M-10 336 L570 330" stroke="{MADC}" stroke-width="2"/>'
    for x, l in ((34, 1), (526, -1)):  # um tronco de mangue em cada ponta, com duas escoras em arco entrando atrás da tábua
        s += f'<path d="M{x} 250 V200" stroke="#2a2440" stroke-width="9" stroke-linecap="round"/>'
        s += "".join(f'<path d="M{x} {250 - i*18} Q{x + l*d*.5:.0f} {244 - i*18} {x + l*d} 334" stroke="#2a2440" stroke-width="6" fill="none" stroke-linecap="round"/>' for i, d in enumerate((-28, 34)))
    return s


def placa(k, x, y, w, h, ang=0, cor=CREME):
    c = (x + w / 2, y + h / 2)
    quadro = grupo(k, f'<path d="M{x+30} {y+h-10} L{x+44} {y+h-10} L{x+46} 340 L{x+30} 340Z M{x+w-44} {y+h-10} L{x+w-30} {y+h-10} L{x+w-30} 340 L{x+w-46} 340Z" fill="{MADE}"/>'
                         f'<path d="M{x-12} {y-10} L{x+w+12} {y-14} L{x+w+14} {y+h+12} L{x-10} {y+h+14}Z" fill="#7a5233"/>')
    return quadro + (f'<g transform="rotate({ang} {c[0]} {c[1]})">' + grupo(k, f'<path d="M{x} {y+2} L{x+w} {y} L{x+w+2} {y+h} L{x+1} {y+h+2}Z" fill="{cor}"/>')
            + alfinete(x + 10, y + 10, AMB, 10) + alfinete(x + w - 10, y + 8, AMB, 10) + '</g>')


def pt(x, y, c, r=6):
    return f'<circle cx="{x+1.5:.1f}" cy="{y+2:.1f}" r="{r}" fill="#05061a" opacity=".3"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>'


def arvore(k, x, y, a, cor=VERDE):
    return (grupo(k, f'<path d="M{x-3} {y} L{x+3} {y} L{x+3} {y-a*.3:.0f} L{x-3} {y-a*.3:.0f}Z" fill="{MADE}"/>')
            + peca(k, f"M{x} {y-a:.0f} L{x+a*.42:.0f} {y-a*.26:.0f} L{x-a*.42:.0f} {y-a*.26:.0f}Z", cor))


def a01(k, R):  # boosting: árvores pequenas, uma depois da outra, somando até a grande
    s = "".join(arvore(k, 90 + i * 76, 330, 40 + i * 30, VERDE if i % 2 else VERDEE) for i in range(6))
    return s + f'<path d="M80 250 Q280 150 500 90" stroke="{AMB}" stroke-width="3" fill="none" stroke-dasharray="8 6"/>' + peca(k, "M500 78 l16 10 l-18 8Z", AMB)


def a02(k, R):  # XGBoost: frasco com a floração de algas
    s = grupo(k, f'<path d="M240 70 L320 70 L320 90 L312 90 L312 150 L392 300 C400 320 388 332 368 332 L192 332 C172 332 160 320 168 300 L248 150 L248 90 L240 90Z" fill="{AZUL}" fill-opacity=".75"/>')
    s += peca(k, "M206 250 C240 236 300 262 352 246 L380 300 C386 318 378 328 362 328 L198 328 C182 328 174 318 180 300Z", VERDE)
    s += "".join(pt(R.uniform(200, 360), R.uniform(262, 320), R.choice(["#8fb35a", "#a8c870", VERDEE]), R.uniform(4, 8)) for _ in range(16))
    s += "".join(f'<circle cx="{R.uniform(250, 310):.0f}" cy="{R.uniform(110, 230):.0f}" r="{R.uniform(3, 7):.0f}" fill="none" stroke="{CREME}" stroke-width="2" opacity=".7"/>' for _ in range(7))
    return s + grupo(k, f'<path d="M236 60 L324 60 L324 74 L236 74Z" fill="{AMBE}"/>')


def a03(k, R):  # LightGBM: árvore que cresce folha por folha, de um lado só, sobre as tocas
    s = "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="9" fill="#2a2024"/>' for x, y in [(120, 362), (250, 378), (400, 366), (480, 390)])
    galhos = [(280, 342, 280, 220), (280, 220, 200, 170), (280, 220, 360, 160), (360, 160, 330, 100), (360, 160, 430, 110), (430, 110, 470, 70)]
    s += "".join(f'<path d="M{a} {b} L{c} {d}" stroke="{MADE}" stroke-width="8" stroke-linecap="round"/>' for a, b, c, d in galhos)
    for x, y, r in [(200, 170, 22), (330, 100, 18), (470, 66, 26), (430, 112, 14)]:
        s += peca(k, f"M{x-r} {y} C{x-r} {y-r*1.3:.0f} {x+r} {y-r*1.3:.0f} {x+r} {y} C{x+r} {y+r*.8:.0f} {x-r} {y+r*.8:.0f} {x-r} {y}Z", VERDE)
    return s


def a04(k, R):  # DBSCAN: duas meias-luas de pontos e o ruído em vermelho
    s = placa(k, 70, 50, 420, 260, -1.5)
    for cx, cy, cor, inv in [(220, 190, IND, 1), (330, 170, AMBE, -1)]:
        for i in range(16):
            a = math.pi * i / 15
            s += pt(cx + 70 * math.cos(a) * inv + R.uniform(-5, 5), cy - 55 * math.sin(a) * inv + R.uniform(-5, 5), cor, 5)
    return s + pt(120, 90, VERM, 6) + pt(440, 270, VERM, 6) + pt(450, 90, VERM, 6)


def a05(k, R):  # Isolation Forest: um ponto âmbar isolado por poucos cortes, longe do bando
    s = placa(k, 70, 50, 420, 260, 1)
    s += "".join(pt(R.uniform(140, 300), R.uniform(150, 280), INDC, 5) for _ in range(34))
    s += f'<path d="M360 60 V306 M360 140 H486" stroke="{VERM}" stroke-width="3" stroke-dasharray="7 5"/>'
    return s + pt(424, 100, AMB, 9)


def a06(k, R):  # pandas: a planilha suja, com células riscadas e um lápis
    s = placa(k, 90, 50, 380, 270, -1)
    s += "".join(f'<path d="M110 {80 + i*36} H450" stroke="{INDC}" stroke-width="1.4"/>' for i in range(7))
    s += "".join(f'<path d="M{110 + j*85} 70 V300" stroke="{INDC}" stroke-width="1.4"/>' for j in range(5))
    for x, y in [(195, 116), (280, 188), (365, 224), (195, 260)]:
        s += f'<path d="M{x+8} {y+6} l66 24 M{x+74} {y+6} l-66 24" stroke="{VERM}" stroke-width="3"/>'
    s += f'<rect x="280" y="80" width="85" height="36" fill="{AMB}" opacity=".45"/>'
    return s + grupo(k, f'<path d="M420 330 L500 250 L512 262 L432 342 L414 346Z" fill="{AMB}"/><path d="M500 250 L512 262 L520 254 L508 242Z" fill="{VERM}"/>')


def a07(k, R):  # descida do gradiente: o vale e a bolinha descendo em passos
    s = placa(k, 70, 50, 420, 260, 1.2)
    s += f'<path d="M110 90 Q280 400 450 90" stroke="{TINTA}" stroke-width="3" fill="none"/>'
    ps = [(130, 128), (180, 205), (225, 240), (258, 252), (276, 255)]
    s += "".join(f'<path d="M{a[0]} {a[1]} Q{(a[0]+b[0])/2} {min(a[1], b[1]) - 24} {b[0]} {b[1]}" stroke="{AMBE}" stroke-width="2" fill="none" stroke-dasharray="5 4"/>' for a, b in zip(ps, ps[1:]))
    return s + "".join(pt(x, y - 9, AMB if i == len(ps) - 1 else CREME, 8) for i, (x, y) in enumerate(ps))


def a08(k, R):  # o pipeline que vaza: cano com emendas e a gota caindo
    s = grupo(k, f'<path d="M40 150 L330 150 L330 120 L380 120 L380 300 L340 300 L340 190 L40 190Z" fill="#7d8597"/>')
    s += "".join(grupo(k, f'<path d="M{x} 140 L{x+18} 140 L{x+18} 200 L{x} 200Z" fill="#5f6678"/>') for x in (120, 230))
    s += grupo(k, f'<path d="M110 190 L124 190 L124 340 L110 340Z M352 300 L368 300 L368 340 L352 340Z" fill="{MADE}"/>')
    s += "".join(peca(k, f"M{x} {y} C{x-8} {y+14} {x-8} {y+22} {x} {y+24} C{x+8} {y+22} {x+8} {y+14} {x} {y}Z", AZUL) for x, y in [(244, 206), (244, 246), (250, 290)])
    return s + f'<ellipse cx="250" cy="328" rx="34" ry="7" fill="{AZUL}" opacity=".6"/>' + hachura(k, "M40 176 L330 176 L330 190 L40 190Z")


def a09(k, R):  # calibração: a diagonal e os pontos que se afastam dela
    s = placa(k, 90, 50, 380, 270, -1.2)
    s += f'<path d="M130 290 H440 M130 290 V80" stroke="{TINTA}" stroke-width="2.4"/><path d="M130 290 L430 90" stroke="{INDC}" stroke-width="2.4" stroke-dasharray="8 6"/>'
    ps = [(160, 282), (200, 270), (240, 246), (280, 206), (320, 150), (360, 124), (400, 104)]
    s += f'<path d="M{" L".join(f"{x} {y}" for x, y in ps)}" stroke="{AMBE}" stroke-width="3" fill="none"/>'
    return s + "".join(pt(x, y, AMB, 6) for x, y in ps)


def a10(k, R):  # comparação pareada: pares de barras ligados, dobra por dobra
    s = placa(k, 80, 50, 400, 270, 1)
    for i in range(5):
        x, a, b = 120 + i * 70, R.uniform(120, 170), R.uniform(10, 30)
        s += f'<rect x="{x}" y="{290 - a:.0f}" width="22" height="{a:.0f}" fill="{INDC}"/><rect x="{x+26}" y="{290 - a - b:.0f}" width="22" height="{a + b:.0f}" fill="{AMB}"/>'
        s += f'<path d="M{x+11} {286 - a:.0f} L{x+37} {286 - a - b:.0f}" stroke="{TINTA}" stroke-width="2"/>'
    return s + f'<path d="M110 290 H460" stroke="{TINTA}" stroke-width="2.4"/>'


def a11(k, R):  # lags: a onda das visitas e as cópias atrasadas por trás
    s = placa(k, 70, 60, 420, 250, -1)
    for d, cor, op in [(56, INDC, .5), (28, INDC, .75), (0, AMBE, 1)]:
        pts = " L".join(f"{100 + i*6 + d} {190 - 60 * math.sin(i / 6.5) - 18 * math.sin(i / 2.1):.0f}" for i in range(56) if 100 + i * 6 + d < 470)
        s += f'<path d="M{pts}" stroke="{cor}" stroke-width="3" fill="none" opacity="{op}"/>'
    return s + f'<path d="M100 300 H470" stroke="{TINTA}" stroke-width="2"/>' + "".join(f'<path d="M{100 + i*52} 300 v8" stroke="{TINTA}" stroke-width="2"/>' for i in range(8))


def a12(k, R):  # produção: o modelo guardado no pote, pronto para viajar, e o medidor do PSI
    s = grupo(k, f'<path d="M150 130 L290 130 L300 150 L300 320 C300 332 290 336 280 336 L160 336 C150 336 140 332 140 320 L140 150Z" fill="{AZUL}" fill-opacity=".7"/>')
    s += grupo(k, f'<path d="M144 106 L296 106 L296 132 L144 132Z" fill="{AMBE}"/>')
    s += arvore(k, 220, 320, 120, VERDE)
    s += grupo(k, f'<path d="M414 190 L426 190 L428 340 L412 340Z" fill="{MADE}"/>') + grupo(k, f'<path d="M340 190 a80 80 0 0 1 160 0 Z" fill="{CREME}"/>')
    s += "".join(f'<path d="M{420 + 66*math.cos(a):.0f} {190 - 66*math.sin(a):.0f} L{420 + 76*math.cos(a):.0f} {190 - 76*math.sin(a):.0f}" stroke="{TINTA}" stroke-width="2"/>' for a in [i * math.pi / 8 for i in range(9)])
    s += f'<path d="M362 190 a58 58 0 0 1 18 -42" stroke="{VERDE}" stroke-width="8" fill="none"/><path d="M460 148 a58 58 0 0 1 18 42" stroke="{VERM}" stroke-width="8" fill="none"/>'
    return s + f'<path d="M420 190 L460 140" stroke="{TINTA}" stroke-width="4" stroke-linecap="round"/><circle cx="420" cy="190" r="7" fill="{TINTA}"/>'


def a13(k, R):  # projeto aberto: o caderno de campo aberto, com a bandeira na ponta da passarela
    s = grupo(k, f'<path d="M90 120 L270 104 L280 316 L100 330Z" fill="{CREME}"/><path d="M280 104 L460 118 L452 330 L280 316Z" fill="#f6efdf"/>')
    s += "".join(f'<path d="M{120} {150 + i*30} L{250} {140 + i*30}" stroke="{INDC}" stroke-width="1.6"/>' for i in range(6))
    s += "".join(f'<path d="M300 {148 + i*36} l10 10 l18 -20" stroke="{VERDE}" stroke-width="4" fill="none"/><path d="M340 {150 + i*36} H430" stroke="{INDC}" stroke-width="1.6"/>' for i in range(4))
    s += grupo(k, f'<path d="M478 100 L484 100 L486 330 L480 330Z" fill="{MADE}"/><path d="M484 104 L540 120 L484 140Z" fill="{AMB}"/>')
    return s


CENAS = [a01, a02, a03, a04, a05, a06, a07, a08, a09, a10, a11, a12, a13]


def svg(n):
    k = f"e{n:02d}"
    corpo = fundo(k, random.Random(100 + n)) + CENAS[n - 1](k, random.Random(n))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{defs(k, .7)}{corpo}</svg>'
