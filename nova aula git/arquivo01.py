"""
Módulo de algoritmos para processamento e validação de textos.
Desenvolvido com auxílio do GitHub Copilot e refinado manualmente.
"""

import unicodedata


def verificar_palindromo(texto: str) -> bool:
    """
    Verifica se uma string é um palíndromo, ignorando espaços, pontuações,
    diferenças entre maiúsculas/minúsculas e acentuação.

    Args:
        texto (str): A frase ou palavra a ser analisada.

    Returns:
        bool: True se for palíndromo, False caso contrário.

    Raises:
        TypeError: Se a entrada não for uma string.
    """
    if not isinstance(texto, str):
        raise TypeError("A entrada deve ser uma string válida.")

    texto_normalizado = unicodedata.normalize("NFD", texto)
    texto_sem_acentos = "".join(
        char for char in texto_normalizado if unicodedata.category(char) != "Mn"
    )

    texto_limpo = "".join(char.lower() for char in texto_sem_acentos if char.isalnum())

    if not texto_limpo:
        return False

    return texto_limpo == texto_limpo[::-1]


def concatenar_dados(dado_1: str, dado_2: str, separador: str = " ") -> str:
    """
    Concatena dois dados textuais aplicando limpeza de espaços excedentes.
    """
    parte_1 = str(dado_1).strip()
    parte_2 = str(dado_2).strip()
    return f"{parte_1}{separador}{parte_2}".strip()
