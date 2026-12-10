def calcular(primeiro: float, segundo: float, operacao: str) -> float:
    operacoes = {
        "+": lambda: primeiro + segundo,
        "-": lambda: primeiro - segundo,
        "*": lambda: primeiro * segundo,
        "/": lambda: primeiro / segundo if segundo != 0 else None,
    }
    if operacao not in operacoes:
        raise ValueError("Operacao invalida. Use +, -, * ou /.")
    resultado = operacoes[operacao]()
    if resultado is None:
        raise ZeroDivisionError("Nao e possivel dividir por zero.")
    return resultado


def executar() -> None:
    try:
        primeiro = float(input("Informe o primeiro numero: ").strip())
        segundo = float(input("Informe o segundo numero: ").strip())
        operacao = input("Informe a operacao (+, -, * ou /): ").strip()
        resultado = calcular(primeiro, segundo, operacao)
        print(f"Resultado: {resultado}")
    except (ValueError, ZeroDivisionError) as erro:
        print(f"Erro: {erro}")


if __name__ == "__main__":
    executar()
