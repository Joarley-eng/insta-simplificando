"""Gera as 7 artes da semana 3 (016-022) do @simplificandoexatas02 (1080x1350 JPEG).

Reaproveita o estilo de semana1.py/semana2.py. Uso: python3 scripts/semana3.py posts/
Inclui checagem de glifos: aborta se algum caractere não existir na fonte usada.
"""
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
import os, sys

OUT = sys.argv[1]
W, H = 1080, 1350
G = "/usr/share/fonts/truetype/google-fonts/"
DJ = "/usr/share/fonts/truetype/dejavu/"
_cmaps = {}


def _font(path, s):
    f = ImageFont.truetype(path, s)
    if path not in _cmaps:
        _cmaps[path] = set(TTFont(path).getBestCmap().keys())
    f._cmap_path = path
    return f


B = lambda s: _font(G + "Poppins-Bold.ttf", s)
R = lambda s: _font(G + "Poppins-Regular.ttf", s)
M = lambda s: _font(DJ + "DejaVuSans.ttf", s)       # matemática
MB = lambda s: _font(DJ + "DejaVuSans-Bold.ttf", s)

BG = (14, 27, 51); GRID = (22, 38, 68); ACC = (255, 196, 0)
WHITE = (245, 245, 240); MUTED = (150, 168, 198); CARD = (24, 42, 74)
GREEN = (80, 200, 120); RED = (240, 90, 90); BLUE = (90, 160, 255)
NIVEL = {"FUNDAMENTAL": (80, 200, 120), "MÉDIO": (90, 160, 255), "SUPERIOR": (200, 120, 255)}
LARGURA_MAX = []  # (texto, x0, x1) para checar estouro


class D(ImageDraw.ImageDraw):
    def text(self, xy, text, font=None, fill=None, **kw):
        cm = _cmaps[font._cmap_path]
        falt = [c for c in text if ord(c) not in cm and c not in " \n"]
        if falt:
            raise SystemExit(f"GLIFO FALTANDO {falt!r} em {text!r} ({font._cmap_path})")
        x0, y0, x1, y1 = self.textbbox(xy, text, font=font)
        if x0 < 40 or x1 > W - 40 or y1 > H - 10:
            raise SystemExit(f"TEXTO FORA DA MARGEM: {text!r} bbox={x0, y0, x1, y1}")
        super().text(xy, text, font=font, fill=fill, **kw)


def base(nivel, titulo):
    img = Image.new("RGB", (W, H), BG)
    d = D(img)
    for x in range(0, W, 54):
        d.line([(x, 0), (x, H)], fill=GRID)
    for y in range(0, H, 54):
        d.line([(0, y), (W, y)], fill=GRID)
    c = NIVEL[nivel]
    f = B(30)
    w = d.textlength(nivel, font=f)
    d.rounded_rectangle([70, 70, 70 + w + 48, 126], 28, fill=c)
    d.text((94, 76), nivel, font=f, fill=BG)
    y = 160
    for linha in titulo.split("\n"):
        d.text((70, y), linha, font=B(64), fill=WHITE)
        y += 82
    d.rectangle([70, y + 14, 230, y + 22], fill=ACC)
    d.line([(70, 1240), (1010, 1240)], fill=CARD, width=2)
    d.text((70, 1262), "SIMPLIFICANDO EXATAS", font=B(30), fill=ACC)
    h = "@simplificandoexatas02"
    d.text((1010 - d.textlength(h, font=R(30)), 1262), h, font=R(30), fill=MUTED)
    return img, d, y + 60


def ctext(d, text, y, font, fill, cx=W / 2):
    d.text((cx - d.textlength(text, font=font) / 2, y), text, font=font, fill=fill)


def card(d, box, fill=CARD):
    d.rounded_rectangle(box, 28, fill=fill)


def save(img, nome):
    img.save(os.path.join(OUT, nome), "JPEG", quality=92)


