import re
"""Colagem científica do Raccoon.ml: papéis rasgados (tingidos de índigo, kraft, jornal cinza, creme),
papel vegetal translúcido, fita crepe, alfinetes de entomologia e etiquetas datilografadas.
Cada peça passa por um filtro que rasga a borda (com a fibra branca aparecendo), dá textura de fibra
e levanta a peça do fundo com uma sombra curta."""

ESC = "#1b2150"      # índigo escuro (cartão de fundo)
IND = "#2e3a80"      # índigo
INDC = "#6676bf"     # índigo desbotado
AMB = "#eaa43a"      # âmbar (luz do lampião, fita)
AMBE = "#b8681c"     # âmbar queimado
KRAFT = "#c49563"    # kraft
CREME = "#efe6d1"    # papel de etiqueta
CINZA = "#9894a2"    # papel jornal cinza
CINZAE = "#5f5b6c"   # jornal escuro
TINTA = "#17172a"    # tinta preta (máscara, olhos)


def defs(k, escala=1.0, ui=False):
    d = _defs(k, escala)
    r = re.search(r'<filter id="r' + k + r'".*?</filter>', d, re.S).group(0)
    u = r.replace(f'id="r{k}"', f'id="u{k}"').replace('-.8 0 0 0 .52', '-.5 0 0 0 .3')
    hach = (f'<pattern id="h{k}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">'
            f'<path d="M0 0 V5" stroke="#1a1626" stroke-width="1.1" opacity=".55"/></pattern>'
            f'<pattern id="x{k}" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(-30)">'
            f'<path d="M0 0 V5 M0 0 H5" stroke="#1a1626" stroke-width=".9" opacity=".5"/></pattern>')
    return d.replace('</defs>', u + hach + '</defs>')


def _defs(k, escala=1.0):
    """Filtros com sufixo k (cada SVG tem o seu, para não colidir ids na mesma página)."""
    s = escala
    return f'''<defs>
<filter id="r{k}" x="-10%" y="-10%" width="120%" height="130%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="{.02/s:.4f}" numOctaves="2" seed="7" result="t1"/>
 <feDisplacementMap in="SourceGraphic" in2="t1" scale="{2.2*s:.1f}" xChannelSelector="R" yChannelSelector="G" result="rasg"/>
 <feTurbulence type="fractalNoise" baseFrequency="{.7/s:.3f}" numOctaves="3" seed="11" result="t3"/>
 <feColorMatrix in="t3" type="matrix" values="0 0 0 0 .3  0 0 0 0 .28  0 0 0 0 .3  -.8 0 0 0 .52" result="graos"/>
 <feComposite in="graos" in2="rasg" operator="in" result="graos2"/>
 <feMerge result="peca"><feMergeNode in="rasg"/><feMergeNode in="graos2"/></feMerge>
 <feMorphology in="rasg" operator="erode" radius="{.8*s:.1f}" result="er"/>
 <feComposite in="rasg" in2="er" operator="out" result="corte"/>
 <feColorMatrix in="corte" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .35 0" result="corte2"/>
 <feOffset in="corte2" dx="{-.6*s:.1f}" dy="{-.6*s:.1f}" result="brilho"/>
 <feGaussianBlur in="rasg" stdDeviation="{3.2*s:.1f}" result="sb"/>
 <feOffset in="sb" dx="{3*s:.1f}" dy="{5*s:.1f}" result="so"/>
 <feFlood flood-color="#05061a" flood-opacity=".62"/>
 <feComposite in2="so" operator="in" result="sombra"/>
 <feMerge><feMergeNode in="sombra"/><feMergeNode in="peca"/><feMergeNode in="brilho"/></feMerge>
</filter>
<filter id="m{k}" x="-5%" y="-5%" width="110%" height="115%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="{.05/s:.4f}" numOctaves="3" seed="2" result="t1"/>
 <feDisplacementMap in="SourceGraphic" in2="t1" scale="{3*s:.1f}" xChannelSelector="R" yChannelSelector="G" result="rasg"/>
 <feTurbulence type="fractalNoise" baseFrequency="{.9/s:.3f}" numOctaves="2" seed="5" result="t3"/>
 <feColorMatrix in="t3" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  -.7 -.7 0 0 1" result="graos"/>
 <feComposite in="graos" in2="rasg" operator="in" result="g2"/>
 <feBlend in="g2" in2="rasg" mode="multiply"/>
</filter>
<filter id="v{k}" x="-5%" y="-5%" width="110%" height="115%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="{.03/s:.4f}" numOctaves="2" seed="9" result="t1"/>
 <feDisplacementMap in="SourceGraphic" in2="t1" scale="{5*s:.1f}" xChannelSelector="R" yChannelSelector="G" result="rasg"/>
 <feTurbulence type="fractalNoise" baseFrequency="{.02/s:.4f} {.2/s:.3f}" numOctaves="2" seed="4" result="t2"/>
 <feColorMatrix in="t2" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 .6 0 0 -.1" result="fib"/>
 <feComposite in="fib" in2="rasg" operator="in" result="fib2"/>
 <feMerge><feMergeNode in="rasg"/><feMergeNode in="fib2"/></feMerge>
</filter>
<filter id="t{k}" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="{.012/s:.4f}" numOctaves="4" seed="21" result="t"/>
 <feColorMatrix in="t" type="matrix" values="0 0 0 0 .07  0 0 0 0 .09  0 0 0 0 .22  1.1 0 0 0 -.45" result="manchas"/>
 <feComposite in="manchas" in2="SourceGraphic" operator="in" result="m2"/>
 <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="m2"/></feMerge>
</filter>
</defs>'''


