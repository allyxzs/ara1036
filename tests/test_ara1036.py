import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ara1036.core import demo, grafico_svg, size_system
from ara1036.cli import health
from ara1036.pagina import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")
class Core(unittest.TestCase):
    def test_demo_fits(self):
        r = demo()["result"]; self.assertTrue(r["fits_roof"]); self.assertEqual(r["verdict"], "fits")
        self.assertGreater(r["panels_550w"], 0); self.assertGreater(r["payback_years"], 0)
    def test_south_needs_more_panels(self):
        base = {"monthly_kwh":450,"roof_m2":200,"irradiation":5.0,"tariff":0.95}
        n = size_system(dict(base, orientation="north")); s = size_system(dict(base, orientation="south"))
        self.assertGreater(s["panels_550w"], n["panels_550w"])
    def test_small_roof_does_not_fit(self):
        r = size_system({"monthly_kwh":900,"roof_m2":10,"orientation":"north","irradiation":5.0,"tariff":1.0})
        self.assertFalse(r["fits_roof"]); self.assertEqual(r["verdict"], "does_not_fit")
    def test_validation(self):
        with self.assertRaises(ValueError): size_system({"monthly_kwh":-1,"roof_m2":40,"irradiation":5,"tariff":1})
        with self.assertRaises(ValueError): size_system({"monthly_kwh":100,"roof_m2":40,"orientation":"up","irradiation":5,"tariff":1})
    def test_demo_deterministic_and_grafico(self):
        self.assertEqual(demo(), demo()); self.assertIn("<svg", grafico_svg()); self.assertEqual(grafico_svg(), grafico_svg())
    def test_health(self): self.assertEqual(health(), {"ok": True, "agente": "ara1036", "porta": 10360})
class Trilingual(unittest.TestCase):
    def keys(self, lang, nxt):
        block = PAGE.split('"'+lang+'": {')[1].split('}'+nxt)[0] if nxt else PAGE.split('"'+lang+'": {')[1]
        return set(re.findall(r'"([a-z0-9_]+)":', block))
    def test_i18n_same_keys(self):
        en = self.keys("en", ', "pt"'); pt = self.keys("pt", ', "es"'); es = set(re.findall(r'"([a-z0-9_]+)":', PAGE.split('"es": {')[1].split("}};")[0]))
        self.assertEqual(en, pt); self.assertEqual(pt, es); self.assertGreater(len(en), 25)
    def test_selector_localstorage_default_en(self):
        for s in ('data-lang="en"','data-lang="pt"','data-lang="es"','localStorage','||"en"','ara1036-lang'):
            self.assertIn(s, PAGE)
    def test_readmes_link_each_other(self):
        for name in ("README.md","README.pt-BR.md","README.es.md"):
            with open(os.path.join(ROOT,name),encoding="utf-8") as f: txt=f.read()
            self.assertIn("demo.gif", txt)
        with open(os.path.join(ROOT,"README.md"),encoding="utf-8") as f: en=f.read()
        self.assertIn("README.pt-BR.md", en); self.assertIn("README.es.md", en)
if __name__ == "__main__": unittest.main()
