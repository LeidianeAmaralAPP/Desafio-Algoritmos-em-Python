def repetir_texto(texto: str, vezes: int) -> str:
    if vezes < 0:
        raise ValueError("A quantidade de repeticoes nao pode ser negativa.")
    return texto * vezes


def executar() -> None:
    texto = input("Informe o texto: ")
    try:
        vezes = int(input("Informe quantas vezes repetir: ").strip())
        print(f"Resultado: {repetir_texto(texto, vezes)}")
    except ValueError as erro:
        print(f"Erro: {erro}")


if __name__ == "__main__":
    executar()