def peca(k, d, cor, extra=""):
    """Uma peça de papel rasgado."""
    return f'<path d="{d}" fill="{cor}" filter="url(#r{k})" {extra}/>'


def grupo(k, inner, f="r", extra=""):
    return f'<g filter="url(#{f}{k})" {extra}>{inner}</g>'


def fita(x, y, w=46, h=16, ang=-12, cor=AMB, op=.82):
    """Fita crepe: retângulo translúcido com pontas serrilhadas."""
    pts = []
    n = 6
    for i in range(n + 1):
        pts.append(f"{-w/2 + (i % 2) * 2:.1f},{-h/2 + i * h / n:.1f}")
    for i in range(n + 1):
        pts.append(f"{w/2 - (i % 2) * 2:.1f},{h/2 - i * h / n:.1f}")
    return (f'<polygon points="{" ".join(pts)}" fill="{cor}" opacity="{op}" '
            f'transform="translate({x} {y}) rotate({ang})"/>')


def alfinete(x, y, cor=AMB, comp=16):
    """Alfinete de entomologia: cabeça redonda com brilho e haste com sombra."""
    return (f'<g transform="translate({x} {y})"><path d="M0 0 L{comp*.35:.1f} {comp:.1f}" stroke="#0b0d24" stroke-opacity=".45" stroke-width="2"/>'
            f'<path d="M0 0 L{comp*.22:.1f} {comp*.75:.1f}" stroke="#d9d6cf" stroke-width="1.3"/>'
            f'<circle r="4.6" fill="{cor}"/><circle cx="-1.5" cy="-1.6" r="1.5" fill="#fff" opacity=".8"/></g>')


def etiqueta(k, x, y, w, h, texto="", ang=0, tam=11, cor=CREME, tinta=TINTA):
    """Etiqueta de espécime datilografada, com filete e borda rasgada."""
    texto = texto.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = (f'<text x="{w/2}" y="{h/2 + tam*.36:.1f}" text-anchor="middle" font-family="IBM Plex Mono, Courier, monospace" '
         f'font-size="{tam}" fill="{tinta}" letter-spacing=".04em">{texto}</text>') if texto else ""
    return (f'<g transform="translate({x} {y}) rotate({ang})">'
            f'<rect width="{w}" height="{h}" fill="{cor}" filter="url(#m{k})"/>'
            f'<rect x="3" y="3" width="{w-6}" height="{h-6}" fill="none" stroke="{tinta}" stroke-width=".8" opacity=".55"/>{t}</g>')


def hachura(k, d, cruzada=False, op=1):
    """Sombra de gravura (a figura parece recortada de uma prancha de atlas antigo)."""
    return f'<path d="{d}" fill="url(#{"x" if cruzada else "h"}{k})" opacity="{op}"/>'


def carimbo(x, y, texto, r=34, ang=-12, cor="#c8473a"):
    """Carimbo circular de tinta, meio falhado."""
    return (f'<g transform="translate({x} {y}) rotate({ang})" opacity=".78" fill="none" stroke="{cor}">'
            f'<circle r="{r}" stroke-width="3"/><circle r="{r-6}" stroke-width="1.2"/>'
            f'<path id="cb{x}{y}" d="M{-r+12} 0 A{r-12} {r-12} 0 1 1 {r-12} 0" stroke="none"/>'
            f'<text font-family="IBM Plex Mono, monospace" font-size="9" font-weight="700" fill="{cor}" stroke="none" letter-spacing="1.5">'
            f'<textPath href="#cb{x}{y}" startOffset="50%" text-anchor="middle">{texto}</textPath></text>'
            f'<path d="M-12 4 H12 M-8 12 H8" stroke-width="3"/></g>')
