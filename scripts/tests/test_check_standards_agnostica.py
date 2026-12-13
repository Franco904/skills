import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import check_standards_agnostica as c  # noqa: E402


class VerificarTexto(unittest.TestCase):
    def test_texto_limpo_nao_gera_violacao(self):
        self.assertEqual(c.verificar_texto("Classe simples, sem sufixo.\n", "a.md"), [])

    def test_cerca_de_codigo_reprova_com_arquivo_e_linha(self):
        v = c.verificar_texto("ok\n```kotlin\nx\n```\n", "a.md")
        self.assertEqual(len(v), 2)
        self.assertTrue(v[0].startswith("a.md:2:"))
        self.assertIn("bloco de código", v[0])

    def test_cerca_til_reprova(self):
        self.assertEqual(len(c.verificar_texto("~~~\n", "a.md")), 1)

    def test_cada_termo_reprova(self):
        for t in c.TERMOS:
            v = c.verificar_texto(f"usar {t} aqui\n", "a.md")
            self.assertEqual(len(v), 1, t)
            self.assertIn(f"`{t}`", v[0])
            self.assertIn("a.md:1:", v[0])

    def test_termo_entre_crases_reprova(self):
        self.assertEqual(len(c.verificar_texto("o sufixo `Impl`\n", "a.md")), 1)

    def test_nao_casa_parte_de_palavra(self):
        for s in ["objective", "subobject", "ImplicitX", "FooImpl", "objeto", "sealedX", "a-object-b"]:
            self.assertEqual(c.verificar_texto(s + "\n", "a.md"), [], s)

    def test_dupla_exclamacao_so_como_token(self):
        self.assertEqual(len(c.verificar_texto("evite !! no valor\n", "a.md")), 1)


class VerificarPasta(unittest.TestCase):
    def test_ignora_skill_md_e_nao_md(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / "SKILL.md").write_text("```\nobject\n```\n")
            (p / "x.txt").write_text("object\n")
            (p / "ok.md").write_text("limpo\n")
            self.assertEqual(c.verificar_pasta(p), [])

    def test_reprova_md_com_violacao(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / "ruim.md").write_text("a\nsuspend\n")
            v = c.verificar_pasta(p)
            self.assertEqual(len(v), 1)
            self.assertIn("ruim.md:2:", v[0])

    def test_main_codigos_de_saida(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            self.assertEqual(c.main(["x", str(p)]), 2)
            (p / "a.md").write_text("limpo\n")
            self.assertEqual(c.main(["x", str(p)]), 0)
            (p / "b.md").write_text("sealed\n")
            self.assertEqual(c.main(["x", str(p)]), 1)

    def test_base_atual_tem_zero_violacoes(self):
        self.assertEqual(c.verificar_pasta(c.PASTA_PADRAO), [])


if __name__ == "__main__":
    unittest.main()
