#!/usr/bin/env python3
"""Ícones do Raccoon.ml: traço de nanquim (currentColor) com ponta arredondada, como anotação de caderno de campo."""
from pathlib import Path

I = {
    "pino": '<circle cx="32" cy="20" r="11"/><path d="M32 31 V56"/><circle cx="28" cy="17" r="3" fill="currentColor" stroke="none"/>',
    "certo": '<path d="M14 34 L27 47 L51 18"/>',
    "errado": '<path d="M17 17 L47 47 M47 17 L17 47"/>',
    "cadeado": '<rect x="15" y="29" width="34" height="25" rx="4"/><path d="M22 29 V21 A10 10 0 0 1 42 21 V29"/><path d="M32 38 V45"/>',
    "bandeira": '<path d="M18 56 V9"/><path d="M18 11 H48 L41 21 L48 31 H18"/>',
    "rosa": '<circle cx="32" cy="32" r="22"/><path d="M32 14 L37 32 L32 50 L27 32Z"/><path d="M14 32 H20 M44 32 H50"/>',
    "livro": '<path d="M32 18 C24 12 14 12 9 14 V50 C14 48 24 48 32 54 C40 48 50 48 55 50 V14 C50 12 40 12 32 18Z"/><path d="M32 18 V54"/>',
    "baixar": '<path d="M32 10 V40 M20 29 L32 41 L44 29"/><path d="M12 46 V54 H52 V46"/>',
    "volta": '<path d="M48 22 A20 20 0 1 0 52 36"/><path d="M48 10 V23 H35"/>',
    "medalha": '<circle cx="32" cy="38" r="15"/><path d="M24 25 L16 8 M40 25 L48 8"/><path d="M32 30 L34.5 35.5 L40 36 L36 40 L37 46 L32 43 L27 46 L28 40 L24 36 L29.5 35.5Z"/>',
    "chama": '<path d="M32 56 C20 56 14 47 16 37 C18 28 26 24 26 12 C34 18 36 26 34 32 C38 30 40 26 40 22 C48 30 50 38 48 44 C46 51 40 56 32 56Z"/>',
    "som": '<path d="M10 25 H20 L33 14 V50 L20 39 H10Z"/><path d="M41 24 C45 28 45 36 41 40 M47 18 C55 26 55 38 47 46"/>',
    "mudo": '<path d="M10 25 H20 L33 14 V50 L20 39 H10Z"/><path d="M42 26 L54 38 M54 26 L42 38"/>',
    "ajustes": '<path d="M12 18 H52 M12 32 H52 M12 46 H52"/><circle cx="24" cy="18" r="5" fill="currentColor"/><circle cx="42" cy="32" r="5" fill="currentColor"/><circle cx="30" cy="46" r="5" fill="currentColor"/>',
    "pessoa": '<circle cx="32" cy="21" r="10"/><path d="M12 55 C14 42 22 36 32 36 C42 36 50 42 52 55"/>',
    "lupa": '<circle cx="27" cy="27" r="15"/><path d="M38 38 L54 54"/>',
    "lampada": '<path d="M22 38 C14 30 16 12 32 12 C48 12 50 30 42 38 C39 41 38 44 38 48 H26 C26 44 25 41 22 38Z"/><path d="M26 53 H38"/>',
    "rodar": '<circle cx="32" cy="32" r="22"/><path d="M26 21 L44 32 L26 43Z" fill="currentColor"/>',
    "seta": '<path d="M10 32 H52 M38 18 L52 32 L38 46"/>',
    "camadas": '<path d="M32 10 L56 22 L32 34 L8 22Z"/><path d="M8 32 L32 44 L56 32 M8 42 L32 54 L56 42"/>',
    "estrela": '<path d="M32 8 L39 24 L56 25 L43 36 L47 53 L32 44 L17 53 L21 36 L8 25 L25 24Z"/>',
    "casa": '<path d="M10 30 L32 11 L54 30"/><path d="M16 26 V53 H48 V26"/><path d="M27 53 V39 H37 V53"/>',
    "regua": '<path d="M8 40 L40 8 L56 24 L24 56Z"/><path d="M18 30 L23 35 M24 24 L28 28 M30 18 L35 23 M36 12 L40 16"/>',
}

svg = '<svg xmlns="http://www.w3.org/2000/svg">' + "".join(
    f'<symbol id="{n}" viewBox="0 0 64 64"><g fill="none" stroke="currentColor" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">{d}</g></symbol>' for n, d in I.items()) + "</svg>\n"
Path(__file__).resolve().parent.parent.parent.joinpath("img/ui/icones.svg").write_text(svg, encoding="utf-8")
print(len(I), "ícones")
