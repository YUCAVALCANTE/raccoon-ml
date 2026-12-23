"""Cena: o laboratório da estação Mosaic, à noite. Pela janela, a mata e o mastro com anemômetro (os registros
ambientais). Na parede, uma prancha de espécimes: achados alfinetados como pontos de um gráfico de dispersão,
e um papel vegetal âmbar por cima marca a região da classe B (fronteira de decisão). Na bancada, o mão-pelada
separa achados em bandejas etiquetadas; a gambá examina a bandeja da dúvida; o morcego dorme na viga."""
import random
from papel import *
from bichos import raccoon, gamba, morcego

def cena(k="c", W=1440, H=860, bichos=True):
    R = random.Random(4)
    s = f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Laboratório da estação Mosaic à noite">{defs(k)}'
    s += (f'<radialGradient id="luz{k}" cx=".5" cy="0" r="1"><stop offset="0" stop-color="{AMB}" stop-opacity=".5"/>'
          f'<stop offset="1" stop-color="{AMB}" stop-opacity="0"/></radialGradient>'
          f'<radialGradient id="halo{k}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{AMB}" stop-opacity=".35"/>'
          f'<stop offset="1" stop-color="{AMB}" stop-opacity="0"/></radialGradient>')
    # parede de papel tingido + rodapé de madeira
    s += f'<rect width="{W}" height="{H}" fill="{IND}" filter="url(#t{k})"/>'
    s += f'<circle cx="760" cy="200" r="520" fill="url(#halo{k})"/>'
    # viga do teto
    s += grupo(k, f'<path d="M-20 0 L1460 0 L1460 46 L-20 52Z" fill="#3b2c2a"/>')
    # janela com a noite lá fora
    s += grupo(k, f'<path d="M70 96 L440 90 L444 450 L74 456Z" fill="#6b4a30"/>')
    s += f'<path d="M92 114 L422 110 L424 432 L94 436Z" fill="{ESC}"/>'
    s += f'<clipPath id="jan{k}"><path d="M92 114 L422 110 L424 432 L94 436Z"/></clipPath><g clip-path="url(#jan{k})">'
    for i in range(16):
        x, y = R.randint(100, 410), R.randint(120, 300)
        s += f'<circle cx="{x}" cy="{y}" r="{R.uniform(1.2, 2.6):.1f}" fill="{CREME}" opacity="{R.uniform(.5, .9):.2f}"/>'
    s += peca(k, "M330 140 a36 36 0 1 0 0.1 0Z", CREME)
    s += peca(k, "M60 360 C140 320 220 350 300 318 C360 296 420 320 460 310 L460 460 L60 460Z", "#232c66")
    mata = "M60 420 L60 330 " + " ".join(f"Q{x - 9} {y - 26} {x} {y - 34} Q{x + 9} {y - 26} {x + 16} {y}" for x, y in
            [(78, 330), (102, 318), (126, 334), (150, 310), (176, 326), (200, 300), (228, 320), (254, 306), (282, 330), (306, 314), (332, 326), (358, 300), (386, 322), (412, 312), (440, 330)]) + " L460 420Z"
    s += grupo(k, f'<path d="{mata}" fill="#0f1436"/>', "m")
    s += peca(k, "M60 400 C160 372 260 396 340 374 C400 360 440 370 460 366 L460 460 L60 460Z", "#141a44")
    s += '</g>'
    s += grupo(k, f'<path d="M256 110 L262 110 L264 434 L258 434Z M92 270 L424 266 L424 274 L92 278Z" fill="#6b4a30"/>')
    s += grupo(k, f'<path d="M60 452 L456 446 L460 472 L56 478Z" fill="#8a6440"/>')
    s += etiqueta(k, 100, 486, 200, 30, "ESTAÇÃO MOSAIC · REG. 015", -1, 11)
    # lampião pendurado
    s += f'<path d="M760 46 L760 120" stroke="{TINTA}" stroke-width="3"/>'
    s += f'<path d="M760 150 L520 640 L1000 640Z" fill="url(#luz{k})" opacity=".6"/>'
    s += grupo(k, f'<path d="M728 120 L792 120 L804 152 L716 152Z" fill="#3b2c2a"/><path d="M736 152 C736 174 784 174 784 152Z" fill="{AMB}"/>')
    # prancha de espécimes na parede
    s += grupo(k, f'<path d="M930 110 L1380 102 L1386 520 L936 528Z" fill="{CREME}"/>')
    s += f'<path d="M972 488 H1346 M972 488 V136" stroke="{TINTA}" stroke-width="2.2" opacity=".75"/>'
    s += "".join(f'<path d="M{972 + i*37} 488 v8" stroke="{TINTA}" stroke-width="2" opacity=".75"/>' for i in range(11))
    s += "".join(f'<path d="M972 {488 - i*35} h-8" stroke="{TINTA}" stroke-width="2" opacity=".75"/>' for i in range(11))
    s += grupo(k, f'<path d="M1150 130 C1170 220 1160 300 1196 360 C1218 400 1200 450 1190 488 L1348 488 L1350 128Z" fill="{AMB}" fill-opacity=".38"/>', "v")
    s += f'<path d="M1150 130 C1170 220 1160 300 1196 360 C1218 400 1200 450 1190 488" stroke="{AMBE}" stroke-width="3" fill="none" stroke-dasharray="9 5"/>'
    def vieira(x, y, cor):
        d = f"M{x+16} {y+6} L{x+2} {y-10} C{x+4} {y-22} {x+28} {y-22} {x+30} {y-10} Z"
        r = "".join(f'<path d="M{x+16} {y+6} L{x+4 + i*6.5:.1f} {y-17 + abs(i-2)*2.5:.1f}" stroke="#a88f78" stroke-width="1.2"/>' for i in range(5))
        return peca(k, d, cor) + r + f'<path d="M{x+11} {y+6} h10 v-4 h-10Z" fill="{cor}"/>'
    folha = "M{x} {y} c10 -14 28 -14 34 0 c-6 12 -24 14 -34 0Z"
    concha = "M{x} {y} C{x} {y} {x} -20 0 0 Z"
    for x, y in [(1000, 200), (1040, 260), (1010, 330), (1080, 190), (1100, 300), (1060, 400), (1120, 240), (1000, 430), (1110, 440)]:
        s += peca(k, folha.format(x=x - 17, y=y), R.choice(["#6f8f4e", "#5d7a42", "#7f9c58"])) + alfinete(x, y - 4, "#d94f3d", 10)
    for x, y in [(1230, 200), (1280, 270), (1210, 320), (1300, 380), (1320, 180), (1250, 440), (1310, 450), (1270, 330)]:
        s += vieira(x - 16, y, R.choice([CREME, "#e7cdb4", "#f3dcc4"])) + alfinete(x + 14, y + 4, IND, 9)
    s += etiqueta(k, 1040, 64, 230, 28, "PRANCHA 1 · FOLHA × CONCHA", 1, 10)
    s += alfinete(940, 116, AMB) + alfinete(1376, 108, AMB) + alfinete(1380, 512, AMB) + alfinete(942, 520, AMB)
    s += f'<g transform="translate(540 38) scale(.82)">{morcego(k, galho=False, dorme=True)}</g>'
    # bancada: tampo claro e frente escura (diferente do chão)
    s += grupo(k, f'<path d="M-20 612 L1460 600 L1460 652 L-20 664Z" fill="#c9a06a"/>'
                  f'<path d="M-20 664 L1460 652 L1460 880 L-20 880Z" fill="#5a3c28"/>')
    s += f'<path d="M-20 664 L1460 652" stroke="#e6c48e" stroke-width="2" opacity=".7"/>'
    for x in (120, 520, 920):
        for j in range(5):
            s += f'<rect x="{x + 30 + j*50}" y="{712 - (j % 3)*6}" width="40" height="34" fill="{CREME}" filter="url(#m{k})" transform="rotate({(j-2)*3} {x+50+j*50} 740)"/>'
        s += grupo(k, f'<path d="M{x} 730 L{x+300} 728 L{x+300} 840 L{x} 842Z" fill="#4a3020"/>', "m")
        s += grupo(k, f'<path d="M{x+110} 800 L{x+190} 800 L{x+190} 810 L{x+110} 810Z" fill="{AMBE}"/>', "m")
    s += etiqueta(k, 220, 750, 100, 26, "GAVETA 01", 0, 10) + etiqueta(k, 620, 750, 100, 26, "GAVETA 02", 0, 10) + etiqueta(k, 1020, 750, 100, 26, "GAVETA 03", 0, 10)
    # frasco de amostras e lupa na ponta da bancada
    s += grupo(k, f'<path d="M1300 560 L1350 560 L1352 612 C1352 620 1298 620 1298 612Z" fill="#9fb3d9" fill-opacity=".55"/>'
                  f'<path d="M1296 548 L1354 548 L1354 562 L1296 562Z" fill="{AMBE}"/>', "v")
    s += peca(k, "M1312 600 c4 -14 22 -14 26 0 c-6 6 -20 6 -26 0Z", "#6f8f4e")
    s += etiqueta(k, 1306, 572, 40, 18, "nº 7", 0, 9)
    # prancha de gravura antiga presa na parede: Fig. 1, folha com nervuras em hachura
    s += grupo(k, f'<path d="M470 250 L640 246 L644 420 L472 424Z" fill="#ece0c4"/>', "m")
    s += f'<path d="M520 390 C500 340 520 290 560 270 C600 290 616 340 596 390 C580 400 536 400 520 390Z" fill="url(#h{k})" stroke="{TINTA}" stroke-width="1.6"/>'
    s += f'<path d="M558 398 L558 276 M558 360 L530 330 M558 340 L588 312 M558 320 L532 296 M558 380 L590 352" stroke="{TINTA}" stroke-width="1.2" fill="none"/>'
    s += f'<text x="556" y="414" text-anchor="middle" font-family="DejaVu Serif, Georgia, serif" font-style="italic" font-size="12" fill="{TINTA}">Fig. 1 — folha</text>'
    s += alfinete(480, 256, "#d94f3d") + alfinete(636, 252, "#d94f3d")
    s += carimbo(1180, 440, "MOSAIC · CLASSIFICADO", 40, -14)
    s += fita(936, 112, 64, 18, -34) + fita(1382, 104, 64, 18, 30)
    # bandejas
    def bandeja(x, y, rot, itens):
        t = grupo(k, f'<path d="M{x} {y} L{x+180} {y-4} L{x+172} {y+40} L{x+8} {y+44}Z" fill="#26307a"/>'
                     f'<path d="M{x} {y} L{x+180} {y-4} L{x+180} {y+4} L{x} {y+8}Z" fill="#46529a"/>')
        t += itens + etiqueta(k, x + 46, y + 50, 90, 26, rot, -2, 12)
        return t
    folhas = "".join(peca(k, folha.format(x=x, y=y), c) for x, y, c in [(270, 626, "#6f8f4e"), (306, 632, "#7f9c58"), (346, 624, "#5d7a42")])
    conchas = "".join(vieira(x, y, c) for x, y, c in [(850, 622, CREME), (888, 630, "#e7cdb4"), (924, 620, CREME)])
    duvida = peca(k, folha.format(x=1262, y=618), "#6f8f4e") + vieira(1306, 622, "#e7cdb4")
    s += bandeja(250, 612, "FOLHA", folhas) + bandeja(830, 606, "CONCHA", conchas) + bandeja(1240, 600, "?", duvida)
    s += f'<g transform="translate(1040 488) scale(.6)">{gamba(k)}</g>'
    if bichos: s += f'<g class="raccoon" transform="translate(560 394) scale(1.0)">{raccoon(k)}</g>'
    s += etiqueta(k, 500, 676, 280, 34, "Procyon cancrivorus · nº 015", -1, 12) + alfinete(508, 680, "#d94f3d")
    s += '</svg>'
    return s
