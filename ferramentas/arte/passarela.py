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
    raiz = ""
    x = x0 + 10
    while x < x1 - 20:
        t = base - alto * .38
        w = R.uniform(22, 46)
        raiz += f"M{x:.0f} {base+4} Q{x + w*.2:.0f} {t:.0f} {x + w/2:.0f} {t + 6:.0f} Q{x + w*.8:.0f} {t:.0f} {x + w:.0f} {base+4} "
        x += w * R.uniform(.55, .9)
    s += f'<path d="{raiz}" stroke="{cor}" stroke-width="5" fill="none" stroke-linecap="round"/>'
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
    for x in lamps:  # lampião em cima do poste
        t = yy(x) - 4
        s += f'<circle cx="{x}" cy="{t-22}" r="70" fill="url(#lz{k})"/>'
        s += f'<path d="M{x} {t} V{t-12}" stroke="{TINTA}" stroke-width="3"/>'
        s += grupo(k, f'<path d="M{x-13} {t-12} L{x+13} {t-12} L{x+17} {t-26} L{x-17} {t-26}Z" fill="#3b2c2a"/>'
                      f'<path d="M{x-10} {t-26} C{x-10} {t-42} {x+10} {t-42} {x+10} {t-26}Z" fill="{AMB}"/>'
                      f'<path d="M{x-14} {t-42} L{x+14} {t-42} L{x+8} {t-48} L{x-8} {t-48}Z" fill="#3b2c2a"/>')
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
    """Caranguejo-uçá numa raiz, de frente: carapaça larga, olhos em pedúnculo, quelas grandes e pernas peludas."""
    def P(d):
        return d
    pernas = ""
    for lado in (-1, 1):
        for i in range(3):
            a = x + lado * (18 + i * 5) * e
            pernas += f'<path d="M{x + lado*14*e:.0f} {y + (2 + i*4)*e:.0f} Q{a + lado*10*e:.0f} {y - (2 - i*3)*e:.0f} {a + lado*16*e:.0f} {y + (16 + i*2)*e:.0f}" stroke="{UCAE}" stroke-width="{3.2*e:.1f}" fill="none" stroke-linecap="round"/>'
    corpo = f'<path d="M{x-22*e:.0f} {y+2*e:.0f} C{x-24*e:.0f} {y-14*e:.0f} {x+24*e:.0f} {y-14*e:.0f} {x+22*e:.0f} {y+2*e:.0f} C{x+18*e:.0f} {y+12*e:.0f} {x-18*e:.0f} {y+12*e:.0f} {x-22*e:.0f} {y+2*e:.0f}Z" fill="{UCA}"/>'
    quelas = "".join(f'<path d="M{x + l*16*e:.0f} {y+2*e:.0f} Q{x + l*30*e:.0f} {y-6*e:.0f} {x + l*30*e:.0f} {y-16*e:.0f} C{x + l*38*e:.0f} {y-20*e:.0f} {x + l*40*e:.0f} {y-6*e:.0f} {x + l*32*e:.0f} {y-2*e:.0f}Z" fill="{UCA}"/>' for l in (-1, 1))
    olhos = "".join(f'<path d="M{x + l*6*e:.0f} {y-10*e:.0f} V{y-17*e:.0f}" stroke="{UCAE}" stroke-width="{2.4*e:.1f}"/><circle cx="{x + l*6*e:.0f}" cy="{y-18*e:.0f}" r="{2.6*e:.1f}" fill="{TINTA}"/>' for l in (-1, 1))
    return pernas + grupo(k, corpo + quelas) + olhos + f'<path d="M{x-12*e:.0f} {y-4*e:.0f} Q{x} {y-9*e:.0f} {x+12*e:.0f} {y-4*e:.0f}" stroke="{CREME}" stroke-width="1.2" opacity=".45" fill="none"/>'


def banco(k, x0, x1, y, R):
    """Banco de lama na maré baixa, com raízes-escora de perto e pneumatóforos espetados."""
    s = grupo(k, f'<path d="M{x0} {y+8} C{x0+40} {y-18} {x1-60} {y-22} {x1} {y+6} C{x1-30} {y+18} {x0+30} {y+20} {x0} {y+8}Z" fill="#3a2f3a"/>', "m")
    s += f'<path d="M{x0+30} {y-4} C{x0+90} {y-14} {x1-90} {y-16} {x1-30} {y-4}" stroke="#5a4a50" stroke-width="2" fill="none" opacity=".7"/>'
    for i in range(9):
        x = x0 + 20 + i * (x1 - x0 - 40) / 8 + R.uniform(-6, 6)
        s += f'<path d="M{x:.0f} {y - 6} l{R.uniform(-2, 2):.1f} -{R.uniform(10, 18):.0f}" stroke="{MATAE}" stroke-width="3" stroke-linecap="round"/>'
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
    s += agua(k, W, 372, H, R, [(820, 80), (1080, 80), (1340, 80)], 430)
    s += passarela(k, 520, W + 20, 420, R, [560, 690, 820, 950, 1080, 1210, 1340], [(625, 6), (755, -5), (885, 4), (1015, -6), (1145, 5), (1275, -4), (1405, 6)], [820, 1080, 1340])
    s += banco(k, 380, 560, 384, R)
    s += caranguejo(k, 470, 372, 1.15)
    s += vagalumes(R, 520, 1400, 180, 330, 14)
    return s + '</svg>'


def celular():
    W, H, k = 720, 640, "pm"
    R = random.Random(16)
    s = f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid slice">{defs(k)}'
    s += ceu(k, W, H, (600, 96, 42), R, 34, .6)
    s += mangue(k, -20, W + 20, 500, 140, R, MATAE)
    s += mangue(k, 260, W + 20, 516, 110, random.Random(5), MATA)
    s += agua(k, W, 508, H, R, [(380, 64), (620, 64)], 570)
    s += passarela(k, 120, W + 20, 560, R, [150, 260, 380, 500, 620], [(205, 6), (320, -5), (440, 4), (560, -6), (680, 5)], [380, 620])
    s += banco(k, -20, 150, 516, R)
    s += caranguejo(k, 66, 504, 1.0)
    s += vagalumes(R, 200, 700, 330, 460, 9)
    return s + '</svg>'


if __name__ == "__main__":
    pasta = Path(__file__).resolve().parent.parent.parent / "img" / "passarela"
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "noite-d.svg").write_text(desktop() + "\n", encoding="utf-8")
    (pasta / "noite-m.svg").write_text(celular() + "\n", encoding="utf-8")
    print("img/passarela gravada")
