import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PacoteTest(unittest.TestCase):
    def test_skills(self):
        skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(skills), 5)
        for skill in skills:
            text = skill.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\nname:"), skill)
            self.assertIn("description:", text)
            self.assertNotIn("\u2014", text)
            self.assertNotIn("\u2013", text)
            self.assertIn("Régua de qualidade obrigatória", text)
            self.assertIn("360, 390, 768 e 1280", text)
            self.assertIn("100 em Performance, Acessibilidade, Boas práticas e SEO", text)
            self.assertIn("Testadores persona antes de dizer pronto", text)
            self.assertIn("Fundação e evidência", text)

    def test_regua_de_qualidade(self):
        doc = (ROOT / "docs/regua-de-qualidade.md").read_text(encoding="utf-8")
        for phrase in ("360 pixels", "4,5 para 1", "3 vezes no celular", "mediana", "sem arredondar"):
            self.assertIn(phrase, doc)

    def test_testadores_persona(self):
        doc = (ROOT / "docs/testadores-persona.md").read_text(encoding="utf-8")
        for phrase in ("200 por cento", "Capturas numeradas", "vira teste", "não substitui teste"):
            self.assertIn(phrase, doc)

    def test_fundacao_e_evidencia(self):
        doc = (ROOT / "docs/fundacao-e-evidencia.md").read_text(encoding="utf-8")
        for phrase in ("Um componente por vez", "Integração testada", "sobrevive à sessão", "Um escritor por arquivo"):
            self.assertIn(phrase, doc)

    def test_demos_sem_recurso_externo(self):
        demos = sorted((ROOT / "demos").glob("*.html"))
        self.assertEqual(len(demos), 17)
        for demo in demos:
            text = demo.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"https?://")
            self.assertIn('lang="pt-BR"', text)
            self.assertIn("prefers-reduced-motion", text)

    def test_site_demonstracao(self):
        folder = ROOT / "site-demonstracao"
        for name in ("index.html", "estilos.css", "app.js", "dados.js"):
            self.assertTrue((folder / name).exists(), name)
        data = (folder / "dados.js").read_text(encoding="utf-8")
        self.assertEqual(data.count('"id"'), 640)

    def test_manifestos(self):
        marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(marketplace["plugins"][0]["name"], plugin["name"])
        self.assertEqual(plugin["license"], "MIT")

    def test_links_relativos_do_readme(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        links = re.findall(r"\]\(([^)]+)\)", readme)
        for link in links:
            if link.startswith(("http://", "https://", "#")):
                continue
            target = (ROOT / link.split("#")[0]).resolve()
            self.assertTrue(target.exists(), link)


if __name__ == "__main__":
    unittest.main()
