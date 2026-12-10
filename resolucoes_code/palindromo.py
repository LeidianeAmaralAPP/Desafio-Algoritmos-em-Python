import unicodedata


def normalizar(texto: str) -> str:
    texto_sem_acentos = "".join(
        caractere
        for caractere in unicodedata.normalize("NFKD", texto)
        if not unicodedata.combining(caractere)
    )
    return "".join(
        caractere.lower()
        for caractere in texto_sem_acentos
        if caractere.isalnum()
    )


def eh_palindromo(texto: str) -> bool:
    texto_normalizado = normalizar(texto)
    return bool(texto_normalizado) and texto_normalizado == texto_normalizado[::-1]


def executar() -> None:
    texto = input("Informe uma palavra ou frase: ").strip()
    if eh_palindromo(texto):
        print("E um palindromo.")
    else:
        print("Nao e um palindromo.")


if __name__ == "__main__":
    executar()
