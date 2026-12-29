"""A Passarela do Mangue, o nível avançado, à noite e em recorte de papel: céu índigo com lua de papel creme, a mata de
mangue com raízes em arco, a água com os reflexos âmbar e a passarela de madeira atravessando a cena sobre estacas. Nos
postes, lampiões; no corrimão, etiquetas de espécime penduradas por um cordão (as missões). Um caranguejo-uçá numa raiz.
O lado esquerdo do desktop e o alto do celular ficam calmos, porque o título da página fica por cima."""
import random
from pathlib import Path

from papel import AMB, AMBE, CREME, ESC, IND, INDC, KRAFT, TINTA, alfinete, defs, grupo, hachura, peca

MAD, MADE, MADC = "#c9a06a", "#5a3c28", "#e6c48e"
MATA, MATAE = "#141a44", "#0d1233"
UCA, UCAE = "#6a7ec2", "#8b7fc4"   # caranguejo-uçá: carapaça azulada, pernas arroxeadas


def ceu(k, W, H, lua, R, n=40, ate=.55):
    s = (f'<linearGradient id="ceu{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121842"/><stop offset=".7" stop-color="{ESC}"/>'
         f'<stop offset="1" stop-color="{IND}"/></linearGradient>'
         f'<radialGradient id="hl{k}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{CREME}" stop-opacity=".28"/><stop offset="1" stop-color="{CREME}" stop-opacity="0"/></radialGradient>'
         f'<radialGradient id="lz{k}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{AMB}" stop-opacity=".55"/><stop offset="1" stop-color="{AMB}" stop-opacity="0"/></radialGradient>')
    s += f'<rect width="{W}" height="{H}" fill="url(#ceu{k})"/><rect width="{W}" height="{H}" fill="{IND}" opacity=".25" filter="url(#t{k})"/>'
    for _ in range(n):
        x, y = R.uniform(0, W), R.uniform(10, H * ate)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.uniform(1, 2.3):.1f}" fill="{CREME}" opacity="{R.uniform(.35, .85):.2f}"/>'
    x, y, r = lua
    s += f'<circle cx="{x}" cy="{y}" r="{r*3.2:.0f}" fill="url(#hl{k})"/>'
    s += peca(k, f"M{x} {y-r} a{r} {r} 0 1 0 .1 0Z", CREME)
    # crateras de papel mais escuro, tortas
    for dx, dy, rr in [(-.3, -.2, .18), (.25, .15, .13), (-.05, .35, .1)]:
        s += f'<circle cx="{x+dx*r:.0f}" cy="{y+dy*r:.0f}" r="{rr*r:.1f}" fill="#d8cdb5" opacity=".8"/>'
    return s


def mangue(k, x0, x1, base, alto, R, cor=MATA):
    """Copa recortada em bolotas e, embaixo, as raízes-escora em arco que entram na água."""
    pts = []
    x = x0
    while x < x1:
        w = R.uniform(40, 80)
        pts.append(f"Q{x + w/2:.0f} {base - alto - R.uniform(0, 40):.0f} {x + w:.0f} {base - alto + R.uniform(10, 30):.0f}")
        x += w
    copa = f"M{x0} {base - alto + 30} " + " ".join(pts) + f" L{x1} {base - alto*.35:.0f} L{x0} {base - alto*.35:.0f}Z"
    s = grupo(k, f'<path d="{copa}" fill="{cor}"/>', "m")
    x = x0 + R.uniform(20, 60)
    t = base - alto * .38
    while x < x1:  # um tronco curto e as escoras saindo dele em arco até a água
        s += f'<path d="M{x:.0f} {t:.0f} L{x:.0f} {t + (base - t) * .35:.0f}" stroke="{cor}" stroke-width="7"/>'
        o = t + (base - t) * .3
        for dx in (-46, -26, 22, 44):
            s += f'<path d="M{x:.0f} {o:.0f} Q{x + dx*.4:.0f} {o - 10:.0f} {x + dx:.0f} {base + 4}" stroke="{cor}" stroke-width="3.6" fill="none" stroke-linecap="round"/>'
        x += R.uniform(90, 130)
    return s


