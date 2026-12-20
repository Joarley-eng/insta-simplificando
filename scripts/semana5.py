"""Gera as 7 artes da semana 5 (030-036) do @simplificandoexatas02 (1080x1350 JPEG).

Reaproveita o estilo de semana1.py/semana4.py. Uso: python3 scripts/semana5.py posts/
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



def matriz(d, x, y, linhas, font, fill, passo_x=90, passo_y=70):
    """Desenha uma matriz com colchetes; (x, y) é o canto superior esquerdo."""
    n = len(linhas[0])
    larg = passo_x * n + 20
    alt = passo_y * len(linhas) + 10
    for bx, s in ((x, 1), (x + larg, -1)):
        d.line([(bx, y), (bx, y + alt)], fill=fill, width=5)
        d.line([(bx, y), (bx + 18 * s, y)], fill=fill, width=5)
        d.line([(bx, y + alt), (bx + 18 * s, y + alt)], fill=fill, width=5)
    for i, row in enumerate(linhas):
        for j, v in enumerate(row):
            ctext(d, v, y + 8 + i * passo_y, font, fill, x + 10 + passo_x * j + passo_x / 2)


# 030 — FUNDAMENTAL — Desafio: expressão numérica (ordem das operações)
def p030():
    img, d, y = base("FUNDAMENTAL", "Desafio: expressão\nnumérica")
    card(d, [70, y, 1010, y + 290])
    ctext(d, "Quanto vale a expressão abaixo?", y + 40, B(46), WHITE)
    ctext(d, "2 + 3 × 4² ÷ 6 − 1", y + 150, MB(64), ACC)
    opcoes(d, y + 330, ["A) 7", "B) 9", "C) 13", "D) 25"])
    ctext(d, "Dica: potência primeiro, depois × e ÷", 1110, M(36), MUTED)
    ctext(d, "Responda nos comentários!", 1166, R(34), MUTED)
    save(img, "030-desafio-expressao-numerica.jpg")


# 031 — MÉDIO — Macete de trigonometria no triângulo retângulo
def p031():
    img, d, y = base("MÉDIO", "Seno, cosseno e\ntangente: macete")
    # triângulo retângulo: ângulo reto em baixo à direita, α em baixo à esquerda
    ax, ay = 110, y + 330        # vértice do ângulo α
    bx, by = 470, y + 330        # ângulo reto
    cx_, cy_ = 470, y + 60       # topo
    d.polygon([(ax, ay), (bx, by), (cx_, cy_)], outline=WHITE, width=5)
    d.rectangle([bx - 32, by - 32, bx, by], outline=WHITE, width=3)
    d.arc([ax - 70, ay - 70, ax + 70, ay + 70], 323, 360, fill=ACC, width=4)
    d.text((ax + 78, ay - 52), "α", font=MB(38), fill=ACC)
    d.text((bx + 18, (by + cy_) / 2 - 24), "3", font=MB(44), fill=WHITE)
    d.text(((ax + bx) / 2 - 14, ay + 10), "4", font=MB(44), fill=WHITE)
    d.text(((ax + cx_) / 2 - 56, (ay + cy_) / 2 - 56), "5", font=MB(44), fill=WHITE)
    leg = [("oposto a α:", "3"), ("adjacente a α:", "4"), ("hipotenusa:", "5")]
    ly = y + 90
    for t, v in leg:
        d.text((580, ly), t, font=M(32), fill=MUTED)
        d.text((580, ly + 44), v, font=MB(40), fill=WHITE)
        ly += 96
    ty = y + 420
    card(d, [70, ty, 1010, ty + 100], fill=(40, 62, 104))
    ctext(d, "Macete: SOH  CAH  TOA", ty + 22, B(46), ACC)
    linhas = [("S O H", "sen α = oposto / hipotenusa", "= 3/5"),
              ("C A H", "cos α = adjacente / hipotenusa", "= 4/5"),
              ("T O A", "tg α = oposto / adjacente", "= 3/4")]
    ty += 116
    for sig, f, v in linhas:
        card(d, [70, ty, 1010, ty + 92])
        d.text((100, ty + 24), sig, font=B(36), fill=BLUE)
        d.text((240, ty + 26), f, font=M(32), fill=WHITE)
        d.text((980 - d.textlength(v, font=MB(36)), ty + 24), v, font=MB(36), fill=GREEN)
        ty += 104
    save(img, "031-macete-trigonometria-triangulo.jpg")


# 032 — SUPERIOR — Tabela de integrais imediatas
def p032():
    img, d, y = base("SUPERIOR", "Integrais imediatas:\ntabela para salvar")
    linhas = [("∫ xⁿ dx", "xⁿ⁺¹ / (n + 1) + C"),
              ("∫ 1/x dx", "ln|x| + C"),
              ("∫ eˣ dx", "eˣ + C"),
              ("∫ aˣ dx", "aˣ / ln a + C"),
              ("∫ sen x dx", "−cos x + C"),
              ("∫ cos x dx", "sen x + C"),
              ("∫ sec² x dx", "tg x + C"),
              ("∫ 1/(1 + x²) dx", "arctg x + C")]
    ty = y - 10
    for a, b in linhas:
        card(d, [70, ty, 1010, ty + 84])
        d.text((100, ty + 18), a, font=MB(38), fill=WHITE)
        d.text((980 - d.textlength(b, font=MB(38)), ty + 18), b, font=MB(38), fill=ACC)
        ty += 94
    ctext(d, "Na 1ª linha, n ≠ −1  ·  C = constante", ty + 6, M(32), MUTED)
    save(img, "032-tabela-integrais-imediatas.jpg")


# 033 — MÉDIO — Desafio: sistema linear (carros e motos)
def p033():
    img, d, y = base("MÉDIO", "Desafio: carros\ne motos")
    card(d, [70, y, 1010, y + 290])
    ctext(d, "Num estacionamento há", y + 30, B(46), WHITE)
    ctext(d, "20 veículos (carros e motos)", y + 92, B(46), WHITE)
    ctext(d, "e 64 rodas no total.", y + 154, B(46), WHITE)
    ctext(d, "Quantas são as motos?", y + 216, B(46), ACC)
    opcoes(d, y + 330, ["A) 6", "B) 8", "C) 10", "D) 12"])
    ctext(d, "Dica: monte um sistema com 2 equações", 1110, M(36), MUTED)
    ctext(d, "Responda nos comentários!", 1166, R(34), MUTED)
    save(img, "033-desafio-sistema-carros-motos.jpg")


# 034 — FUNDAMENTAL — Macete: multiplicar e dividir decimais por 10, 100, 1000
def p034():
    img, d, y = base("FUNDAMENTAL", "Decimais × 10, 100\ne 1000: macete")
    card(d, [70, y, 1010, y + 96], fill=(40, 62, 104))
    ctext(d, "Conte os zeros e ande com a vírgula!", y + 24, B(40), ACC)
    blocos = [("Multiplicar → vírgula para a DIREITA", GREEN,
               [("3,75 × 10", "37,5"), ("3,75 × 100", "375"), ("3,75 × 1000", "3.750")]),
              ("Dividir → vírgula para a ESQUERDA", BLUE,
               [("48,2 ÷ 10", "4,82"), ("48,2 ÷ 100", "0,482"), ("48,2 ÷ 1000", "0,0482")])]
    ty = y + 112
    for tit, cor, exs in blocos:
        card(d, [70, ty, 1010, ty + 300])
        d.text((110, ty + 20), tit, font=M(34), fill=cor)
        ey = ty + 86
        for a, b in exs:
            d.text((130, ey), a, font=MB(42), fill=WHITE)
            d.text((560, ey), "=", font=MB(42), fill=MUTED)
            d.text((640, ey), b, font=MB(42), fill=cor)
            ey += 70
        ty += 316
    ctext(d, "Faltou casa? Complete com zeros.", ty + 4, R(34), MUTED)
    save(img, "034-macete-decimais-10-100-1000.jpg")


# 035 — SUPERIOR — Derivada implícita passo a passo
def p035():
    img, d, y = base("SUPERIOR", "Derivada implícita\npasso a passo")
    card(d, [70, y, 1010, y + 100], fill=(40, 62, 104))
    d.text((110, y + 26), "Exemplo:", font=B(38), fill=ACC)
    d.text((330, y + 24), "x² + y² = 25", font=MB(44), fill=WHITE)
    passos = [
        ("1. Derive os dois lados em x", "2x + 2y · y′ = 0"),
        ("2. Isole a derivada", "y′ = −2x / 2y = −x / y"),
        ("3. Calcule no ponto (3, 4)", "y′ = −3/4"),
    ]
    ty = y + 116
    for tit, conta in passos:
        card(d, [70, ty, 1010, ty + 124])
        d.text((110, ty + 12), tit, font=B(34), fill=BLUE)
        d.text((110, ty + 64), conta, font=M(40), fill=WHITE)
        ty += 136
    card(d, [70, ty, 1010, ty + 170], fill=(30, 70, 60))
    ctext(d, "Por que 2y · y′?", ty + 16, MB(38), GREEN)
    ctext(d, "y depende de x: pela regra da cadeia,", ty + 68, R(32), WHITE)
    ctext(d, "a derivada de y² é 2y · y′.", ty + 112, M(32), WHITE)
    save(img, "035-derivada-implicita.jpg")


# 036 — MÉDIO — Média, moda e mediana (resumo em 1 imagem)
def p036():
    img, d, y = base("MÉDIO", "Média, moda e\nmediana")
    card(d, [70, y, 1010, y + 120])
    ctext(d, "Dados:  2, 3, 3, 5, 7, 10", y + 30, MB(50), ACC)
    itens = [
        ("Média", "soma ÷ quantidade", "30 ÷ 6 = 5"),
        ("Moda", "o valor que mais aparece", "3 (aparece 2 vezes)"),
        ("Mediana", "o valor do meio (em ordem)", "(3 + 5) ÷ 2 = 4"),
    ]
    ty = y + 140
    for nome, def_, ex in itens:
        card(d, [70, ty, 1010, ty + 180])
        d.text((110, ty + 14), nome, font=B(40), fill=BLUE)
        d.text((110, ty + 70), def_, font=R(34), fill=WHITE)
        d.text((110, ty + 118), "Ex.: " + ex, font=M(36), fill=GREEN)
        ty += 194
    ctext(d, "Quantidade par? A mediana é a média", ty + 4, R(32), MUTED)
    ctext(d, "dos dois valores do meio.", ty + 48, R(32), MUTED)
    save(img, "036-media-moda-mediana.jpg")


for f in (p030, p031, p032, p033, p034, p035, p036):
    f()
print("ok")
