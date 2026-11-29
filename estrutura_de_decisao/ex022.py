# Faça um programa que peça um número inteiro e determine se ele é par ou impar.


while True:
    try:
        numero = int(input("Digite um número: "))

        if numero % 2 == 0:
            print(f"O número {numero} é PAR.")
        else:
            print(f"O número {numero} é ÍMPAR.")

        while True:
            continuar = (
                input("Deseja verificar outro número? [S] ou [N]: ")
                .strip()
                .upper()
            )

            if continuar in ("S", "N"):
                break
            print("Informe S ou N")

        if continuar == "N":
            print("Encerrando...")
            break
    except ValueError:
        print("Valor inválido.")