def agua(k, W, y, H, R, reflexos, deck=None):
    s = grupo(k, f'<path d="M-10 {y} C{W*.3:.0f} {y-6} {W*.6:.0f} {y+6} {W+10} {y-2} L{W+10} {H+10} L-10 {H+10}Z" fill="#232c66"/>', "m")
    for _ in range(int(W / 50)):
        x, yy = R.uniform(0, W), R.uniform(y + 10, H - 6)
        s += f'<path d="M{x:.0f} {yy:.0f} h{R.uniform(18, 60):.0f}" stroke="{INDC}" stroke-width="2" opacity=".45" stroke-linecap="round"/>'
    for x, w in reflexos:  # o lampião brilha na água em tiras âmbar
        for i in range(5):
            yy = (deck or y) + 24 + i * 12
            if yy > H - 4:
                break
            s += f'<path d="M{x - w/2 + R.uniform(-6, 6):.0f} {yy} h{w * (1 - i*.15):.0f}" stroke="{AMB}" stroke-width="3" opacity="{.6 - i*.1:.2f}" stroke-linecap="round"/>'
    return s


def passarela(k, x0, x1, y, R, postes, tags, lamps):
    """Deck visto de lado: tábua grossa, corrimão, estacas até a água. Etiquetas penduradas no corrimão."""
    s = ""
    alto = 62  # corrimão acima do deck
    for x in postes:  # estacas
        s += grupo(k, f'<path d="M{x-6} {y} L{x+6} {y} L{x+5} {y+70} L{x-5} {y+72}Z" fill="{MADE}"/>')
    s += grupo(k, f'<path d="M{x0} {y-4} L{x1} {y-10} L{x1} {y+12} L{x0} {y+16}Z" fill="{MAD}"/>')
    s += f'<path d="M{x0} {y-4} L{x1} {y-10}" stroke="{MADC}" stroke-width="2" opacity=".8"/>'
    s += hachura(k, f"M{x0} {y+8} L{x1} {y+2} L{x1} {y+12} L{x0} {y+16}Z")
    for i in range(int((x1 - x0) / 34)):  # topo das tábuas
        xx = x0 + 14 + i * 34
        s += f'<path d="M{xx} {y-3 - (xx-x0)/(x1-x0)*6:.1f} v14" stroke="{MADE}" stroke-width="1.2" opacity=".55"/>'
    yy = lambda x: y - alto - (x - x0) / (x1 - x0) * 6
    for x in postes:  # postes do corrimão
        s += grupo(k, f'<path d="M{x-5} {yy(x)-4:.0f} L{x+5} {yy(x)-4:.0f} L{x+5} {y-4} L{x-5} {y-4}Z" fill="{MAD}"/>')
    s += grupo(k, f'<path d="M{x0} {yy(x0)-2:.0f} L{x1} {yy(x1)-2:.0f} L{x1} {yy(x1)+8:.0f} L{x0} {yy(x0)+8:.0f}Z" fill="{MAD}"/>')
    s += f'<path d="M{x0} {yy(x0)+20:.0f} L{x1} {yy(x1)+20:.0f}" stroke="{MADE}" stroke-width="4"/>'
    for x in lamps:  # lampião pendurado num braço de ferro preso ao poste
        t = yy(x) - 4
        bx = x + 26
        s += f'<circle cx="{bx}" cy="{t-6}" r="74" fill="url(#lz{k})"/>'
        s += f'<path d="M{x+4} {t-2} V{t-58} H{bx+4}" stroke="{TINTA}" stroke-width="3.4" fill="none"/><path d="M{x+4} {t-24} L{x+24} {t-56}" stroke="{TINTA}" stroke-width="2.2"/>'
        s += f'<path d="M{bx} {t-58} v8" stroke="{TINTA}" stroke-width="2"/>'
        s += grupo(k, f'<path d="M{bx-11} {t-50} L{bx+11} {t-50} L{bx+15} {t-42} L{bx-15} {t-42}Z" fill="#3b2c2a"/>'
                      f'<path d="M{bx-12} {t-42} L{bx+12} {t-42} L{bx+12} {t-14} L{bx-12} {t-14}Z" fill="#3b2c2a"/>'
                      f'<path d="M{bx-8} {t-39} L{bx+8} {t-39} L{bx+8} {t-17} L{bx-8} {t-17}Z" fill="{AMB}"/>'
                      f'<path d="M{bx-14} {t-14} L{bx+14} {t-14} L{bx+11} {t-9} L{bx-11} {t-9}Z" fill="#3b2c2a"/>')
        s += f'<path d="M{bx} {t-35} C{bx+5} {t-28} {bx+4} {t-21} {bx} {t-20} C{bx-4} {t-21} {bx-5} {t-28} {bx} {t-35}Z" fill="#fff3c4"/>'
    for i, (x, ang) in enumerate(tags):  # etiquetas de espécime penduradas por cordão
        top = yy(x) + 8
        cx, cy = x + ang * .9, top + 34
        s += f'<path d="M{x} {top:.0f} Q{x + ang*.3:.1f} {top + 18:.0f} {cx:.1f} {cy:.0f}" stroke="{CREME}" stroke-width="1.4" fill="none" opacity=".85"/>'
        s += f'<g transform="translate({cx:.1f} {cy:.0f}) rotate({ang})">'
        s += grupo(k, f'<path d="M-15 0 L15 0 L17 44 L-17 46Z" fill="{CREME if i % 3 else KRAFT}"/>')
        s += f'<circle cx="0" cy="7" r="3" fill="{ESC}"/><path d="M-10 18 h20 M-10 25 h16 M-10 32 h18" stroke="{TINTA}" stroke-width="1.2" opacity=".55"/>'
        s += '</g>'
    return s


