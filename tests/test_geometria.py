"""Conferências offline do gerador (sem CAD). Rode na raiz do projeto, antes de qualquer execução no CAD:

    python -m unittest discover -s tests -v

Dois tipos de teste, cada um apontando para uma decisão de docs/decisoes.md:
  - o projeto atual passa em todas as conferências e mantém as medidas de referência;
  - "regressão": volta um valor que já deu problema e confere que a conferência pega. Se um desses falhar, a guarda
    da decisão foi enfraquecida.
"""
import importlib
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def gen(**overrides):
    """O gerador com parâmetros trocados (um módulo novo a cada chamada)."""
    import gerador
    g = importlib.reload(gerador)
    for k, v in overrides.items():
        if not hasattr(g, k):
            raise KeyError("parâmetro desconhecido: %s" % k)
        setattr(g, k, v)
    return g


def failures(**overrides):
    return {c["name"] for c in gen(**overrides).geometry_checks() if c["status"] == "fail"}


class ProjetoAtual(unittest.TestCase):
    def test_passa_em_tudo(self):
        self.assertEqual(failures(), set())

    def test_folga_do_pino_fatiado(self):
        """D-000 (exemplo): pino em losango cortado de 3,0 no furo de 3,6: 0,297 de folga no perfil fatiado."""
        g = gen()
        c = [x for x in g.geometry_checks() if x["name"] == "pin fit in its hole, pin as sliced"][0]
        self.assertAlmostEqual(c["value"], 0.2967, places=3)


class Regressao(unittest.TestCase):
    def test_nervura_de_0_7_e_furo_de_3_4(self):
        """L-02 e L-01: a nervura de 0,7 (um cordão redondo) e o pino no furo de 3,4 (folga fatiada < 0,25)."""
        f = failures(**gen().PRESET_EXEMPLO_RUIM)
        self.assertIn("joint features at least 2 perimeters wide", f)
        self.assertIn("pin fit in its hole, pin as sliced", f)

    def test_folga_por_eixo_engana(self):
        """L-01: uma gota com fundo plano tem "0,2 em y e em z" num furo de 3,4, mas os cantos ficam a ~0,08."""
        g = gen(HOLE_D=3.4)
        a, r = 1.5, 1.7
        k = a * (2 ** 0.5) - a                           # os lados a 45 graus chegam ao fundo plano a +-0,62
        teardrop = [(-a, 0.0), (-k, -a), (k, -a), (a, 0.0), (0.0, a)]   # aproximação do perfil (y, z) da r1
        self.assertLess(g.fit_clearance([(u, v + 6.5) for u, v in teardrop], (0.0, 6.5), r), 0.15)


if __name__ == "__main__":
    unittest.main()
