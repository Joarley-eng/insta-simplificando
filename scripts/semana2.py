"""Gera as 7 artes da semana 2 (009-015) do @simplificandoexatas02 (1080x1350 JPEG).

Reaproveita o estilo de semana1.py. Uso: python3 scripts/semana2.py posts/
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


# 009 — MÉDIO — Bhaskara passo a passo
def p009():
    img, d, y = base("MÉDIO", "Bhaskara\npasso a passo")
    card(d, [70, y, 1010, y + 130])
    ctext(d, "x² − 5x + 6 = 0", y + 30, MB(68), ACC)
    passos = [
        ("1. Ache a, b e c", "a = 1    b = −5    c = 6"),
        ("2. Calcule o delta", "Δ = b² − 4ac = 25 − 24 = 1"),
        ("3. Use a fórmula", "x = (−b ± √Δ) / 2a = (5 ± 1) / 2"),
        ("4. Separe as raízes", "x₁ = 6/2 = 3    x₂ = 4/2 = 2"),
    ]
    ty = y + 160
    for tit, conta in passos:
        card(d, [70, ty, 1010, ty + 140])
        d.text((110, ty + 18), tit, font=B(36), fill=BLUE)
        d.text((110, ty + 74), conta, font=M(40), fill=WHITE)
        ty += 160
    ctext(d, "Confere: 3² − 5·3 + 6 = 0  ✓", ty + 10, M(38), GREEN)
    save(img, "009-bhaskara-passo-a-passo.jpg")


# 010 — FUNDAMENTAL — Macete da porcentagem
def p010():
    img, d, y = base("FUNDAMENTAL", "Macete da\nporcentagem")
    card(d, [70, y, 1010, y + 130])
    ctext(d, "Comece sempre pelos 10%", y + 38, B(46), ACC)
    ctext(d, "Exemplo com o número 80:", y + 165, R(36), MUTED)
    linhas = [
        ("10%", "divide por 10", "8"),
        ("5%", "metade dos 10%", "4"),
        ("1%", "divide por 100", "0,8"),
        ("20%", "dobro dos 10%", "16"),
        ("15%", "10% + 5% = 8 + 4", "12"),
    ]
    ty = y + 230
    for p, como, r in linhas:
        card(d, [70, ty, 1010, ty + 106])
        d.text((110, ty + 22), p, font=MB(50), fill=ACC)
        d.text((290, ty + 30), como, font=R(36), fill=WHITE)
        d.text((1010 - 50 - d.textlength(r, font=MB(50)), ty + 22), r, font=MB(50), fill=GREEN)
        ty += 122
    save(img, "010-macete-porcentagem.jpg")


# 011 — SUPERIOR — Tabela de derivadas
def p011():
    img, d, y = base("SUPERIOR", "Tabela de derivadas\npara salvar")
    card(d, [70, y, 1010, y + 90], fill=(40, 62, 104))
    ctext(d, "f(x)", y + 18, MB(46), ACC, 290)
    ctext(d, "f '(x)", y + 18, MB(46), ACC, 760)
    linhas = [("c  (constante)", "0"), ("xⁿ", "n · xⁿ⁻¹"), ("eˣ", "eˣ"),
              ("ln x", "1/x"), ("sen x", "cos x"), ("cos x", "−sen x")]
    ty = y + 108
    for f, df in linhas:
        card(d, [70, ty, 1010, ty + 92])
        ctext(d, f, ty + 18, M(46), WHITE, 290)
        ctext(d, "→", ty + 18, M(46), MUTED, 525)
        ctext(d, df, ty + 18, MB(46), GREEN, 760)
        ty += 106
    ctext(d, "Ex.: (3x² + sen x)' = 6x + cos x", ty + 8, M(38), MUTED)
    save(img, "011-tabela-derivadas.jpg")


# 012 — MÉDIO — Desafio probabilidade com dois dados
def p012():
    img, d, y = base("MÉDIO", "Desafio:\nprobabilidade")
    card(d, [70, y, 1010, y + 240])
    ctext(d, "Lançando 2 dados comuns,", y + 40, B(48), WHITE)
    ctext(d, "qual a chance de a soma", y + 100, B(48), WHITE)
    ctext(d, "dar exatamente 7?", y + 160 - 4, B(48), ACC)
    opcoes(d, y + 290, ["A) 1/12", "B) 7/36", "C) 1/6", "D) 1/36"])
    ctext(d, "Dica: são 6 × 6 = 36 resultados possíveis", 1110, M(36), MUTED)
    ctext(d, "Responda nos comentários!", 1166, R(34), MUTED)
    save(img, "012-desafio-dois-dados.jpg")


# 013 — FUNDAMENTAL — Áreas das figuras planas
def p013():
    img, d, y = base("FUNDAMENTAL", "Áreas das figuras\nplanas")
    linhas = [
        ("Quadrado", "A = ℓ · ℓ = ℓ²", "sq"),
        ("Retângulo", "A = b · h", "re"),
        ("Triângulo", "A = (b · h) / 2", "tr"),
        ("Trapézio", "A = (B + b) · h / 2", "tz"),
        ("Círculo", "A = π · r²", "ci"),
    ]
    ty = y
    for nome, form, ic in linhas:
        card(d, [70, ty, 1010, ty + 124])
        cx, cy = 140, ty + 62
        if ic == "sq":
            d.rectangle([cx - 34, cy - 34, cx + 34, cy + 34], outline=ACC, width=5)
        elif ic == "re":
            d.rectangle([cx - 44, cy - 28, cx + 44, cy + 28], outline=ACC, width=5)
        elif ic == "tr":
            d.polygon([(cx - 42, cy + 34), (cx + 42, cy + 34), (cx, cy - 38)], outline=ACC, width=5)
        elif ic == "tz":
            d.polygon([(cx - 46, cy + 32), (cx + 46, cy + 32), (cx + 24, cy - 32), (cx - 24, cy - 32)],
                      outline=ACC, width=5)
        else:
            d.ellipse([cx - 38, cy - 38, cx + 38, cy + 38], outline=ACC, width=5)
        d.text((220, ty + 14), nome, font=B(40), fill=BLUE)
        d.text((220, ty + 66), form, font=M(40), fill=WHITE)
        ty += 140
    ctext(d, "Ex.: triângulo de base 6 e altura 4", ty + 6, R(34), MUTED)
    ctext(d, "A = (6 · 4) / 2 = 12", ty + 52, M(36), GREEN)
    save(img, "013-areas-figuras-planas.jpg")


# 014 — SUPERIOR — Desafio de limite
def p014():
    img, d, y = base("SUPERIOR", "Desafio de\nCálculo 1")
    card(d, [70, y, 1010, y + 250])
    # lim com x→3 embaixo, fração ao lado
    lx = 220
    d.text((lx, y + 70), "lim", font=MB(64), fill=WHITE)
    ctext(d, "x→3", y + 150, M(34), MUTED, lx + d.textlength("lim", font=MB(64)) / 2)
    fx = 640
    ctext(d, "x² − 9", y + 30, MB(64), ACC, fx)
    d.line([(fx - 160, y + 120), (fx + 160, y + 120)], fill=ACC, width=6)
    ctext(d, "x − 3", y + 136, MB(64), ACC, fx)
    ctext(d, "Quanto vale esse limite?", y + 290, B(50), WHITE)
    opcoes(d, y + 390, ["A) 0", "B) 3", "C) 6", "D) não existe"])
    ctext(d, "Dica: substituir direto dá 0/0... fatore!", 1166, M(34), MUTED)
    save(img, "014-desafio-limite.jpg")


# 015 — MÉDIO — Logaritmo em 1 imagem
def p015():
    img, d, y = base("MÉDIO", "Logaritmo\nem 1 imagem")
    card(d, [70, y, 1010, y + 220])
    ctext(d, "log₂ 8 = 3   ⇔   2³ = 8", y + 30, MB(58), ACC)
    ctext(d, "o logaritmo é o EXPOENTE que a base", y + 112, R(34), WHITE)
    ctext(d, "precisa ter para chegar no número", y + 152, R(34), WHITE)
    props = [
        ("Produto vira soma", "log(a · b) = log a + log b"),
        ("Divisão vira subtração", "log(a / b) = log a − log b"),
        ("Expoente vai para a frente", "log(aⁿ) = n · log a"),
    ]
    ty = y + 250
    for t, f in props:
        card(d, [70, ty, 1010, ty + 136])
        d.text((110, ty + 16), t, font=B(36), fill=BLUE)
        d.text((110, ty + 70), f, font=M(42), fill=WHITE)
        ty += 152
    ctext(d, "Valem em qualquer base, com a > 0 e b > 0", ty + 4, M(34), MUTED)
    save(img, "015-logaritmo-resumo.jpg")


for f in (p009, p010, p011, p012, p013, p014, p015):
    f()
print("ok")