def caranguejo(k, x, y, e=1.0):
    """Caranguejo-uçá de frente: carapaça larga, quatro pernas de cada lado, quelas baixas na frente, olhos em pedúnculo
    curto. Sem linha na carapaça (para não virar boca)."""
    f = lambda v: f"{v:.1f}"
    s = ""
    for l in (-1, 1):
        for i in range(4):
            a0 = x + l * (14 + i * 3) * e
            jx, jy = x + l * (30 + i * 6) * e, y - (6 - i * 5) * e
            px, py = x + l * (36 + i * 8) * e, y + (10 + i * 3) * e
            s += f'<path d="M{f(a0)} {f(y + i*2.5*e)} L{f(jx)} {f(jy)} L{f(px)} {f(py)}" stroke="{UCAE}" stroke-width="{f(3.6*e)}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    corpo = f'<path d="M{f(x-24*e)} {f(y)} C{f(x-26*e)} {f(y-16*e)} {f(x+26*e)} {f(y-16*e)} {f(x+24*e)} {f(y)} C{f(x+20*e)} {f(y+11*e)} {f(x-20*e)} {f(y+11*e)} {f(x-24*e)} {f(y)}Z" fill="{UCA}"/>'
    quelas = ""
    for l in (-1, 1):  # quelas baixas, na frente da carapaça, apontando para a frente e para dentro
        bx = x + l * 18 * e
        quelas += f'<path d="M{f(bx)} {f(y+4*e)} Q{f(x + l*26*e)} {f(y+12*e)} {f(x + l*14*e)} {f(y+14*e)}" stroke="{UCA}" stroke-width="{f(5*e)}" fill="none" stroke-linecap="round"/>'
        quelas += f'<path d="M{f(x + l*16*e)} {f(y+10*e)} C{f(x + l*4*e)} {f(y+8*e)} {f(x + l*2*e)} {f(y+18*e)} {f(x + l*10*e)} {f(y+20*e)} C{f(x + l*18*e)} {f(y+21*e)} {f(x + l*22*e)} {f(y+14*e)} {f(x + l*16*e)} {f(y+10*e)}Z" fill="#b9a3d6"/>'
    olhos = "".join(f'<path d="M{f(x + l*9*e)} {f(y+6*e)} L{f(x + l*11*e)} {f(y+2*e)}" stroke="{UCAE}" stroke-width="{f(2*e)}"/><circle cx="{f(x + l*11.5*e)}" cy="{f(y+1.5*e)}" r="{f(2*e)}" fill="{TINTA}"/>' for l in (-1, 1))
    return s + grupo(k, corpo) + olhos + quelas + hachura(k, f"M{f(x-20*e)} {f(y+2*e)} C{f(x-10*e)} {f(y+9*e)} {f(x+10*e)} {f(y+9*e)} {f(x+20*e)} {f(y+2*e)}Z")


def banco(k, x0, x1, y, R):
    """Banco de lama na maré baixa, com raízes-escora de perto e pneumatóforos espetados."""
    s = grupo(k, f'<path d="M{x0} {y+8} C{x0+40} {y-18} {x1-60} {y-22} {x1} {y+6} C{x1-30} {y+18} {x0+30} {y+20} {x0} {y+8}Z" fill="#3a2f3a"/>', "m")
    s += f'<path d="M{x0+30} {y-4} C{x0+90} {y-14} {x1-90} {y-16} {x1-30} {y-4}" stroke="#5a4a50" stroke-width="2" fill="none" opacity=".7"/>'
    for i in range(9):
        x = x0 + 20 + i * (x1 - x0 - 40) / 8 + R.uniform(-6, 6)
        s += f'<path d="M{x:.0f} {y - 6} l{R.uniform(-2, 2):.1f} -{R.uniform(10, 18):.0f}" stroke="{MATAE}" stroke-width="3" stroke-linecap="round"/>'
    return s


