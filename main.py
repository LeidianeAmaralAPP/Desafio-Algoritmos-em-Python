from resolucoes_code.concat_dados import executar as executar_concatenacao
from resolucoes_code.repet_txt import executar as executar_repeticao
from resolucoes_code.ope_mat import executar as executar_operacao
from resolucoes_code.par_impar import executar as executar_paridade
from resolucoes_code.media_notas import executar as executar_media
from resolucoes_code.palindromo import executar as executar_palindromo


def mostrar_menu() -> None:
    print("\nResolvendo Codigos em Python")
    print("1 - Concatenar dados")
    print("2 - Repetir texto")
    print("3 - Operacoes matematicas")
    print("4 - Verificar par ou impar")
    print("5 - Calcular media")
    print("6 - Verificar palindromo")
    print("0 - Sair")


def main() -> None:
    exercicios = {
        "1": executar_concatenacao,
        "2": executar_repeticao,
        "3": executar_operacao,
        "4": executar_paridade,
        "5": executar_media,
        "6": executar_palindromo,
    }

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opcao: ").strip()
        if opcao == "0":
            print("Encerrando.")
            return
        exercicio = exercicios.get(opcao)
        if exercicio is None:
            print("Opcao invalida.")
            continue
        exercicio()


if __name__ == "__main__":
    main()
