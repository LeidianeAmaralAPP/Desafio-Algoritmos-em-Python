import unittest
from src.manipulacao_strings import verificar_palindromo, concatenar_dados
from src.operacoes_matematicas import calcular_media_ponderada, verificar_paridade


class TestAlgoritmos(unittest.TestCase):
    def test_palindromo_simples_e_frases(self):
        self.assertTrue(verificar_palindromo("arara"))
        self.assertTrue(verificar_palindromo("A base do teto desaba"))
        self.assertTrue(verificar_palindromo("Socorram-me, subi no ônibus em Marrocos!"))
        self.assertFalse(verificar_palindromo("Python"))
        self.assertFalse(verificar_palindromo("   "))

    def test_palindromo_tipo_invalido(self):
        with self.assertRaises(TypeError):
            verificar_palindromo(12345)  # type: ignore

    def test_concatenar_dados(self):
        self.assertEqual(concatenar_dados("  Leidiane ", " Amaral "), "Leidiane Amaral")
        self.assertEqual(concatenar_dados("2026", "DIO", separador="-"), "2026-DIO")

    def test_media_ponderada_valida(self):
        self.assertEqual(calcular_media_ponderada([8.0, 9.0, 10.0], [2, 3, 5]), 9.3)

    def test_media_ponderada_erros(self):
        with self.assertRaises(ValueError):
            calcular_media_ponderada([8.0, 9.0], [1])
        with self.assertRaises(ValueError):
            calcular_media_ponderada([], [])

    def test_verificar_paridade(self):
        self.assertEqual(verificar_paridade(10), "Par")
        self.assertEqual(verificar_paridade(7), "Ímpar")
        with self.assertRaises(TypeError):
            verificar_paridade(True)


if __name__ == "__main__":
    unittest.main()