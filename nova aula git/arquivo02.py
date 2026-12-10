"""
Módulo de operações matemáticas e cálculos estatísticos básicos.
"""

from typing import List


def calcular_media_ponderada(notas: List[float], pesos: List[float]) -> float:
    """
    Calcula a média ponderada de uma lista de notas.

    Args:
        notas (List[float]): Lista com os valores das notas.
        pesos (List[float]): Lista com os pesos correspondentes.

    Returns:
        float: O resultado da média ponderada arredondado em 2 casas decimais.

    Raises:
        ValueError: Se as listas estiverem vazias, tiverem tamanhos diferentes
                    ou se a soma dos pesos for zero.
    """
    if not notas or not pesos:
        raise ValueError("As listas de notas e pesos não podem estar vazias.")

    if len(notas) != len(pesos):
        raise ValueError("A quantidade de notas deve ser igual à quantidade de pesos.")

    soma_pesos = sum(pesos)
    if soma_pesos <= 0:
        raise ValueError("A soma dos pesos deve ser maior que zero.")

    soma_ponderada = sum(nota * peso for nota, peso in zip(notas, pesos))
    return round(soma_ponderada / soma_pesos, 2)


def verificar_paridade(numero: int) -> str:
    """
    Retorna se um número inteiro é 'Par' ou 'Ímpar'.
    """
    if not isinstance(numero, int) or isinstance(numero, bool):
        raise TypeError("O valor informado deve ser um número inteiro.")

    return "Par" if numero % 2 == 0 else "Ímpar"