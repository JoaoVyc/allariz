"""Desenha as ilustrações de exemplo (vistas de cima) em imagens/exemplos/.

Só é usado enquanto não existem fotos reais. Pode ser apagado depois.
"""
from pathlib import Path

SAIDA = Path(__file__).resolve().parent.parent / "imagens" / "exemplos"

# Pé direito visto de cima, dedos para cima, numa caixa de 100 x 260.
SOLA = "M44 4C74 2 97 30 97 74C97 110 85 134 85 170C85 206 88 256 52 256C18 256 16 214 18 178C20 142 5 112 5 70C5 30 18 6 44 4Z"
PALMILHA = "M45 11C71 9 90 35 90 75C90 109 78 134 78 170C78 204 80 249 52 249C25 249 23 212 25 178C27 142 12 112 12 71C12 34 22 13 45 11Z"
CABEDAL = "M44 2C76 0 99 30 99 74C99 110 88 134 88 170C88 208 90 259 52 259C15 259 13 214 15 178C17 142 3 112 3 70C3 28 16 4 44 2Z"


def brilho(d, w=3, o=.55):
    return f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" opacity="{o}"/>'


def base(c, borda, forro):
    return f'<path d="{SOLA}" fill="{borda}"/><path d="{PALMILHA}" fill="{forro}"/>'


def chinelo(c, e, f):
    tira = "M41 50C46 50 49 54 51 62C60 84 88 96 93 132C94 142 82 144 80 134C76 112 54 104 43 82C38 104 24 116 21 138C19 148 7 144 8 134C11 104 30 88 34 62C35 54 37 50 41 50Z"
    return (base(c, e, f)
            + f'<path d="{tira}" fill="#000" opacity=".16" transform="translate(3 6)"/>'
            + f'<path d="{tira}" fill="{c}"/><circle cx="42" cy="60" r="4.5" fill="{e}"/>'
            + brilho("M54 76C64 90 82 100 88 124") + brilho("M34 82C29 96 17 108 14 128", 2.5))


def flatform(c, e, f):
    tira = "M41 44C49 44 54 50 57 60C66 80 95 92 98 134C98 148 78 150 76 136C72 114 54 106 43 88C39 106 27 118 25 140C23 152 3 150 4 134C6 102 25 86 28 60C30 50 34 44 41 44Z"
    return (f'<path d="{SOLA}" fill="{e}" transform="translate(-4 -3) scale(1.08 1.045)"/>'
            f'<path d="{SOLA}" fill="{f}"/><path d="{PALMILHA}" fill="none" stroke="{e}" stroke-width="1.5"/>'
            f'<path d="{tira}" fill="#000" opacity=".18" transform="translate(3 7)"/><path d="{tira}" fill="{c}"/>'
            f'<path d="M42 56C52 88 84 96 87 136M42 56C38 90 16 102 14 136" fill="none" stroke="{e}" stroke-width="1.6" stroke-dasharray="4 3" opacity=".8"/>')


def slide(c, e, f):
    b = "M4 66C24 50 76 48 97 64C101 82 97 104 91 124C70 112 34 112 14 126C7 106 2 88 4 66Z"
    return (base(c, e, f) + f'<path d="{b}" fill="#000" opacity=".16" transform="translate(2 8)"/><path d="{b}" fill="{c}"/>'
            f'<path d="M7 74C28 59 74 58 95 72M13 116C34 103 70 103 90 115" fill="none" stroke="{e}" stroke-width="1.6"/>'
            + brilho("M16 80C30 72 48 70 60 70", 4, .5))


def cruzado(c, e, f):
    a = "M5 62C12 50 28 50 38 60C58 80 80 92 92 112C94 126 88 134 82 138C62 112 20 98 7 82Z"
    b = "M96 60C90 48 74 48 64 58C46 80 24 92 11 112C9 126 14 136 20 140C38 112 82 98 96 80Z"
    return (base(c, e, f) + f'<path d="{a}{b}" fill="#000" opacity=".15" transform="translate(2 8)"/>'
            f'<path d="{a}" fill="{e}"/><path d="{b}" fill="{c}"/>' + brilho("M84 62C66 66 50 90 26 106", 3.5, .5))


def sapatilha(c, e, f):
    boca = "M51 92C72 88 80 104 78 134C76 160 78 176 77 200C76 228 70 246 52 246C34 246 27 228 27 200C27 176 28 158 24 132C21 104 32 92 51 92Z"
    return (f'<path d="{CABEDAL}" fill="{c}"/><path d="{boca}" fill="{f}"/>'
            f'<path d="{boca}" fill="none" stroke="{e}" stroke-width="4"/>'
            f'<path d="M50 88C38 74 22 74 22 86C22 98 38 98 50 90C62 98 80 96 79 84C78 72 62 74 50 88Z" fill="{e}"/>'
            f'<circle cx="50" cy="88" r="5.5" fill="{c}"/>' + brilho("M16 62C18 38 28 20 44 16", 5, .5))