def raizes(k, xs, topo, base):
    """Escoras de mangue de perto, entre as estacas da passarela, entrando na água."""
    s = ""
    for x in xs:
        for dx in (-50, -24, 26, 52):
            s += f'<path d="M{x} {topo} Q{x + dx*.3:.0f} {topo + 20} {x + dx} {base}" stroke="{MATAE}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return s


def vagalumes(R, x0, x1, y0, y1, n):
    return "".join(f'<circle cx="{R.uniform(x0, x1):.0f}" cy="{R.uniform(y0, y1):.0f}" r="{R.uniform(1.6, 2.8):.1f}" fill="#f6d27a" opacity="{R.uniform(.5, .95):.2f}"/>' for _ in range(n))


def desktop():
    W, H, k = 1440, 520, "pd"
    R = random.Random(15)
    s = f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid slice">{defs(k)}'
    s += ceu(k, W, H, (1210, 104, 52), R, 46, .5)
    s += mangue(k, -20, W + 20, 360, 150, R, MATAE)
    s += mangue(k, 560, W + 20, 380, 120, random.Random(3), MATA)
    s += agua(k, W, 372, H, R, [(846, 80), (1106, 80), (1366, 80)], 430)
    s += raizes(k, [760, 1000, 1250], 372, 470)
    s += passarela(k, 540, W + 20, 420, R, [560, 690, 820, 950, 1080, 1210, 1340], [(560 + 66 * i, (6, -5, 3, -6, 5, -3)[i % 6]) for i in range(1, 14)], [820, 1080, 1340])
    s += banco(k, 500, 700, 470, R)
    s += caranguejo(k, 610, 458, 1.15)
    s += vagalumes(R, 520, 1400, 180, 330, 14)
    return s + '</svg>'


def celular():
    W, H, k = 720, 640, "pm"
    R = random.Random(16)
    s = f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid slice">{defs(k)}'
    s += ceu(k, W, H, (520, 110, 42), R, 34, .6)
    s += mangue(k, -20, W + 20, 500, 140, R, MATAE)
    s += mangue(k, 260, W + 20, 516, 110, random.Random(5), MATA)
    s += agua(k, W, 508, H, R, [(466, 64), (686, 64)], 570)
    s += raizes(k, [400, 610], 508, 600)
    s += passarela(k, 190, W + 20, 560, R, [220, 330, 440, 550, 660], [(275, 6), (385, -5), (495, 4), (605, -6)], [440, 660])
    s += banco(k, 40, 210, 530, R)
    s += caranguejo(k, 120, 516, 1.0)
    s += vagalumes(R, 200, 700, 330, 460, 9)
    return s + '</svg>'


def lampiao_solto():
    """Poste com lampião para a tela da missão, sem filtros (fica no fundo da página)."""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 120" width="46" height="120">'
            f'<path d="M10 120 V30 H32" stroke="{TINTA}" stroke-width="3.4" fill="none"/><path d="M10 56 L28 32" stroke="{TINTA}" stroke-width="2.2"/>'
            f'<path d="M28 30 v8" stroke="{TINTA}" stroke-width="2"/><path d="M17 38 H39 L43 46 H13Z" fill="#3b2c2a"/><path d="M16 46 H40 V74 H16Z" fill="#3b2c2a"/>'
            f'<path d="M20 49 H36 V71 H20Z" fill="{AMB}"/><path d="M28 53 C33 60 32 67 28 68 C24 67 23 60 28 53Z" fill="#fff3c4"/><path d="M14 74 H42 L39 79 H17Z" fill="#3b2c2a"/></svg>')


if __name__ == "__main__":
    pasta = Path(__file__).resolve().parent.parent.parent / "img" / "passarela"
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "noite-d.svg").write_text(desktop() + "\n", encoding="utf-8")
    (pasta / "noite-m.svg").write_text(celular() + "\n", encoding="utf-8")
    (pasta / "lampiao.svg").write_text(lampiao_solto() + "\n", encoding="utf-8")
    from passarela_etiquetas import svg
    for n in range(1, 14):
        (pasta / f"a{n:02d}.svg").write_text(svg(n) + "\n", encoding="utf-8")
    print("img/passarela gravada")
