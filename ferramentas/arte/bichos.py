"""Os três bichos do Raccoon.ml em colagem de papel rasgado.
- Raccoon: mão-pelada (Procyon cancrivorus), o guaxinim da América do Sul: máscara preta, sobrancelha e
  focinho brancos, listra escura na testa, orelhas de borda branca, pernas e mãos escuras, cauda anelada.
- Nina: gambá-de-orelha-branca (Didelphis albiventris): orelhas brancas e peladas, faixa escura no olho,
  focinho comprido de ponta rosada, pelo cinza com pelos-guarda claros, patas pretas, cauda pelada branca.
- Dr. Tavares: morcego-fruteiro-grande (Artibeus lituratus): pelo marrom, quatro listras brancas no rosto,
  folha nasal em ponta de lança, sem cauda, asa marrom-escura com os dedos marcando a membrana."""
from papel import *

PELO = "#a8977f"     # pardo-acinzentado do mão-pelada (pelo curto e áspero)
PELOE = "#665647"    # pardo escuro
PELOC = "#d2c3a8"    # barriga clara
PATA = "#2a2420"     # mãos e pés nus, escuros

def olho(x, y, r, k, nome="olho"):
    return (f'<g class="{nome}"><circle cx="{x}" cy="{y}" r="{r}" fill="#2a1a12"/>'
            f'<circle class="pupila" cx="{x + r*.15:.1f}" cy="{y}" r="{r*.55:.1f}" fill="#0c0806"/>'
            f'<circle cx="{x + r*.35:.1f}" cy="{y - r*.35:.1f}" r="{r*.3:.1f}" fill="{AMB}"/>'
            f'<circle cx="{x - r*.25:.1f}" cy="{y - r*.45:.1f}" r="{r*.14:.1f}" fill="#fff"/></g>')


