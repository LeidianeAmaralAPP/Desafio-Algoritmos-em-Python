def calcular_media(notas: list[float]) -> float:
    if len(notas) != 3:
        raise ValueError("Informe exatamente tres notas.")
    if any(nota < 0 or nota > 10 for nota in notas):
        raise ValueError("As notas devem estar entre 0 e 10.")
    return sum(notas) / len(notas)


def executar() -> None:
    try:
        notas = [
            float(input("Informe a primeira nota: ").strip()),
            float(input("Informe a segunda nota: ").strip()),
            float(input("Informe a terceira nota: ").strip()),
        ]
        media = calcular_media(notas)
        print(f"Media: {media:.2f}")
    except ValueError as erro:
        print(f"Erro: {erro}")


if __name__ == "__main__":
    executar()
