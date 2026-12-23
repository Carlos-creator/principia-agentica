import math
import unittest

import evaluar as ev

Y = [0, 0, 1, 1]
P = [0.1, 0.4, 0.35, 0.8]


class TestEvaluar(unittest.TestCase):
    def test_valores_conocidos(self):
        self.assertAlmostEqual(ev.auc_roc(Y, P), 0.75)
        self.assertAlmostEqual(ev.auc_pr(Y, P), 5 / 6)
        self.assertAlmostEqual(ev.brier(Y, P), 0.158125)

    def test_empates_equivalen_al_azar(self):
        self.assertAlmostEqual(ev.auc_roc(Y, [0.5] * 4), 0.5)
        self.assertAlmostEqual(ev.auc_pr(Y, [0.5] * 4), 0.5)

    def test_predecir_la_prevalencia_no_aporta(self):
        y = [1] + [0] * 99
        informe = ev.evaluar(y, [0.01] * 100, repeticiones=10)
        self.assertAlmostEqual(informe["probabilidades"]["brier"], 0.0099)
        self.assertAlmostEqual(informe["probabilidades"]["brier_skill_score"], 0)
        self.assertAlmostEqual(informe["probabilidades"]["ece"], 0)

    def test_umbral_sigue_los_costos(self):
        self.assertEqual(ev.elegir_umbral(Y, P, 1, 10), 0.35)
        self.assertEqual(ev.elegir_umbral(Y, P, 10, 1), 0.8)

    def test_umbral_sale_de_validacion(self):
        informe = ev.evaluar(Y, P, ([0, 1], [0.2, 0.6]), repeticiones=10)
        self.assertEqual(informe["umbral"], {"valor": 0.6, "origen": "validación"})

    def test_puede_convenir_no_predecir_positivos(self):
        self.assertEqual(ev.elegir_umbral([1, 0], [0.1, 0.9], 10, 1), math.inf)

    def test_rechaza_datos_invalidos(self):
        for y, p in ([[0, 0], [0.1, 0.2]], [[0, 1], [0.1, 1.2]],
                     [[0, 1], [0.1, math.nan]], [[0, 1], [0.1]]):
            with self.assertRaises(ValueError):
                ev.validar(y, p)


if __name__ == "__main__":
    unittest.main()
