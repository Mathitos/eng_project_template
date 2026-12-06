"""Mede no G-code (Bambu Studio / Orca) o diâmetro com que o fatiador deixa furos verticais.

Para cada centro (x, y na mesa), pega a menor distância do centro até a linha extrudada, camada a camada, entre z0 e
z1, e estima o furo impresso: 2 × (menor raio da linha − meia largura da linha). Arcos G2/G3 são tratados como arcos
(com a correção de arco do fatiador, um furo redondo vira poucos arcos longos: a corda passaria pelo centro).

    python medir_furo_gcode.py <plate_N.gcode> <z0> <z1> <x,y> [<x,y> ...]

O furo físico sai ainda um pouco menor que esta estimativa (o plástico espalha para dentro): compare com uma peça de
teste e anote a diferença como calibração da máquina (no Notion, "Dados dos agentes").
Origem: projeto "case pi", 02/12/2026 (furo-guia de Ø2,2 que saiu com ~2,0; o G-code dava 2,18).
"""
import math
import re
import sys


def seg_dist(p, a, b):
    (ax, ay), (bx, by), (px, py) = a, b, p
    dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy
    t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / L2))
    return math.hypot(ax + t * dx - px, ay + t * dy - py)


def measure(path, z0, z1, centers, reach=3.5):
    x = y = z = 0.0
    feat, width = "", None
    res = {}   # (hole, z) -> (distance, feature, width)
    for line in open(path, encoding="utf-8", errors="ignore"):
        if line.startswith("; Z_HEIGHT:"):
            z = float(line.split(":")[1])
            continue
        if line.startswith("; FEATURE:"):
            feat = line.split(":", 1)[1].strip()
            continue
        if line.startswith("; LINE_WIDTH:"):
            width = float(line.split(":")[1])
            continue
        arc = line.startswith(("G2 ", "G3 "))
        if not (line.startswith(("G1 ", "G0 ")) or arc):
            continue
        m = dict(re.findall(r"([XYZEIJ])(-?[\d.]*\d)", line))
        nx, ny = float(m.get("X", x)), float(m.get("Y", y))
        if "Z" in m:
            z = float(m["Z"])
        if float(m.get("E", 0)) > 0 and z0 < z < z1:
            for i, c in enumerate(centers):
                if math.hypot(nx - c[0], ny - c[1]) > reach and math.hypot(x - c[0], y - c[1]) > reach:
                    continue
                if arc:
                    cx, cy = x + float(m.get("I", 0)), y + float(m.get("J", 0))
                    r = math.hypot(x - cx, y - cy)
                    if math.hypot(cx - c[0], cy - c[1]) < 0.3:
                        d = r - math.hypot(cx - c[0], cy - c[1])
                    else:
                        a0, a1 = math.atan2(y - cy, x - cx), math.atan2(ny - cy, nx - cx)
                        if line.startswith("G2") and a1 > a0:
                            a1 -= 2 * math.pi
                        if line.startswith("G3") and a1 < a0:
                            a1 += 2 * math.pi
                        d = min(math.hypot(cx + r * math.cos(a0 + (a1 - a0) * k / 40) - c[0],
                                           cy + r * math.sin(a0 + (a1 - a0) * k / 40) - c[1]) for k in range(41))
                else:
                    d = seg_dist(c, (x, y), (nx, ny))
                key = (i, round(z, 2))
                if key not in res or d < res[key][0]:
                    res[key] = (d, feat, width)
        x, y = nx, ny
    return res


def main(argv):
    path, z0, z1 = argv[0], float(argv[1]), float(argv[2])
    centers = [tuple(map(float, a.split(","))) for a in argv[3:]]
    res = measure(path, z0, z1, centers)
    for i, c in enumerate(centers):
        ks = sorted(k for k in res if k[0] == i)
        if not ks:
            print("furo %d em (%.2f, %.2f): nenhuma linha perto (centro ou z errados?)" % (i, *c))
            continue
        ds = sorted(res[k][0] for k in ks)
        ws = [res[k][2] for k in ks if res[k][2]]
        w = sorted(ws)[len(ws) // 2] if ws else 0.42
        med = ds[len(ds) // 2]
        print("furo %d em (%.2f, %.2f): %d camadas; raio da linha min %.3f, mediana %.3f; furo estimado Ø%.2f "
              "(no ponto mais fechado Ø%.2f)" % (i, c[0], c[1], len(ks), ds[0], med, 2 * (med - w / 2),
                                                 2 * (ds[0] - w / 2)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
