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
    # pernas do lado de lá (mais escuras, recuadas)
    longe = (f'<path d="M100 150 C112 150 118 160 114 174 L106 200 C104 208 96 210 92 204 C90 196 94 186 98 174Z" fill="#1d1916"/>'
             f'<path d="M90 202 C100 198 114 202 128 212 C132 216 130 222 124 222 L92 222 C86 220 84 208 90 202Z" fill="#1d1916"/>'
             f'<path d="M170 140 C182 138 188 146 186 160 L188 204 C188 210 178 212 176 204 L172 160Z" fill="#1d1916"/>'
             f'<path d="M174 202 C182 200 194 204 200 212 C202 218 198 222 192 222 L176 222 C170 220 170 206 174 202Z" fill="#1d1916"/>')
    s += grupo(k, longe, "m")
    s += grupo(k, f'<path d="M60 118 C58 98 72 84 96 82 C128 80 166 86 190 92 C204 90 220 96 230 108 C236 120 230 134 218 140 C212 148 204 152 196 154 '
                  f'C176 154 152 154 128 152 C112 151 100 158 88 162 C72 164 60 144 60 118Z" fill="{PELO}"/>')
    s += grupo(k, f'<path d="M108 148 C130 150 160 151 192 150 C184 156 160 158 132 157 C118 156 110 154 108 148Z" fill="{PELOC}"/>', "m")
    s += hachura(k, "M62 124 C64 144 74 158 88 162 C100 158 112 151 128 152 L150 154 C120 146 90 146 74 130Z", op=.9)
    s += hachura(k, "M120 82 C150 82 176 88 196 100 C176 94 150 90 124 90Z", True, .55)
    s += hachura(k, "M64 112 C70 96 82 88 96 86 C84 96 76 108 72 124Z", True, .5)
    perto = (f'<path d="M76 146 C92 146 100 158 96 174 L88 200 C92 206 102 210 112 214 C118 217 117 222 110 222 '
             f'L74 222 C68 220 66 210 72 204 C72 196 74 186 78 176 C72 166 70 154 76 146Z" fill="{PELOE}"/>'
             f'<path d="M190 136 C202 134 210 144 208 158 L204 186 C206 196 210 204 216 210 L206 216 C198 210 194 200 194 188 L192 160Z" fill="{PELOE}"/>')
    s += grupo(k, perto)
    palma = "M204 208 C212 204 222 206 226 212 L240 210 C244 210 244 214 240 215 L228 217 L242 219 C246 220 245 224 241 224 L226 223 L236 228 C239 230 237 233 233 232 L220 227 C214 228 206 226 202 220Z"
    s += grupo(k, f'<path d="{palma}" fill="#4a3e36"/>', "m")
    dedos = ""
    dedos += "".join(f'<path d="M{x} 221 l{dx} 3" stroke="{PATA}" stroke-width="3.4" stroke-linecap="round"/>' for x, dx in [(100, 6), (106, 6), (111, 5)])
    s += dedos + f'<path d="M80 212 C88 210 98 212 104 216" stroke="{PATA}" stroke-width="5" fill="none" stroke-linecap="round"/>' 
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


