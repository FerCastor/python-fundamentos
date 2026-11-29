# Faça um programa para um caixa eletrônico. O programa deverá perguntar ao
# usuário a valor do saque e depois informar quantas notas de cada valor
# serão fornecidas. As notas disponíveis serão as de 1, 5, 10, 50 e 100
# reais. O valor mínimo é de 10 reais e o máximo de 600 reais. O programa
# não deve se preocupar com a quantidade de notas existentes na máquina.

# Exemplo 1: Para sacar a quantia de 256 reais, o programa fornece duas
# notas de 100, uma nota de 50, uma nota de 5 e uma nota de 1;

# Exemplo 2: Para sacar a quantia de 399 reais, o programa fornece três
# notas de 100, uma nota de 50, quatro notas de 10, uma nota de 5 e quatro
# notas de 1.

while True:
    try:
        valor_saque = int(input("Informe o valor desejado para sacar: "))

        notas_100 = valor_saque // 100
        resto = valor_saque % 100

        notas_50 = resto // 50
        resto = resto % 50

        notas_10 = resto // 10
        resto = resto % 10

        notas_5 = resto // 5
        notas_1 = resto % 5

        print(
            f"O valor desejado para saque é de R${valor_saque:.2f}. Serão "
            f"{notas_100} notas de 100, {notas_50} notas de 50, {notas_10} notas "
            f"de 10, {notas_5} notas de 5 e {notas_1} notas de 1."
        )

        while True:
            continuar = input("Deseja continuar? S/N: ").strip().upper()
            if continuar in ("S", "N"):
                break
            print("Comando inválido! Informe [S] ou [N]")
        if continuar == "N":
            print("Encerrando")
            break

    except ValueError:
        print("Valor inválido.")
