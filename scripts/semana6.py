"""Gera as 7 artes da semana 6 (037-043) do @simplificandoexatas02 (1080x1350 JPEG).

Reaproveita o estilo de semana1.py/semana5.py. Uso: python3 scripts/semana6.py posts/
Inclui checagem de glifos e de margens: aborta se algo faltar ou estourar.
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



def matriz(d, x, y, linhas, font, fill, passo_x=90, passo_y=70, barras=False):
    """Desenha uma matriz com colchetes; (x, y) é o canto superior esquerdo."""
    n = len(linhas[0])
    larg = passo_x * n + 20
    alt = passo_y * len(linhas) + 10
    for bx, s in ((x, 1), (x + larg, -1)):
        d.line([(bx, y), (bx, y + alt)], fill=fill, width=5)
        if not barras:
            d.line([(bx, y), (bx + 18 * s, y)], fill=fill, width=5)
            d.line([(bx, y + alt), (bx + 18 * s, y + alt)], fill=fill, width=5)
    for i, row in enumerate(linhas):
        for j, v in enumerate(row):
            ctext(d, v, y + 8 + i * passo_y, font, fill, x + 10 + passo_x * j + passo_x / 2)




# 037 — FUNDAMENTAL — Macete: soma dos ângulos internos de um polígono
def p037():
    img, d, y = base("FUNDAMENTAL", "Ângulos internos\nde um polígono")
    card(d, [70, y, 1010, y + 120], fill=(40, 62, 104))
    ctext(d, "S = (n − 2) × 180°", y + 26, MB(56), ACC)
    ctext(d, "n = número de lados", y + 130, R(32), MUTED)
    ty = y + 190
    # cabeçalho
    d.text((110, ty), "Polígono", font=B(32), fill=BLUE)
    d.text((470, ty), "n", font=B(32), fill=BLUE)
    d.text((640, ty), "Soma S", font=B(32), fill=BLUE)
    ty += 54
    for nome, n in (("Triângulo", 3), ("Quadrilátero", 4), ("Pentágono", 5), ("Hexágono", 6)):
        card(d, [70, ty, 1010, ty + 76])
        d.text((110, ty + 16), nome, font=R(36), fill=WHITE)
        d.text((462, ty + 16), str(n), font=MB(36), fill=WHITE)
        d.text((640, ty + 16), f"({n} − 2) × 180° = {(n - 2) * 180}°", font=M(32), fill=GREEN)
        ty += 86
    card(d, [70, ty + 6, 1010, ty + 176], fill=(30, 70, 60))
    ctext(d, "Por quê? De um vértice saem", ty + 22, R(32), WHITE)
    ctext(d, "n − 2 triângulos, cada um com 180°.", ty + 66, M(32), WHITE)
    ctext(d, "Regular? Cada ângulo = S ÷ n (hexágono: 120°)", ty + 116, M(30), ACC)
    save(img, "037-angulos-internos-poligono.jpg")


# 038 — MÉDIO — Determinante passo a passo (2x2 e regra de Sarrus)
def p038():
    img, d, y = base("MÉDIO", "Determinante:\npasso a passo")
    card(d, [70, y, 1010, y + 230])
    d.text((110, y + 16), "Ordem 2: principal menos secundária", font=B(34), fill=BLUE)
    matriz(d, 130, y + 80, [["3", "2"], ["1", "4"]], MB(44), WHITE, passo_x=80, passo_y=60, barras=True)
    d.text((340, y + 110), "= 3 · 4 − 2 · 1 = 12 − 2 = 10", font=M(38), fill=GREEN)
    ty = y + 250
    card(d, [70, ty, 1010, ty + 520])
    d.text((110, ty + 16), "Ordem 3: regra de Sarrus", font=B(34), fill=BLUE)
    matriz(d, 130, ty + 80, [["1", "2", "3"], ["0", "1", "4"], ["5", "6", "0"]], MB(42), WHITE, passo_x=74, passo_y=58, barras=True)
    d.text((440, ty + 84), "Repita as 2 primeiras", font=R(30), fill=MUTED)
    d.text((440, ty + 126), "colunas à direita e", font=R(30), fill=MUTED)
    d.text((440, ty + 168), "multiplique as diagonais.", font=R(30), fill=MUTED)
    ly = ty + 290
    d.text((110, ly), "↘ 1·1·0 + 2·4·5 + 3·0·6 = 40", font=M(36), fill=WHITE)
    d.text((110, ly + 64), "↙ 3·1·5 + 1·4·6 + 2·0·0 = 39", font=M(36), fill=WHITE)
    d.text((110, ly + 140), "det = 40 − 39 = 1", font=MB(46), fill=ACC)
    save(img, "038-determinante-sarrus.jpg")


# 039 — SUPERIOR — Integral por substituição passo a passo
def p039():
    img, d, y = base("SUPERIOR", "Integral por\nsubstituição")
    card(d, [70, y, 1010, y + 100], fill=(40, 62, 104))
    d.text((110, y + 26), "Exemplo:", font=B(38), fill=ACC)
    d.text((330, y + 24), "∫ 2x · cos(x²) dx", font=MB(44), fill=WHITE)
    passos = [
        ("1. Escolha o u (a função de dentro)", "u = x²"),
        ("2. Derive o u", "du = 2x dx"),
        ("3. Substitua e integre", "∫ cos u du = sen u + C"),
        ("4. Volte para x", "sen(x²) + C"),
    ]
    ty = y + 116
    for tit, conta in passos:
        card(d, [70, ty, 1010, ty + 124])
        d.text((110, ty + 12), tit, font=B(34), fill=BLUE)
        d.text((110, ty + 64), conta, font=M(40), fill=WHITE)
        ty += 136
    ctext(d, "Confira: derivando sen(x²), volta 2x · cos(x²)", ty + 6, M(30), GREEN)
    save(img, "039-integral-substituicao.jpg")


# 040 — MÉDIO — Desafio: equação exponencial
def p040():
    img, d, y = base("MÉDIO", "Desafio: equação\nexponencial")
    card(d, [70, y, 1010, y + 290])
    ctext(d, "Qual é o valor de x?", y + 40, B(46), WHITE)
    ctext(d, "2ˣ⁺¹ = 32", y + 140, MB(80), ACC)
    opcoes(d, y + 330, ["A) 3", "B) 4", "C) 5", "D) 16"])
    ctext(d, "Dica: escreva 32 como potência de 2", 1110, R(36), MUTED)
    ctext(d, "Responda nos comentários!", 1166, R(34), MUTED)
    save(img, "040-desafio-equacao-exponencial.jpg")


# 041 — FUNDAMENTAL — Tabela: propriedades da potenciação
def p041():
    img, d, y = base("FUNDAMENTAL", "Propriedades das\npotências")
    linhas = [("aᵐ · aⁿ = aᵐ⁺ⁿ", "2³ · 2² = 2⁵ = 32"),
              ("aᵐ ÷ aⁿ = aᵐ⁻ⁿ", "5⁴ ÷ 5² = 5² = 25"),
              ("(aᵐ)ⁿ = aᵐ·ⁿ", "(3²)³ = 3⁶ = 729"),
              ("(a · b)ⁿ = aⁿ · bⁿ", "(2 · 5)² = 4 · 25 = 100"),
              ("a⁰ = 1", "7⁰ = 1"),
              ("a⁻ⁿ = 1 / aⁿ", "2⁻³ = 1 / 8")]
    ty = y - 10
    d.text((100, ty), "Regra", font=B(32), fill=BLUE)
    d.text((560, ty), "Exemplo", font=B(32), fill=BLUE)
    ty += 54
    for a, b in linhas:
        card(d, [70, ty, 1010, ty + 96])
        d.text((100, ty + 22), a, font=MB(40), fill=WHITE)
        d.text((560, ty + 24), b, font=M(36), fill=ACC)
        ty += 108
    ctext(d, "Em todas as regras, considere a ≠ 0", ty + 6, M(32), MUTED)
    save(img, "041-propriedades-potencias.jpg")


# 042 — SUPERIOR — Desafio: série geométrica
def p042():
    img, d, y = base("SUPERIOR", "Desafio: soma\ninfinita")
    card(d, [70, y, 1010, y + 290])
    ctext(d, "Quanto vale a soma infinita?", y + 40, B(46), WHITE)
    ctext(d, "1/2 + 1/4 + 1/8 + 1/16 + ⋯", y + 150, MB(58), ACC)
    opcoes(d, y + 330, ["A) 1/2", "B) 1", "C) 2", "D) ∞"])
    ctext(d, "Dica: é uma série geométrica", 1110, R(36), MUTED)
    ctext(d, "Responda nos comentários!", 1166, R(34), MUTED)
    save(img, "042-desafio-serie-geometrica.jpg")


# 043 — MÉDIO — Equação da circunferência (resumo em 1 imagem)
def p043():
    img, d, y = base("MÉDIO", "Equação da\ncircunferência")
    card(d, [70, y, 1010, y + 180], fill=(40, 62, 104))
    ctext(d, "(x − a)² + (y − b)² = r²", y + 26, MB(54), ACC)
    ctext(d, "centro C(a, b)   ·   raio r", y + 110, M(36), WHITE)
    ty = y + 200
    card(d, [70, ty, 1010, ty + 430])
    d.text((110, ty + 16), "Exemplo: ache o centro e o raio", font=B(34), fill=BLUE)
    d.text((110, ty + 72), "x² + y² − 4x + 6y − 12 = 0", font=MB(40), fill=WHITE)
    d.text((110, ty + 140), "Completando quadrados:", font=R(32), fill=MUTED)
    d.text((110, ty + 186), "(x − 2)² + (y + 3)² = 12 + 4 + 9", font=M(38), fill=WHITE)
    d.text((110, ty + 244), "(x − 2)² + (y + 3)² = 25", font=M(38), fill=WHITE)
    d.text((110, ty + 320), "Centro (2, −3)   ·   raio 5", font=MB(42), fill=GREEN)
    ty += 450
    ctext(d, "Macete (se x² e y² têm coeficiente 1):", ty + 4, M(32), MUTED)
    ctext(d, "a = −(coef. de x) ÷ 2   ·   b = −(coef. de y) ÷ 2", ty + 48, M(30), MUTED)
    save(img, "043-equacao-circunferencia.jpg")


for f in (p037, p038, p039, p040, p041, p042, p043):
    f()
print("ok")
