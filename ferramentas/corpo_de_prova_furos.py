"""Corpo de prova de furos: colunas iguais às do projeto, cada uma com um furo diferente, e o valor gravado no piso.

Serve para escolher, com a peça e o parafuso (ou pino) reais, o furo que funciona nesta impressora e neste material:
furo-guia de parafuso, furo de pino, furo de inserto. Furos redondos ("2.4") ou sextavados ("H2.5", a medida entre
faces: o parafuso só abre rosca nas 6 faces e os cantos aliviam o plástico).

    python corpo_de_prova_furos.py saida.stl 2.2 2.3 2.4 2.5
    python corpo_de_prova_furos.py saida.stl 2.6 2.7 H2.4 H2.5 --coluna 6 --altura 6.5 --fundo 6 --piso 2

Precisa de trimesh e manifold3d (pip install trimesh manifold3d). Imprima com o mesmo perfil e a mesma orientação da
peça final. Anote o resultado (as palavras de quem testou) como calibração da máquina no Notion.
Origem: projeto "case pi", 02 e 03/12/2026 (o redondo de 2,5 entrou com força; o sextavado de 2,5 foi o melhor).
"""
import argparse
import math

import trimesh

SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc",
       "8": "abcdefg", "9": "abcdfg", "H": "bcefg"}


def glyph_rects(text, h, w, t, gap):
    """Texto de 7 segmentos como retângulos (u0, v0, u1, v1), u ao longo da linha e v para cima."""
    out, u = [], 0.0
    for ch in text:
        if ch in SEG:
            r = {"a": (0, h - t, w, h), "d": (0, 0, w, t), "g": (0, (h - t) / 2, w, (h + t) / 2),
                 "f": (0, h / 2, t, h), "e": (0, 0, t, h / 2), "b": (w - t, h / 2, w, h), "c": (w - t, 0, w, h / 2)}
            out += [(u + a, b, u + c, d) for a, b, c, d in (r[s] for s in SEG[ch])]
            u += w + gap
        elif ch == ".":
            out.append((u, 0, u + t, t))
            u += t + gap
        else:
            raise ValueError("caractere sem desenho: %r" % ch)
    return out, u - gap


def cyl(r, z0, z1, sections=128):
    m = trimesh.creation.cylinder(radius=r, height=z1 - z0, sections=sections)
    m.apply_translation((0, 0, (z0 + z1) / 2))
    return m


def box(x0, y0, z0, x1, y1, z1):
    m = trimesh.creation.box(extents=(x1 - x0, y1 - y0, z1 - z0))
    m.apply_translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    return m


def hole(spec, z0, z1):
    if spec.startswith("H"):   # sextavado: a medida entre faces; vértices a medida/√3, dois deles em ±y
        m = cyl(float(spec[1:]) / math.sqrt(3), z0, z1, sections=6)
        m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(30), (0, 0, 1)))
        return m
    return cyl(float(spec) / 2, z0, z1)


def build(specs, coluna=6.0, altura=6.5, fundo=6.0, piso=2.0, passo=13.0):
    h, w, t, gap, depth = 4.0, 2.6, 0.8, 0.8, 0.6      # rótulos: traço de 0,8 e 0,6 de fundo (aparecem na mesa)
    top = piso + altura
    xs = [i * passo for i in range(len(specs))]
    floor = box(-coluna / 2 - 3.5, -11.5, 0, xs[-1] + coluna / 2 + 3.5, coluna / 2 + 1.5, piso)
    posts = [cyl(coluna / 2, piso - 0.1, top).apply_translation((x, 0, 0)) for x in xs]
    solid = trimesh.boolean.union([floor] + posts, engine="manifold")
    cuts = [hole(s, top - fundo, top + 1).apply_translation((x, 0, 0)) for x, s in zip(xs, specs)]
    for x, s in zip(xs, specs):
        rects, length = glyph_rects(s, h, w, t, gap)
        cuts += [box(x - length / 2 + u0, -7.5 - h / 2 + v0, piso - depth, x - length / 2 + u1, -7.5 - h / 2 + v1,
                     piso + 0.3) for u0, v0, u1, v1 in rects]
    return trimesh.boolean.difference([solid] + cuts, engine="manifold")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("saida")
    ap.add_argument("furos", nargs="+", help='Ø dos furos redondos ("2.4") ou sextavados entre faces ("H2.5")')
    ap.add_argument("--coluna", type=float, default=6.0, help="Ø da coluna")
    ap.add_argument("--altura", type=float, default=6.5, help="altura da coluna acima do piso")
    ap.add_argument("--fundo", type=float, default=6.0, help="fundura do furo a partir do topo da coluna")
    ap.add_argument("--piso", type=float, default=2.0)
    a = ap.parse_args()
    if a.fundo > a.altura:
        ap.error("o furo passaria do piso: fundo > altura")
    m = build(a.furos, a.coluna, a.altura, a.fundo, a.piso)
    if not m.is_watertight:
        raise SystemExit("malha aberta: confira as medidas")
    m.export(a.saida)
    lo, hi = m.bounds
    print("gravado %s: %d colunas, %.1f x %.1f x %.1f mm, %.0f mm3" % (a.saida, len(a.furos), *(hi - lo), m.volume))


if __name__ == "__main__":
    main()
