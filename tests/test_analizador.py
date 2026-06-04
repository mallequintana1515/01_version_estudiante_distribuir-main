import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from finca_auto.analizador import analizar_produccion


class AnalizadorTest(unittest.TestCase):

    def test_calcula_totales_basicos(self):
        registros = [
            {"fecha": "2026-01-01", "dia": "Lunes", "leche_litros": 10.0, "maiz_kg": 5.0, "alimento_kg": 2.0, "lluvia_mm": 0.0},
            {"fecha": "2026-01-02", "dia": "Martes", "leche_litros": 20.0, "maiz_kg": 15.0, "alimento_kg": 3.0, "lluvia_mm": 1.0},
        ]
        resultado = analizar_produccion(registros, [])
        self.assertEqual(resultado["total_leche_litros"], 30.0)
        self.assertEqual(resultado["promedio_leche_litros"], 15.0)
        self.assertEqual(resultado["total_maiz_kg"], 20.0)