def opcoes(d, y, opts):
    for i, o in enumerate(opts):
        cx = 70 + (i % 2) * 480
        cy = y + (i // 2) * 150
        card(d, [cx, cy, cx + 460, cy + 120])
        ctext(d, o, cy + 30, MB(50), WHITE, cx + 230)


# 016 — FUNDAMENTAL — MMC passo a passo
def p016():
    img, d, y = base("FUNDAMENTAL", "MMC\npasso a passo")
    card(d, [70, y, 1010, y + 110])
    ctext(d, "MMC(12, 18) = ?", y + 22, MB(56), ACC)
    rows = [("12", "18", "2"), ("6", "9", "2"), ("3", "9", "3"), ("1", "3", "3"), ("1", "1", "")]
    ty = y + 130
    card(d, [70, ty, 1010, ty + 40 + 76 * len(rows)])
    d.line([(600, ty + 30), (600, ty + 10 + 76 * len(rows))], fill=MUTED, width=4)
    for i, (a, b, p) in enumerate(rows):
        ry = ty + 22 + i * 76
        ctext(d, a, ry, MB(52), WHITE, 360)
        ctext(d, b, ry, MB(52), WHITE, 500)
        if p:
            ctext(d, p, ry, MB(52), ACC, 700)
    d.text((780, ty + 22 + 76 * 3 + 8), "o 1 desce", font=R(30), fill=MUTED)
    ty += 60 + 76 * len(rows)
    card(d, [70, ty, 1010, ty + 110], fill=(30, 70, 60))
    ctext(d, "MMC = 2 · 2 · 3 · 3 = 36", ty + 26, MB(52), GREEN)
    ctext(d, "Divida pelos primos até tudo virar 1.", ty + 140, R(34), WHITE)
    ctext(d, "Se um número não dividir, ele desce igual.", ty + 190, R(34), MUTED)
    save(img, "016-mmc-passo-a-passo.jpg")


# 017 — SUPERIOR — Regra da cadeia
def p017():
    img, d, y = base("SUPERIOR", "Regra da cadeia\npasso a passo")
    card(d, [70, y, 1010, y + 110])
    ctext(d, "[ f(g(x)) ]' = f '(g(x)) · g'(x)", y + 28, MB(48), ACC)
    ctext(d, "Exemplo:  h(x) = (3x² + 1)⁴", y + 140, MB(46), WHITE)
    passos = [
        ("1. Separe a de fora e a de dentro", "fora: u⁴      dentro: u = 3x² + 1"),
        ("2. Derive a de fora (dentro fica igual)", "4 · (3x² + 1)³"),
        ("3. Multiplique pela derivada de dentro", "4 · (3x² + 1)³ · 6x"),
    ]
    ty = y + 220
    for tit, conta in passos:
        card(d, [70, ty, 1010, ty + 140])
        d.text((110, ty + 18), tit, font=B(34), fill=BLUE)
        d.text((110, ty + 74), conta, font=M(40), fill=WHITE)
        ty += 160
    card(d, [70, ty, 1010, ty + 100], fill=(30, 70, 60))
    ctext(d, "h'(x) = 24x · (3x² + 1)³", ty + 22, MB(48), GREEN)
    save(img, "017-regra-da-cadeia.jpg")


# 018 — MÉDIO — Juros simples x compostos (tabela)
def p018():
    img, d, y = base("MÉDIO", "Juros simples ×\njuros compostos")
    card(d, [70, y, 1010, y + 96])
    ctext(d, "R$ 1.000 a 10% ao mês", y + 20, B(46), ACC)
    ty = y + 116
    card(d, [70, ty, 1010, ty + 80], fill=(40, 62, 104))
    cols = (210, 500, 820)
    for cx, t in zip(cols, ("Mês", "Simples", "Compostos")):
        ctext(d, t, ty + 16, B(38), ACC, cx)
    linhas = [("1", "1.100,00", "1.100,00"), ("2", "1.200,00", "1.210,00"),
              ("3", "1.300,00", "1.331,00"), ("4", "1.400,00", "1.464,10")]
    ty += 96
    for m, s, c in linhas:
        card(d, [70, ty, 1010, ty + 76])
        ctext(d, m, ty + 14, MB(42), WHITE, cols[0])
        ctext(d, s, ty + 14, MB(42), BLUE, cols[1])
        ctext(d, c, ty + 14, MB(42), GREEN, cols[2])
        ty += 90
    ty += 6
    card(d, [70, ty, 1010, ty + 150])
    d.text((110, ty + 22), "Simples:  M = C · (1 + i · t)", font=M(40), fill=BLUE)
    d.text((110, ty + 84), "Compostos:  M = C · (1 + i)ᵗ", font=M(40), fill=GREEN)
    ctext(d, "Nos compostos, o juro também rende juro!", ty + 172, R(34), MUTED)
    save(img, "018-juros-simples-compostos.jpg")


# 019 — FUNDAMENTAL — Desafio equação do 1º grau
def p019():
    img, d, y = base("FUNDAMENTAL", "Desafio:\nequação do 1º grau")
    card(d, [70, y, 1010, y + 240])
    ctext(d, "Pensei em um número,", y + 40, B(48), WHITE)
    ctext(d, "dobrei e somei 7. Deu 31.", y + 100, B(48), WHITE)
    ctext(d, "Em que número eu pensei?", y + 156, B(48), ACC)
    opcoes(d, y + 290, ["A) 10", "B) 12", "C) 14", "D) 19"])
    ctext(d, "Dica: escreva 2x + 7 = 31", 1110, M(36), MUTED)
    ctext(d, "Responda nos comentários!", 1166, R(34), MUTED)
    save(img, "019-desafio-equacao-1grau.jpg")


# 020 — MÉDIO — Arranjo, combinação ou permutação (resumo)
def p020():
    img, d, y = base("MÉDIO", "Arranjo, combinação\nou permutação?")
    itens = [
        ("Permutação", "Pₙ = n!", "Organiza TODOS os elementos", "Ex.: anagramas de AMOR → 4! = 24"),
        ("Arranjo", "A = n! / (n − p)!", "Escolhe p de n e a ordem IMPORTA", "Ex.: pódio com 5 atletas → 5·4·3 = 60"),
        ("Combinação", "C = n! / [p!(n − p)!]", "Escolhe p de n e a ordem NÃO importa", "Ex.: dupla entre 5 pessoas → C(5,2) = 10"),
    ]
    ty = y
    for nome, form, desc, ex in itens:
        card(d, [70, ty, 1010, ty + 176])
        d.text((110, ty + 16), nome, font=B(40), fill=BLUE)
        d.text((970 - d.textlength(form, font=MB(36)), ty + 22), form, font=MB(36), fill=ACC)
        d.text((110, ty + 74), desc, font=R(32), fill=WHITE)
        d.text((110, ty + 122), ex, font=M(32), fill=GREEN)
        ty += 192
    ty += 8
    card(d, [70, ty, 1010, ty + 150], fill=(40, 62, 104))
    ctext(d, "A ordem importa?", ty + 18, B(44), WHITE)
    ctext(d, "SIM → arranjo     NÃO → combinação", ty + 84, MB(40), ACC)
    save(img, "020-arranjo-combinacao-permutacao.jpg")


# 021 — SUPERIOR — Integração por partes (macete LIATE)
def p021():
    img, d, y = base("SUPERIOR", "Integração por partes:\no macete LIATE")
    card(d, [70, y, 1010, y + 110])
    ctext(d, "∫ u dv = u · v − ∫ v du", y + 24, MB(54), ACC)
    ctext(d, "Quem vira u? O que vem primeiro em:", y + 130, B(36), WHITE)
    liate = [("L", "Logarítmica", "ln x"), ("I", "Inversa trigonométrica", "arctg x"),
             ("A", "Algébrica", "x, x²"), ("T", "Trigonométrica", "sen x"), ("E", "Exponencial", "eˣ")]
    ty = y + 190
    for l, nome, ex in liate:
        card(d, [70, ty, 1010, ty + 60])
        d.text((110, ty + 8), l, font=MB(40), fill=ACC)
        d.text((180, ty + 10), nome, font=R(34), fill=WHITE)
        d.text((970 - d.textlength(ex, font=M(34)), ty + 10), ex, font=M(34), fill=MUTED)
        ty += 70
    ty += 10
    card(d, [70, ty, 1010, ty + 210])
    d.text((110, ty + 18), "Ex.: ∫ x · eˣ dx   (A vem antes de E)", font=M(34), fill=ACC)
    d.text((110, ty + 80), "u = x, du = dx;  dv = eˣ dx, v = eˣ", font=M(34), fill=WHITE)
    d.text((110, ty + 142), "= x · eˣ − ∫ eˣ dx = x · eˣ − eˣ + C", font=MB(34), fill=GREEN)
    save(img, "021-integracao-por-partes.jpg")


# 022 — MÉDIO — Desafio vértice da parábola
def p022():
    img, d, y = base("MÉDIO", "Desafio:\nfunção quadrática")
    card(d, [70, y, 1010, y + 240])
    ctext(d, "Qual é o vértice da parábola", y + 40, B(48), WHITE)
    ctext(d, "f(x) = x² − 4x + 3 ?", y + 120, MB(58), ACC)
    opcoes(d, y + 290, ["A) (2, −1)", "B) (−2, 15)", "C) (1, 0)", "D) (4, 3)"])
    ctext(d, "Dica: o x do vértice é −b / 2a", 1110, M(36), MUTED)
    ctext(d, "Responda nos comentários!", 1166, R(34), MUTED)
    save(img, "022-desafio-vertice-parabola.jpg")


for f in (p016, p017, p018, p019, p020, p021, p022):
    f()
print("ok")