def raccoon(k, carta=True):
    """Mão-pelada de quatro sobre a bancada, de perfil, virando a cabeça de três quartos: dorso arqueado com
    o quadril mais alto que o ombro, pernas compridas e escuras com joelho e jarrete, mãos nuas de dedos
    abertos apoiadas, cauda anelada."""
    CAUDA = "M66 112 C46 116 30 130 22 150 C14 172 18 194 34 200 C38 182 42 164 54 150 C62 140 70 134 74 128Z"
    s = f'<clipPath id="cc{k}"><path d="{CAUDA}"/></clipPath>'
    aneis = "".join(f'<path d="M{x} {y} l44 -10" stroke="{PELOE}" stroke-width="10" fill="none"/>' for x, y in [(4, 146), (4, 168), (6, 190), (26, 126)])
    s += grupo(k, f'<path d="{CAUDA}" fill="{PELO}"/><g clip-path="url(#cc{k})">{aneis}'
                  f'<path d="M0 196 L44 190 L44 220 L0 220Z" fill="{TINTA}"/></g>')
    s += hachura(k, "M24 152 C18 172 22 190 32 196 C30 178 34 160 42 146Z", op=.8)
    pe = "M{x} 204 C{a} 200 {b} 204 {c} 214 C{d} 218 {e} 224 {f} 224 L{g} 224 C{h} 222 {i} 210 {x} 204Z"
    # cada perna é um grupo: no topo da lição, elas dão os passos (css: .foco-nada.anda)
    perna = lambda quem, *partes: f'<g class="perna {quem}">' + "".join(partes) + '</g>'
    # pernas do lado de lá (mais escuras, recuadas)
    longe = (f'<path d="M100 150 C112 150 118 160 114 174 L106 200 C104 208 96 210 92 204 C90 196 94 186 98 174Z" fill="#1d1916"/>'
             f'<path d="M90 202 C100 198 114 202 128 212 C132 216 130 222 124 222 L92 222 C86 220 84 208 90 202Z" fill="#1d1916"/>',
             f'<path d="M170 140 C182 138 188 146 186 160 L188 204 C188 210 178 212 176 204 L172 160Z" fill="#1d1916"/>'
             f'<path d="M174 202 C182 200 194 204 200 212 C202 218 198 222 192 222 L176 222 C170 220 170 206 174 202Z" fill="#1d1916"/>')
    s += perna("pt", grupo(k, longe[0], "m")) + perna("pd", grupo(k, longe[1], "m"))
    s += grupo(k, f'<path d="M60 118 C58 98 72 84 96 82 C128 80 166 86 190 92 C204 90 220 96 230 108 C236 120 230 134 218 140 C212 148 204 152 196 154 '
                  f'C176 154 152 154 128 152 C112 151 100 158 88 162 C72 164 60 144 60 118Z" fill="{PELO}"/>')
    s += grupo(k, f'<path d="M108 148 C130 150 160 151 192 150 C184 156 160 158 132 157 C118 156 110 154 108 148Z" fill="{PELOC}"/>', "m")
    s += hachura(k, "M62 124 C64 144 74 158 88 162 C100 158 112 151 128 152 L150 154 C120 146 90 146 74 130Z", op=.9)
    s += hachura(k, "M120 82 C150 82 176 88 196 100 C176 94 150 90 124 90Z", True, .55)
    s += hachura(k, "M64 112 C70 96 82 88 96 86 C84 96 76 108 72 124Z", True, .5)
    perto = (f'<path d="M76 146 C92 146 100 158 96 174 L88 200 C92 206 102 210 112 214 C118 217 117 222 110 222 '
             f'L74 222 C68 220 66 210 72 204 C72 196 74 186 78 176 C72 166 70 154 76 146Z" fill="{PELOE}"/>',
             f'<path d="M190 136 C202 134 210 144 208 158 L204 186 C206 196 210 204 216 210 L206 216 C198 210 194 200 194 188 L192 160Z" fill="{PELOE}"/>')
    palma = "M204 208 C212 204 222 206 226 212 L240 210 C244 210 244 214 240 215 L228 217 L242 219 C246 220 245 224 241 224 L226 223 L236 228 C239 230 237 233 233 232 L220 227 C214 228 206 226 202 220Z"
    dedos = ""
    dedos += "".join(f'<path d="M{x} 221 l{dx} 3" stroke="{PATA}" stroke-width="3.4" stroke-linecap="round"/>' for x, dx in [(100, 6), (106, 6), (111, 5)])
    dedos += f'<path d="M80 212 C88 210 98 212 104 216" stroke="{PATA}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    s += perna("ct", grupo(k, perto[0]), dedos) + perna("cd", grupo(k, perto[1]), grupo(k, f'<path d="{palma}" fill="#4a3e36"/>', "m"))
    if carta:
        pts = "".join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="{c}"/>' for x, y, c in
                      [(232, 196, IND), (238, 190, IND), (244, 200, IND), (236, 204, IND), (258, 206, AMBE), (266, 198, AMBE), (270, 210, AMBE), (262, 190, AMBE)])
        s += (f'<g transform="rotate(8 250 200)"><rect x="222" y="176" width="60" height="46" fill="{CREME}" filter="url(#m{k})"/>'
              f'<path d="M226 218 H278 M226 218 V180" stroke="{TINTA}" stroke-width="1.1" opacity=".7"/>'
              f'<path d="M234 216 C244 206 256 194 276 182" stroke="{AMBE}" stroke-width="1.6" stroke-dasharray="4 3" fill="none"/>{pts}</g>')
    s += '<g class="cabeca" transform="translate(112 6) scale(.74)">'
    s += grupo(k, f'<path d="M118 90 C110 70 118 52 132 50 C144 54 148 68 148 80Z" fill="{CREME}"/>'
                  f'<path d="M166 70 C168 50 180 38 194 40 C204 50 204 64 198 82Z" fill="{CREME}"/>')
    s += grupo(k, f'<path d="M124 86 C118 72 122 60 132 58 C140 62 142 70 142 80Z" fill="{PATA}"/>'
                  f'<path d="M172 70 C174 56 182 48 190 48 C198 56 198 66 194 78Z" fill="{PATA}"/>', "m")
    s += grupo(k, f'<path d="M112 120 C110 90 128 68 158 66 C186 64 206 78 214 98 L240 118 C248 124 248 134 240 140 '
                  f'C228 148 214 152 200 154 C182 162 150 162 134 154 C118 146 112 134 112 120Z" fill="{PELO}"/>')
    s += hachura(k, "M114 126 C118 144 134 156 156 160 C140 150 126 140 120 124Z", op=.8)
    s += grupo(k, f'<path d="M124 126 C128 144 142 156 162 158 C186 158 210 150 226 144 L240 136 C232 126 220 122 206 122 '
                  f'C184 120 146 120 124 126Z" fill="{CREME}"/>'
                  f'<path d="M128 100 C134 90 148 86 160 92 C148 96 138 98 128 104Z" fill="{CREME}"/>'
                  f'<path d="M178 96 C188 86 204 88 212 98 C200 99 188 99 178 101Z" fill="{CREME}"/>')
    s += grupo(k, f'<path d="M128 110 C120 110 114 112 110 118 C116 122 122 122 130 120Z" fill="{PELOE}"/>'
                  f'<path d="M128 108 C136 100 152 100 162 106 C170 104 178 102 186 102 C198 100 210 102 216 108 L226 118 '
                  f'C216 122 206 124 196 124 C186 124 178 121 170 119 C162 125 152 129 142 129 C132 127 126 119 128 108Z" fill="{TINTA}"/>'
                  f'<path d="M160 70 C168 80 170 92 168 104 L158 104 C156 90 156 82 160 70Z" fill="{PELOE}"/>'
                  f'<path d="M210 116 C222 116 232 122 242 130 C232 130 220 128 212 126Z" fill="{PELOE}"/>', "m")
    s += olho(196, 114, 5.4, k) + olho(146, 116, 4.6, k)
    s += (f'<g class="palpebras" opacity="0"><ellipse cx="196" cy="114" rx="6.4" ry="6.4" fill="{TINTA}"/>'
          f'<ellipse cx="146" cy="116" rx="5.6" ry="5.6" fill="{TINTA}"/></g>')
    s += (f'<ellipse cx="243" cy="132" rx="6.2" ry="5.2" fill="{TINTA}"/><ellipse cx="241" cy="130" rx="2.2" ry="1.3" fill="#fff" opacity=".5"/>'
          f'<path class="boca" d="M241 140 C234 146 224 146 216 142" stroke="{TINTA}" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
    s += '</g>'
    return s


def cauda_afinando(eixo, larguras, passos=8):
    """Contorno de uma cauda que só afina da base à ponta: segue o eixo (Catmull-Rom) e põe metade da largura
    para cada lado."""
    import math
    pts, ws = [], []
    ext = [eixo[0]] + eixo + [eixo[-1]]
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        for j in range(passos):
            t = j / passos
            pts.append(tuple(.5 * (2 * p1[c] + (-p0[c] + p2[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t * t
                                   + (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * t ** 3) for c in (0, 1)))
            ws.append(larguras[i - 1] + (larguras[i] - larguras[i - 1]) * t)
    pts.append(eixo[-1]); ws.append(larguras[-1])
    esq, dir_ = [], []
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        esq.append((x + nx * ws[i] / 2, y + ny * ws[i] / 2)); dir_.append((x - nx * ws[i] / 2, y - ny * ws[i] / 2))
    contorno = esq + dir_[::-1]
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in contorno) + "Z"


def girar(d, ang=-15, cx=232, cy=122):
    """Gira um caminho de coordenadas absolutas (M, C, L, Z) em volta de (cx, cy)."""
    import math
    import re as _re
    a = math.radians(ang)
    nums = [float(n) for n in _re.findall(r"-?\d+\.?\d*", d)]
    pares = iter([(cx + (x - cx) * math.cos(a) - (y - cy) * math.sin(a), cy + (x - cx) * math.sin(a) + (y - cy) * math.cos(a)) for x, y in zip(nums[::2], nums[1::2])])
    return _re.sub(r"(-?\d+\.?\d*)\s+(-?\d+\.?\d*)", lambda m: "{:.1f} {:.1f}".format(*next(pares)), d)


def dedos_pe(x, y, cor, op=1):
    """Quatro dedos compridos que saem da frente do pé abertos em leque e afinam na ponta, cada um com a
    almofada mais clara embaixo."""
    d = ""
    for i in range(4):
        bx, by, ang = x + i * 2.2, y - 1.6 + i * .3, -14 + i * 13
        d += (f'<g transform="translate({bx:.1f} {by:.1f}) rotate({ang})">'
              f'<path d="M0 -1.9 C4 -2.2 8 -1.2 10.5 0 C8 1.3 4 2.1 0 1.9Z" fill="{cor}"/>'
              f'<ellipse cx="7.6" cy=".5" rx="1.9" ry="1" fill="#f8e4df" opacity=".7"/></g>')
    return f'<g opacity="{op}">{d}</g>'


def polegar(x, y, cor):
    """Polegar opositor do pé de trás do gambá: grosso, sem unha, aberto para trás."""
    return (f'<path d="M{x + 4} {y - 2} C{x} {y - 3} {x - 6} {y - 1} {x - 8} {y + 1.5} C{x - 6} {y + 3.2} {x} {y + 2.6} {x + 4} {y + 1.8}Z" fill="{cor}"/>'
            f'<ellipse cx="{x - 5}" cy="{y + 1}" rx="2" ry="1.1" fill="#f8e4df" opacity=".7"/>')


def gamba(k, prateleira=False):
    """Gambá-de-orelha-branca (Didelphis albiventris) andando para a direita, de perfil: dorso arqueado com o
    quadril mais alto que o ombro, pelo cinza com subpelo escuro e pelos-guarda brancos e compridos, cabeça
    cônica e baixa com o focinho comprido de ponta rosada, rosto creme com a faixa escura do olho e a listra
    fina no alto da cabeça, orelha grande, pelada e branca, pernas pretas com pés plantígrados de dedos
    rosados (o polegar do pé posterior abre para trás), cauda preta e peluda na base e pelada, branca e
    escamosa no resto, com a ponta enrolada."""
    PELO_G = "#a9a6b2"   # cinza do dorso
    SUB = "#5d596a"      # subpelo escuro que aparece na barriga e no flanco
    PERNA = "#17151f"
    PELE = "#e7b9b3"     # dedos e focinho rosados
    if prateleira:   # na prateleira da ementa a ponta preênsil passa pela frente da tábua e se enrola por baixo dela
        CAUDA = ("M78 128 C58 130 42 140 32 156 C22 172 18 192 16 210 C14 226 18 238 30 240 C40 240 44 232 40 226 "
                 "C38 232 32 234 28 230 C24 224 24 214 26 204 C28 188 34 176 42 166 C52 156 64 150 82 150Z")
    else:            # no chão: a cauda pousa e a ponta se enrola para cima
        CAUDA = cauda_afinando([(82, 139), (60, 143), (42, 154), (30, 168), (21, 184), (15, 198), (8, 207), (1, 206), (-2, 200), (0, 195)],
                               [22, 18, 14, 11, 8.5, 6.5, 5, 3.8, 3, 2.4])
    s = f'<clipPath id="cg{k}"><path d="{CAUDA}"/></clipPath>'
    # cauda: base peluda preta, resto pelado e branco com anéis de escamas
    esc = "".join(f'<path d="M{x} {y} l9 4" stroke="#b9aaa6" stroke-width=".8"/>' for x, y in
                  ([(30, 170), (26, 178), (22, 186), (20, 194), (19, 202), (19, 210), (20, 218), (23, 226)] if prateleira else
                   [(30, 170), (26, 178), (22, 186), (18, 194), (12, 200), (6, 204)]))
    s += (f'<g filter="url(#r{k})"><g clip-path="url(#cg{k})"><rect x="-10" y="120" width="100" height="120" fill="#f1e6df"/>'
          f'<path d="{"M90 116 L46 136 L28 168 L36 172 L90 156Z" if prateleira else "M100 110 L22 110 L18 150 L24 155 L30 152 L36 160 L42 158 L50 168 L100 168Z"}" fill="{PERNA}"/>{esc}</g></g>')
    # pernas do lado de lá, num preto apagado: a traseira um passo à frente da de cá, a dianteira um passo atrás
    LONGE = "#2c2935"
    s += grupo(k, f'<path d="M116 150 C128 152 134 162 132 174 L128 194 C136 197 144 200 148 204 C150 207 147 209 142 209 L122 209 C116 207 116 200 118 194 L120 172Z" fill="{LONGE}"/>'
                  f'<path d="M160 146 C172 146 178 156 176 168 L176 198 C180 200 186 203 188 206 C188 209 184 210 179 209 L164 209 C160 206 161 200 163 194 L162 168Z" fill="{LONGE}"/>', "m")
    s += dedos_pe(140, 207, "#6e5c5e", .9) + dedos_pe(180, 207, "#6e5c5e", .8)
    # corpo
    corpo = ("M70 148 C66 124 84 104 116 100 C146 96 176 102 198 114 C212 122 220 136 214 152 "
             "C208 164 194 170 176 170 C156 172 136 172 118 174 C98 176 74 168 70 148Z")
    s += grupo(k, f'<path d="{corpo}" fill="{PELO_G}"/>')
    s += grupo(k, f'<path d="M80 156 C96 166 120 170 150 168 C176 168 196 166 208 156 C202 166 188 172 170 172 '
                  f'C146 174 120 176 102 174 C90 172 82 166 80 156Z" fill="{SUB}"/>', "m")
    s += hachura(k, "M72 150 C78 164 96 172 118 174 C140 172 160 170 176 170 C150 166 120 166 98 160 C86 156 76 150 72 142Z", True, .9)
    s += hachura(k, "M74 132 C80 116 96 106 116 102 C100 112 88 124 84 140Z", False, .6)
    # pelos-guarda brancos e compridos no dorso
    # pelos-guarda brancos e compridos, deitados para trás ao longo do dorso; só as pontas passam da silhueta
    topo = [(78, 128), (84, 118), (92, 111), (102, 105), (112, 102), (122, 100), (132, 99), (142, 99), (152, 100),
            (162, 102), (172, 104), (182, 108), (192, 112), (200, 117)]
    guarda = "".join(f'<path d="M{x + 3} {y + 4 + (i % 3)} q-7 -{2 + i % 2} -{13 + (i % 4) * 2} -{1 + i % 3}" stroke="#f3f1f4" '
                     f'stroke-width="{1.2 if i % 2 else .9}" fill="none" opacity="{.9 if i % 3 else .7}" stroke-linecap="round"/>'
                     for i, (x, y) in enumerate(topo))
    guarda += "".join(f'<path d="M{x} {y} q-6 -1 -12 0" stroke="#e6e3ea" stroke-width=".8" fill="none" opacity=".6" stroke-linecap="round"/>'
                      for x, y in [(110, 114), (130, 110), (150, 110), (170, 114), (120, 124), (144, 122), (166, 126), (100, 124), (186, 124), (92, 134)])
    s += guarda
    # perna traseira do lado de cá: coxa que nasce do quadril, jarrete atrás e pé plantígrado no chão
    s += grupo(k, f'<path d="M86 132 C104 128 120 140 120 156 C120 168 114 176 108 182 L100 196 C110 198 122 200 130 203 '
                  f'C134 205 132 208 126 208 L96 208 C88 207 86 200 90 194 L98 178 C90 170 82 158 82 146Z" fill="{PERNA}"/>')
    # pé de trás: dedos rosados e o polegar opositor aberto para trás
    s += dedos_pe(126, 207, PELE) + polegar(96, 206, PELE)
    # perna da frente do lado de cá: ombro, cotovelo para trás, punho e mão espalmada
    s += grupo(k, f'<path d="M180 140 C194 138 204 148 202 162 C200 172 194 178 192 184 L194 198 C200 200 206 203 208 206 '
                  f'C208 209 204 210 198 209 L182 208 C178 204 180 196 182 186 C178 176 172 160 180 140Z" fill="{PERNA}"/>')
    s += dedos_pe(204, 207, PELE)
    # cabeça: pescoço que afina, crânio cônico, focinho baixo e comprido
    s += grupo(k, f'<path d="M196 116 C210 112 222 116 232 124 C226 142 214 156 200 162 C204 146 202 130 196 116Z" fill="{PELO_G}"/>')
    s += grupo(k, f'<path d="M212 120 C226 112 246 114 262 122 C278 130 296 140 308 148 C312 151 311 156 306 157 '
                  f'C290 160 270 162 252 162 C234 162 218 156 210 146 C206 136 206 126 212 120Z" fill="{CREME}"/>')
    s += hachura(k, "M212 146 C220 156 236 162 252 162 C270 162 288 160 300 158 C276 156 250 156 232 152 C222 150 216 148 212 140Z", False, .8)
    # orelha grande, branca e pelada, de pé atrás do olho
    # (girada 15° para trás no próprio desenho: o jogo anima os <g> com transform-box: fill-box)
    s += grupo(k, f'<path d="{girar("M224 124 C216 114 216 100 224 94 C232 90 242 96 243 106 C244 114 240 120 236 124Z")}" fill="#faf7f1"/>', "m")
    s += f'<path d="{girar("M226 122 C224 118 226 114 230 114 C234 114 237 117 237 122Z")}" fill="#e9c4be"/>'
    s += f'<path d="{girar("M223 106 C226 100 232 99 236 103")}" stroke="#ddd4cb" stroke-width=".9" fill="none"/>'
    # listra fina no alto da cabeça e faixa escura que passa pelo olho
    s += grupo(k, f'<path d="M236 119 C246 119 258 122 268 128 C258 125 248 123 237 122Z" fill="#2b211d"/>'
                  f'<path d="M246 136 C246 130 251 128 256 129 C260 130 263 133 265 136 L274 140 C268 141 262 141 258 142 C252 143 246 141 246 136Z" fill="{TINTA}"/>', "m")
    s += olho(254, 136, 4, k)
    # focinho rosado, bigodes e boca
    s += f'<path d="M300 146 C306 145 312 148 312 152 C312 156 306 158 300 157 C302 153 302 149 300 146Z" fill="#d98b8f"/>'
    s += f'<ellipse cx="308" cy="150" rx="1.3" ry="1" fill="{TINTA}" opacity=".7"/>'
    s += (f'<g stroke="#f4efe8" stroke-width=".7" fill="none" opacity=".85"><path d="M292 150 C304 140 316 136 326 136"/>'
          f'<path d="M292 152 C306 148 318 148 328 150"/><path d="M292 154 C304 156 314 160 322 166"/></g>')
    s += f'<path class="boca" d="M302 158 C290 162 276 162 264 158" stroke="{TINTA}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
    return s


def morcego(k, galho=True, dorme=False):
    """Morcego-fruteiro-grande dormindo de cabeça para baixo, asas fechadas em volta do corpo como um
    guarda-chuva dobrado, o polegar com garra à mostra; rosto com quatro listras brancas e folha nasal."""
    s = grupo(k, f'<path d="M20 24 C80 18 160 22 260 14 L262 28 C160 34 80 32 20 38Z" fill="#3b2c2a"/>') if galho else ""
    s += f'<path d="M134 28 L136 52 M150 28 L148 52" stroke="{PATA}" stroke-width="4" stroke-linecap="round"/>'
    s += grupo(k, f'<path d="M128 50 C118 76 120 118 130 140 L154 140 C164 118 166 76 156 50 C150 44 134 44 128 50Z" fill="#7b5a44"/>')
    s += grupo(k, f'<path d="M132 50 C112 60 104 92 108 126 C110 140 118 150 128 152 C126 120 128 82 140 54Z" fill="#3a2a2a"/>'
                  f'<path d="M152 50 C172 60 180 92 176 126 C174 140 166 150 156 152 C158 120 156 82 144 54Z" fill="#3a2a2a"/>')
    s += (f'<path d="M116 70 C114 96 116 122 124 146 M168 70 C170 96 168 122 160 146" stroke="#6e5546" stroke-width="2.2" fill="none"/>'
          f'<path d="M124 150 l-5 6 M160 150 l5 6" stroke="{CREME}" stroke-width="2.4" stroke-linecap="round"/>')
    s += hachura(k, "M110 90 C108 112 112 136 126 150 C118 126 116 104 118 80Z", True, .9)
    s += grupo(k, f'<path d="M124 150 C118 166 124 184 142 190 C160 184 166 166 160 150 C152 142 132 142 124 150Z" fill="#7b5a44"/>'
                  f'<path d="M126 180 C118 192 118 206 124 212 C130 204 136 194 134 184Z M158 180 C166 192 166 206 160 212 C154 204 148 194 150 184Z" fill="#5c4033"/>')
    s += (f'<g stroke="#f4ead6" stroke-width="1.6" stroke-linecap="round" fill="none" opacity=".9">'
          f'<path d="M130 174 l-4 6"/><path d="M154 174 l4 6"/><path d="M130 162 l-4 -5"/><path d="M154 162 l4 -5"/></g>')
    if dorme:
        s += f'<path d="M130 168 H138 M146 168 H154" stroke="{TINTA}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
    else:
        s += olho(134, 168, 4.2, k) + olho(150, 168, 4.2, k)
    s += (f'<path d="M142 174 C134 182 136 194 142 204 C148 194 150 182 142 174Z" fill="#b8896c" stroke="#4a3328" stroke-width="1.2"/><path d="M142 178 V200" stroke="#4a3328" stroke-width="1"/>'
          f'<ellipse cx="138" cy="174" rx="1.6" ry="1.2" fill="{TINTA}"/><ellipse cx="146" cy="174" rx="1.6" ry="1.2" fill="{TINTA}"/>')
    return s
