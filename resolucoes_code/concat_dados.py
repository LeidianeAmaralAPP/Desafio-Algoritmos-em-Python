def concatenar(primeiro: str, segundo: str) -> str:
    return f"{primeiro}{segundo}"


def executar() -> None:
    primeiro = input("Informe o primeiro dado: ").strip()
    segundo = input("Informe o segundo dado: ").strip()
    print(f"Resultado: {concatenar(primeiro, segundo)}")


if __name__ == "__main__":
    executar()
