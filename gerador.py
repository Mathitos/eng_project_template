"""Gerador paramétrico do projeto: parâmetros no topo, layout() e geometry_checks() em Python puro (sem CAD).

Troque o nome do arquivo e os parâmetros pelos do projeto. A parte que desenha no CAD (build_*() e report(), por
exemplo pelo MCP do Fusion) entra aqui embaixo, e as contas ficam sempre em Python puro, para os testes rodarem sem o
CAD aberto.

Padrões que já se pagaram no projeto "case pi" (veja docs/licoes.md):
- toda conferência tem nome, valor, limite, tipo ("min" ou "max") e o código da decisão (D-0xx) que ela protege;
- toda saliência de encaixe tem largura >= 2 perímetros nas duas direções do plano da camada (L-02);
- folga de encaixe medida no perfil fatiado, camada a camada, não só por eixo (L-01);
- alturas e fundos em camada inteira (off_layer);
- presets (dicts de parâmetros) refazem versões antigas, para os testes de regressão.
"""
import math

# ---------- impressão (os números medidos da máquina ficam no Notion; aqui, os que o projeto usa) ----------
LAYER = 0.2                  # altura de camada
LINE_W = 0.42                # largura da linha externa
CHECK_MIN_RIB = 0.8          # 2 perímetros: a saliência mais fina que imprime com medida (L-02)
CHECK_FIT_MIN = 0.15         # folga mínima de encaixe deslizante, por lado
CHECK_PIN_FIT_MIN = 0.25     # folga de desenho de um pino no perfil fatiado (o furo vertical ainda fecha ~0,1 por lado)

# ---------- exemplo: um pino em losango cortado num furo redondo (D-034 do case pi) ----------
PIN_DIAG = 3.0               # diagonal do losango
PIN_FLAT = 0.8               # largura dos planos de cima e de baixo (2 perímetros)
PIN_Z = 6.5                  # centro do pino (altura na impressão)
HOLE_D = 3.6                 # furo redondo que recebe o pino
RIB_W = (0.8, 0.8)           # exemplo de nervura: larguras nas duas direções do plano da camada

PRESET_EXEMPLO_RUIM = dict(RIB_W=(0.8, 0.7), HOLE_D=3.4)   # uma versão antiga, para o teste de regressão


def off_layer(*zs, layer=None):
    """O quanto a medida mais fora de camada inteira foge dela (0 quando todas caem em camada inteira)."""
    layer = layer or LAYER
    return max(abs(z / layer - round(z / layer)) * layer for z in zs)


def pin_profile(uc=0.0, vc=None):
    """Perfil (u, v) do pino: losango de PIN_DIAG cortado onde a largura chega a PIN_FLAT. v é a altura na impressão."""
    vc = PIN_Z if vc is None else vc
    a, f = PIN_DIAG / 2, PIN_FLAT / 2
    h = a - f
    return [(uc - a, vc), (uc - f, vc - h), (uc + f, vc - h), (uc + a, vc), (uc + f, vc + h), (uc - f, vc + h)]


def chord(poly, v):
    """(u mínimo, u máximo) de um polígono convexo na altura v, ou None fora dele."""
    us = []
    n = len(poly)
    for i in range(n):
        (u0, v0), (u1, v1) = poly[i], poly[(i + 1) % n]
        if (v0 - v) * (v1 - v) <= 0 and v0 != v1:
            us.append(u0 + (u1 - u0) * (v - v0) / (v1 - v0))
    return (min(us), max(us)) if us else None


def sliced_corners(poly, layer=None):
    """Os cantos do perfil como o fatiador imprime: cada camada com o corte do meio da sua altura, na camada inteira."""
    layer = layer or LAYER
    vs = [p[1] for p in poly]
    k = int(math.floor(min(vs) / layer + 1e-6))
    out = []
    while k * layer < max(vs) - 1e-6:
        v0, v1 = k * layer, (k + 1) * layer
        c = chord(poly, (v0 + v1) / 2)
        if c:
            out += [(c[0], v0), (c[1], v0), (c[0], v1), (c[1], v1)]
        k += 1
    return out


def fit_clearance(poly, centre, r, layer=None):
    """Folga real de um perfil num furo redondo de raio r: o raio menos a maior distância de um canto fatiado (L-01)."""
    return r - max(math.hypot(u - centre[0], v - centre[1]) for u, v in sliced_corners(poly, layer))


def layer_widths(poly, layer=None):
    """Largura de cada camada impressa do perfil (o corte do meio da altura)."""
    layer = layer or LAYER
    return [c[3][0] - c[0][0] for c in zip(*[iter(sliced_corners(poly, layer))] * 4)]


def layout():
    """As coordenadas do projeto, em Python puro (o CAD e as conferências leem daqui)."""
    return dict(pin=pin_profile(0.0, PIN_Z), hole=((0.0, PIN_Z), HOLE_D / 2))


def geometry_checks(L=None):
    """[{name, value, limit, kind, status, id}] — 'fail' quando o valor passa do limite. Python puro."""
    L = L or layout()
    out = []

    def add(name, value, limit, kind, ident):
        ok = value >= limit - 1e-9 if kind == "min" else value <= limit + 1e-9
        out.append(dict(name=name, value=value, limit=limit, kind=kind, status="ok" if ok else "fail", id=ident))

    centre, r = L["hole"]
    add("pin fit in its hole, pin as sliced", fit_clearance(L["pin"], centre, r), CHECK_PIN_FIT_MIN, "min", "D-000")
    add("joint features at least 2 perimeters wide", min(min(RIB_W), min(layer_widths(L["pin"]))), CHECK_MIN_RIB,
        "min", "D-000")
    a, f = PIN_DIAG / 2, PIN_FLAT / 2
    add("pin flats on whole layers", off_layer(PIN_Z - (a - f), PIN_Z + (a - f)), 0.001, "max", "D-000")
    return out
