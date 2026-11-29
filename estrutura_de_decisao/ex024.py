# Faça um programa que leia 2 números e em seguida pergunte ao usuário qual operação ele deseja realizar. O resultado da operação deve ser acompanhado de uma frase que diga se o número é:
# par ou ímpar;
# positivo ou negativo;
# inteiro ou decimal.


while True:
    num1 = input("Primeiro número: ")
    num2 = input("Segundo número: ")
    operacao = int(
        input(
            "Qual operação deseja realizar? [1]: Par ou ímpar | [2]: "
            "Positivo ou negativo | [3]: Inteiro ou decimal: "
        )
    )

    if operacao == 1:
        if num1 % 2 == 0:
            print(f"O número {num1} é PAR.")
        else:
            print(f"O número {num1} é ÍMPAR.")
        if num2 % 2 == 0:
            print(f"O número {num2} é PAR.")
        else:
            print(f"O número {num2} é ÍMPAR.")
    elif operacao == 2:
        if num1 > 0:
            print(f"{num1} é positivo")
        else:
            print(f"{num1} é negativo")
        if num2 > 0:
            print(f"{num2} é positivo")
        else:
            print(f"{num2} é negativo")
    elif operacao == 3:
        num1 = float(num1)
        num2 = float(num2)
        if num1.is_integer():
            print(f"{num1:.0f} é inteiro")
        else:
            print(f"{num1} é decimal")

        if num2.is_integer():
            print(f"{num2:.0f} é inteiro")
        else:
            print(f"{num2} é decimal")

    while True:
        continuar = input("Quer continuar? S/N: ").strip().upper()
        if continuar in ("S", "N"):
            break
        print("Insira uma entrada válida!")

    if continuar == "N":
        print("Encerrando...")
        break
