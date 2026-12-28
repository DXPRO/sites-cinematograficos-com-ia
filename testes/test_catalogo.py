import collections
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CatalogoTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = json.loads((ROOT / "dados/catalogo-base.json").read_text(encoding="utf-8"))
        cls.catalog = json.loads((ROOT / "modelos/catalogo.json").read_text(encoding="utf-8"))
        cls.models = cls.catalog["modelos"]

    def test_conta_aberta(self):
        self.assertEqual(len(self.base["segmentos"]), 40)
        self.assertEqual(len(self.base["estruturas"]), 16)
        self.assertEqual(self.catalog["total"], 640)
        self.assertEqual(len(self.models), 640)

    def test_combinacoes_unicas(self):
        ids = [model["id"] for model in self.models]
        pairs = {(model["segmento_slug"], model["estrutura_slug"]) for model in self.models}
        self.assertEqual(len(set(ids)), 640)
        self.assertEqual(len(pairs), 640)

    def test_forca_das_combinacoes(self):
        counts = collections.Counter(model["forca_da_combinacao"] for model in self.models)
        self.assertEqual(counts["forte"], 462)
        self.assertEqual(counts["possível"], 108)
        self.assertEqual(counts["experimental"], 70)

    def test_arquivos_e_prompt(self):
        for model in self.models:
            path = ROOT / model["arquivo"]
            self.assertTrue(path.exists(), model["arquivo"])
            text = path.read_text(encoding="utf-8")
            self.assertIn("## Prompt completo para colar na sua IA", text)
            self.assertIn("[NOME REAL DO NEGÓCIO]", text)
            self.assertNotIn("\u2014", text)
            self.assertNotIn("\u2013", text)

    def test_validador(self):
        result = subprocess.run(
            [sys.executable, "scripts/modelos.py", "validar"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("640 receitas", result.stdout)

    def test_busca_forte(self):
        result = subprocess.run(
            [sys.executable, "scripts/modelos.py", "buscar", "pizzaria", "vitrine", "--forte"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PIZ-08", result.stdout)


if __name__ == "__main__":
    unittest.main()
