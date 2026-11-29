# Faça um programa que peça um número e informe se o número é inteiro ou
# decimal. Dica: utilize uma função de arredondamento.


while True:
    entrada = input("Informe um número: ").replace(",", ".")

    try:
        numero = float(entrada)
        if numero.is_integer():
            print(f"{numero:.0f} é inteiro")
        else:
            print(f"{numero} é decimal")

        while True:
            continuar = input("Quer continuar? S/N: ").strip().upper()
            if continuar in ("S", "N"):
                break
            print("Insira uma entrada válida!")

        if continuar == "N":
            print("Encerrando...")
            break

    except ValueError:
        print("Não é um número válido!")