def rasteira(c, e, f):
    s = f'fill="none" stroke="{c}" stroke-linecap="round"'
    t = "M8 78C28 62 72 60 94 80M12 108C34 92 68 90 90 108M20 190C10 160 88 150 82 190"
    return (base(c, e, f) + f'<path d="{t}" fill="none" stroke="#000" opacity=".15" stroke-width="9" transform="translate(2 6)"/>'
            f'<path d="{t}" {s} stroke-width="9"/><path d="M50 66V168" {s} stroke-width="7"/>'
            f'<rect x="76" y="176" width="13" height="16" rx="3" fill="none" stroke="#c9a24a" stroke-width="3"/>')


def babuche(c, e, f):
    boca = "M50 128C70 124 78 136 78 156C77 176 78 184 77 202C76 230 70 247 52 247C34 247 27 230 27 202C27 184 28 176 25 158C22 136 32 130 50 128Z"
    furos = "".join(f'<ellipse cx="{x}" cy="{y}" rx="4.6" ry="5.6" fill="{e}"/>' for x, y in
                    [(36, 34), (54, 34), (26, 54), (44, 54), (62, 54), (78, 58), (26, 76), (44, 76), (62, 76), (80, 80), (34, 98), (52, 98), (70, 100)])
    return (f'<path d="{CABEDAL}" fill="{c}"/>{furos}<path d="{boca}" fill="{f}"/>'
            f'<path d="{boca}" fill="none" stroke="{e}" stroke-width="3"/>'
            f'<path d="M14 176C22 232 82 232 90 174" fill="none" stroke="{c}" stroke-width="13"/>'
            f'<circle cx="16" cy="174" r="6" fill="{e}"/><circle cx="88" cy="172" r="6" fill="{e}"/>' + brilho("M13 66C14 42 22 24 36 17", 4, .5))


def tenis(c, e, f):
    boca = "M51 150C68 148 76 158 76 176C76 206 78 244 52 244C27 244 28 206 28 178C28 160 34 152 51 150Z"
    lace = "".join(f'<path d="M{31+i} {76+i*7.2}L{71-i*.2} {73+i*7.2}" stroke="{c}" stroke-width="6" stroke-linecap="round"/>' for i in (0, 2, 4, 6, 8))
    return (f'<path d="{CABEDAL}" fill="{f}" transform="translate(-3 -3) scale(1.06 1.02)"/><path d="{CABEDAL}" fill="{c}"/>'
            f'<path d="M12 56C24 34 72 32 91 58" fill="none" stroke="{e}" stroke-width="2"/>'
            f'<path d="M36 66C46 60 58 60 68 64L72 156H32Z" fill="{e}"/>{lace}'
            f'<path d="{boca}" fill="{f}"/><path d="{boca}" fill="none" stroke="{e}" stroke-width="7"/>'
            f'<path d="M8 108C18 116 22 130 22 148M94 108C86 118 82 132 82 148" fill="none" stroke="{e}" stroke-width="7"/>')


def par(forma, fundo, c, e, f, giro=8):
    pe = forma(c, e, f)
    sombra = f'<path d="{SOLA}" fill="#000" opacity=".13" transform="translate(7 10)"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1000" width="800" height="1000">'
            f'<rect width="800" height="1000" fill="{fundo}"/>'
            f'<g transform="translate(424 170) rotate({giro} 125 325) scale(2.5)">{sombra}{pe}</g>'
            f'<g transform="translate(376 170) rotate({-giro} -125 325) scale(-2.5 2.5)">'
            f'<g transform="translate(-14 0)" opacity=".999">{sombra.replace("translate(7", "translate(7")}</g>{pe}</g></svg>')


EXEMPLOS = {
    "chinelo-rosa": (chinelo, "#cfdcec", "#ec3f8c", "#c81e6a", "#f77fb2", 6),
    "flatform-jeans": (flatform, "#f3d3df", "#7f9cc4", "#c3d1e6", "#dde6f3", 9),
    "flatform-preto": (flatform, "#d8dcd3", "#1c1a1f", "#d9d6d2", "#f7f5f2", 5),
    "slide-lilas": (slide, "#f4e3a6", "#a98bd6", "#8566b8", "#c6b0e6", 7),
    "cruzado-vermelho": (cruzado, "#e9d5dc", "#d5303c", "#a81d2a", "#eb8a86", 8),
    "sapatilha-preta": (sapatilha, "#f0a9c4", "#201d24", "#48424f", "#d9c3b0", 6),
    "sapatilha-nude": (sapatilha, "#b9d3cc", "#dba58c", "#b97c63", "#f3dccd", 9),
    "rasteira-caramelo": (rasteira, "#dfe3ea", "#a65a2a", "#8a4720", "#dca777", 7),
    "babuche-menta": (babuche, "#f5cfc2", "#7cc7ad", "#4f9d83", "#a9dfca", 8),
    "tenis-branco": (tenis, "#a9bfe0", "#ffffff", "#d5dae2", "#eef0f4", 6),
}

if __name__ == "__main__":
    SAIDA.mkdir(parents=True, exist_ok=True)
    for nome, args in EXEMPLOS.items():
        (SAIDA / f"{nome}.svg").write_text(par(*args), encoding="utf-8")
    print(len(EXEMPLOS), "desenhos")
