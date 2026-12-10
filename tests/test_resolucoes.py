import unittest

from resolucoes_code.concat_dados import concatenar
from resolucoes_code.repet_txt import repetir_texto
from resolucoes_code.ope_mat import calcular
from resolucoes_code.par_impar import verificar_paridade
from resolucoes_code.media_notas import calcular_media
from resolucoes_code.palindromo import eh_palindromo


class TestResolucoes(unittest.TestCase):
    def test_concatenar(self) -> None:
        self.assertEqual(concatenar("Py", "thon"), "Python")

    def test_repetir_texto(self) -> None:
        self.assertEqual(repetir_texto("Oi", 3), "OiOiOi")
        with self.assertRaises(ValueError):
            repetir_texto("Oi", -1)

    def test_calcular_operacoes(self) -> None:
        self.assertEqual(calcular(10, 5, "+"), 15)
        self.assertEqual(calcular(10, 5, "-"), 5)
        self.assertEqual(calcular(10, 5, "*"), 50)
        self.assertEqual(calcular(10, 5, "/"), 2)
        with self.assertRaises(ZeroDivisionError):
            calcular(10, 0, "/")
        with self.assertRaises(ValueError):
            calcular(10, 5, "%")

    def test_verificar_paridade(self) -> None:
        self.assertEqual(verificar_paridade(8), "par")
        self.assertEqual(verificar_paridade(7), "impar")

    def test_calcular_media(self) -> None:
        self.assertEqual(calcular_media([8, 7, 9]), 8)
        with self.assertRaises(ValueError):
            calcular_media([8, 7])
        with self.assertRaises(ValueError):
            calcular_media([8, 11, 9])

    def test_eh_palindromo(self) -> None:
        self.assertTrue(eh_palindromo("A man a plan a canal Panama"))
        self.assertTrue(eh_palindromo("Socorram-me, subi no onibus em Marrocos"))
        self.assertFalse(eh_palindromo("Python"))
        self.assertFalse(eh_palindromo(""))


if __name__ == "__main__":
    unittest.main()
