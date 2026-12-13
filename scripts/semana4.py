"""Gera as 7 artes da semana 4 (023-029) do @simplificandoexatas02 (1080x1350 JPEG).

Reaproveita o estilo de semana1.py/semana3.py. Uso: python3 scripts/semana4.py posts/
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


# 023 — FUNDAMENTAL — Critérios de divisibilidade (tabela para salvar)
def p023():
    img, d, y = base("FUNDAMENTAL", "Critérios de\ndivisibilidade")
    regras = [
        ("2", "Termina em 0, 2, 4, 6 ou 8", "Ex.: 348 termina em 8 ✓"),
        ("3", "Soma dos algarismos divisível por 3", "Ex.: 471 → 4 + 7 + 1 = 12 ✓"),
        ("4", "Dois últimos algarismos divisíveis por 4", "Ex.: 1.316 → 16 ÷ 4 = 4 ✓"),
        ("5", "Termina em 0 ou 5", "Ex.: 785 termina em 5 ✓"),
        ("6", "Divisível por 2 e por 3 ao mesmo tempo", "Ex.: 942 é par e 9 + 4 + 2 = 15 ✓"),
        ("9", "Soma dos algarismos divisível por 9", "Ex.: 3.519 → 3 + 5 + 1 + 9 = 18 ✓"),
        ("10", "Termina em 0", "Ex.: 2.730 termina em 0 ✓"),
    ]
    ty = y - 10
    for n, regra, ex in regras:
        card(d, [70, ty, 1010, ty + 104])
        d.ellipse([94, ty + 16, 166, ty + 88], fill=(40, 62, 104))
        ctext(d, n, ty + 22, MB(40 if len(n) == 1 else 34), ACC, 130)
        d.text((190, ty + 12), regra, font=B(31), fill=WHITE)
        d.text((190, ty + 58), ex, font=M(29), fill=GREEN)
        ty += 116
    save(img, "023-criterios-divisibilidade.jpg")


# 024 — SUPERIOR — Regra de L'Hôpital passo a passo
def lim(d, x, y, fs, fill):
    """Escreve 'lim' com 'x → 0' embaixo; devolve o x onde continuar."""
    d.text((x, y), "lim", font=M(fs), fill=fill)
    w = d.textlength("lim", font=M(fs))
    sub = "x→0"
    ws = d.textlength(sub, font=M(int(fs * 0.5)))
    d.text((x + w / 2 - ws / 2, y + fs * 1.15), sub, font=M(int(fs * 0.5)), fill=fill)
    return x + w + 18


def p024():
    img, d, y = base("SUPERIOR", "Regra de L'Hôpital\npasso a passo")
    card(d, [70, y, 1010, y + 112])
    ctext(d, "Deu 0/0 ou ∞/∞? Derive em cima", y + 10, B(38), WHITE)
    ctext(d, "e embaixo, separadamente.", y + 58, B(38), WHITE)
    ty = y + 126
    card(d, [70, ty, 1010, ty + 112], fill=(40, 62, 104))
    d.text((110, ty + 30), "Exemplo:", font=B(38), fill=ACC)
    xx = lim(d, 330, ty + 18, 46, WHITE)
    d.text((xx, ty + 18), "(1 − cos x) / x²", font=M(46), fill=WHITE)
    passos = [
        ("1. Substitua x = 0", "(1 − cos 0) / 0² = 0/0  → pode usar"),
        ("2. Derive em cima e embaixo", "sen x / (2x)  → ainda dá 0/0"),
        ("3. Derive de novo", "cos x / 2  → cos 0 / 2 = 1/2"),
    ]
    ty += 126
    for tit, conta in passos:
        card(d, [70, ty, 1010, ty + 124])
        d.text((110, ty + 12), tit, font=B(34), fill=BLUE)
        d.text((110, ty + 64), conta, font=M(38), fill=WHITE)
        ty += 136
    card(d, [70, ty, 1010, ty + 96], fill=(30, 70, 60))
    xx = lim(d, 300, ty + 14, 44, GREEN)
    d.text((xx, ty + 14), "(1 − cos x) / x² = 1/2", font=MB(44), fill=GREEN)
    ctext(d, "Atenção: não é a regra do quociente!", ty + 110, R(32), MUTED)
    save(img, "024-regra-de-lhopital.jpg")


# 025 — MÉDIO — Pitágoras: trios para decorar (macete)
def p025():
    img, d, y = base("MÉDIO", "Pitágoras: 4 trios\npara decorar")
    card(d, [70, y, 1010, y + 110])
    ctext(d, "a² = b² + c²   (a = hipotenusa)", y + 26, MB(46), ACC)
    trios = [("3, 4, 5", "9 + 16 = 25"), ("5, 12, 13", "25 + 144 = 169"),
             ("8, 15, 17", "64 + 225 = 289"), ("7, 24, 25", "49 + 576 = 625")]
    ty = y + 130
    for t, conta in trios:
        card(d, [70, ty, 1010, ty + 96])
        d.text((110, ty + 20), t, font=MB(48), fill=WHITE)
        d.text((970 - d.textlength(conta, font=M(40)), ty + 26), conta, font=M(40), fill=GREEN)
        ty += 110
    ty += 6
    card(d, [70, ty, 1010, ty + 170], fill=(40, 62, 104))
    ctext(d, "Múltiplos também valem!", ty + 18, B(40), WHITE)
    ctext(d, "6, 8, 10   ·   9, 12, 15   ·   10, 24, 26", ty + 90, MB(38), ACC)
    ctext(d, "Catetos 6 e 8? Hipotenusa 10, sem conta.", ty + 196, R(34), MUTED)
    save(img, "025-pitagoras-trios.jpg")


# 026 — FUNDAMENTAL — Desafio regra de três inversa
def p026():
    img, d, y = base("FUNDAMENTAL", "Desafio:\nregra de três")
    card(d, [70, y, 1010, y + 290])
    ctext(d, "4 pedreiros fazem um muro", y + 30, B(46), WHITE)
    ctext(d, "em 6 dias. Em quantos dias", y + 92, B(46), WHITE)
    ctext(d, "3 pedreiros, no mesmo ritmo,", y + 154, B(46), WHITE)
    ctext(d, "fazem o mesmo muro?", y + 216, B(46), ACC)
    opcoes(d, y + 330, ["A) 4,5 dias", "B) 5 dias", "C) 8 dias", "D) 9 dias"])
    ctext(d, "Dica: menos pedreiros → mais dias", 1110, M(36), MUTED)
    ctext(d, "Responda nos comentários!", 1166, R(34), MUTED)
    save(img, "026-desafio-regra-de-tres.jpg")


# 027 — MÉDIO — PG em 1 imagem (resumo)
def p027():
    img, d, y = base("MÉDIO", "Progressão\ngeométrica (PG)")
    card(d, [70, y, 1010, y + 150])
    ctext(d, "2, 6, 18, 54, ...", y + 18, MB(54), ACC)
    ctext(d, "razão:  q = 6 ÷ 2 = 3", y + 90, M(40), WHITE)
    itens = [
        ("Termo geral", "aₙ = a₁ · qⁿ⁻¹", "a₆ = 2 · 3⁵ = 486"),
        ("Soma dos n primeiros", "Sₙ = a₁ · (qⁿ − 1) / (q − 1)", "S₄ = 2 · (3⁴ − 1) / 2 = 80"),
        ("Soma infinita", "S∞ = a₁ / (1 − q)", "1 + 1/2 + 1/4 + ... = 2"),
    ]
    ty = y + 170
    for nome, form, ex in itens:
        card(d, [70, ty, 1010, ty + 206])
        d.text((110, ty + 18), nome, font=B(36), fill=BLUE)
        if nome == "Soma infinita":
            cond = "(só se −1 < q < 1)"
            d.text((970 - d.textlength(cond, font=M(32)), ty + 26), cond, font=M(32), fill=MUTED)
        d.text((110, ty + 80), form, font=MB(40), fill=WHITE)
        d.text((110, ty + 142), "Ex.: " + ex, font=M(34), fill=GREEN)
        ty += 222
    save(img, "027-progressao-geometrica.jpg")


# 028 — SUPERIOR — Desafio autovalores
def p028():
    img, d, y = base("SUPERIOR", "Desafio de\nÁlgebra Linear")
    card(d, [70, y, 1010, y + 350])
    ctext(d, "Quais são os autovalores", y + 26, B(48), WHITE)
    ctext(d, "da matriz", y + 86, B(48), WHITE)
    d.text((300, y + 210), "A =", font=MB(56), fill=ACC)
    matriz(d, 440, y + 170, [["2", "1"], ["1", "2"]], MB(56), ACC, passo_x=110, passo_y=80)
    d.text((740, y + 210), "?", font=MB(56), fill=WHITE)
    opcoes(d, y + 380, ["A) 1 e 3", "B) 2 e 2", "C) 0 e 4", "D) −1 e 3"])
    ctext(d, "Dica: resolva det(A − λI) = 0", 1110, M(36), MUTED)
    ctext(d, "Responda nos comentários!", 1166, R(34), MUTED)
    save(img, "028-desafio-autovalores.jpg")


# 029 — MÉDIO — Volumes dos sólidos (tabela para salvar)
def p029():
    img, d, y = base("MÉDIO", "Volumes dos sólidos:\ntabela para salvar")
    linhas = [("Cubo", "a³"), ("Paralelepípedo", "a · b · c"), ("Prisma", "Ab · h"),
              ("Cilindro", "π · r² · h"), ("Pirâmide", "Ab · h / 3"),
              ("Cone", "π · r² · h / 3"), ("Esfera", "4 · π · r³ / 3")]
    ty = y - 10
    for nome, f in linhas:
        card(d, [70, ty, 1010, ty + 84])
        d.text((110, ty + 18), nome, font=B(40), fill=WHITE)
        d.text((970 - d.textlength("V = " + f, font=MB(42)), ty + 20), "V = " + f, font=MB(42), fill=ACC)
        ty += 96
    ty += 4
    ctext(d, "Ab = área da base   h = altura   r = raio", ty, M(32), MUTED)
    ctext(d, "Pirâmide e cone: 1/3 do prisma e do cilindro", ty + 52, R(34), GREEN)
    ctext(d, "(com a mesma base e a mesma altura)", ty + 100, R(32), GREEN)
    save(img, "029-volumes-solidos.jpg")


for f in (p023, p024, p025, p026, p027, p028, p029):
    f()
print("ok")