def gamba(k):
    """Gambá-de-orelha-branca de perfil, andando para a direita: dorso com pelos-guarda claros, pescoço que
    afina até a cabeça comprida, orelhas brancas e peladas nos lados da cabeça, faixa escura no olho,
    patas pretas com dedos rosados e cauda pelada (preta na base, clara no resto)."""
    CAUDA = "M68 140 C46 148 30 166 24 190 C20 210 30 226 46 226 C38 212 38 196 44 182 C52 166 64 158 76 152Z"
    s = f'<clipPath id="cg{k}"><path d="{CAUDA}"/></clipPath>'
    s += (f'<g clip-path="url(#cg{k})" filter="url(#m{k})"><rect x="0" y="130" width="120" height="120" fill="#efe0d6"/>'
          f'<path d="M90 130 L30 160 L36 184 L96 156Z" fill="{TINTA}"/></g>')
    s += "".join(f'<path d="M{x} {y} l10 -3" stroke="#b9a99c" stroke-width="1" opacity=".8"/>' for x, y in [(28, 200), (30, 212), (36, 220), (34, 188)])
    dedos = "M{x} 204 c0 -4 4 -6 9 -6 c6 0 10 3 11 6 l-2 3 l-3 -1 l-3 2 l-3 -2 l-3 2 l-3 -2 l-3 1 Z"
    s += grupo(k, f'<path d="M98 160 C108 160 114 168 112 180 L110 202 L98 202 L96 180Z" fill="#14121c"/>'
                  f'<path d="M180 158 C190 158 194 166 192 176 L192 202 L180 202 L178 176Z" fill="#14121c"/>', "m")
    s += f'<path d="{dedos.format(x=96)}" fill="#c99894"/><path d="{dedos.format(x=178)}" fill="#c99894"/>'
    s += grupo(k, f'<path d="M62 150 C62 124 88 108 124 106 C160 104 196 112 212 128 C222 138 222 152 214 160 '
                  f'C204 170 186 172 168 172 C146 174 120 176 100 176 C78 176 62 168 62 150Z" fill="{CINZA}"/>')
    s += grupo(k, f'<path d="M70 140 C80 118 110 108 140 108 C170 108 198 116 210 128 C186 120 150 116 120 118 C96 120 80 128 70 140Z" fill="#cdc8d0"/>', "m")
    s += hachura(k, "M64 156 C70 168 86 174 104 176 C130 176 160 174 182 170 C150 168 110 168 86 162 C76 160 68 156 64 150Z", True, .9)
    s += grupo(k, f'<path d="M80 160 C92 158 100 166 98 178 L94 202 L80 202 L78 178Z" fill="{TINTA}"/>'
                  f'<path d="M196 154 C206 154 210 162 208 172 L208 202 L196 202 L194 172Z" fill="{TINTA}"/>')
    s += f'<path d="{dedos.format(x=78)}" fill="#e6b2ad"/><path d="{dedos.format(x=194)}" fill="#e6b2ad"/>'
    s += grupo(k, f'<path d="M196 116 C210 114 222 122 226 136 C226 150 216 160 204 164 C202 148 200 132 196 116Z" fill="{CINZA}"/>')
    s += grupo(k, f'<path d="M214 122 C208 108 212 96 222 94 C228 98 230 110 226 124Z" fill="#d8d0c8"/>', "m")
    s += grupo(k, f'<path d="M204 128 C212 114 232 110 248 116 C264 122 282 134 300 142 C306 146 304 152 298 154 '
                  f'C280 158 260 160 244 160 C226 160 210 152 204 140Z" fill="{CREME}"/>')
    s += hachura(k, "M206 140 C212 152 228 158 244 160 C230 154 218 148 212 138Z", op=.7)
    s += grupo(k, f'<path d="M226 120 C218 104 222 90 234 88 C244 92 246 106 240 122Z" fill="#f7f1e6"/>', "m")
    s += f'<path d="M229 116 C226 106 228 98 234 96 C240 100 240 108 237 117Z" fill="#e9c8c3"/>'
    s += grupo(k, f'<path d="M222 134 C232 126 246 128 258 134 L268 140 C256 141 244 141 234 141 C226 141 222 139 222 134Z" fill="{TINTA}"/>'
                  f'<path d="M232 118 C244 116 258 122 268 134 C256 130 244 128 234 126Z" fill="{TINTA}"/>', "m")
    s += olho(250, 135, 4.2, k)
    s += f'<ellipse cx="302" cy="147" rx="5" ry="4" fill="#d98b8f"/>'
    s += f'<path class="boca" d="M298 155 C288 158 276 158 266 156" stroke="{TINTA}" stroke-width="1.6" fill="none" stroke-linecap="round"/>'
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
