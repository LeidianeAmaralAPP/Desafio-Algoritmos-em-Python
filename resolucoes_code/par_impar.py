def verificar_paridade(numero: int) -> str:
    return "par" if numero % 2 == 0 else "impar"


def executar() -> None:
    try:
        numero = int(input("Informe um numero inteiro: ").strip())
        print(f"O numero {numero} e {verificar_paridade(numero)}.")
    except ValueError:
        print("Erro: informe um numero inteiro valido.")


if __name__ == "__main__":
    executar()
