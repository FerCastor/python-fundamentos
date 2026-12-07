# Faça um programa que faça 5 perguntas para uma pessoa sobre um crime. As
# perguntas são:

# "Telefonou para a vítima?"
# "Esteve no local do crime?"
# "Mora perto da vítima?"
# "Devia para a vítima?"
# "Já trabalhou com a vítima?"
# O programa deve no final emitir uma classificação sobre a participação da
# pessoa no crime. Se a pessoa responder positivamente a 2 questões ela
# deve ser classificada como "Suspeita", entre 3 e 4 como "Cúmplice" e 5
# como "Assassino". Caso contrário, ele será classificado como "Inocente".


while True:
        resultado = 0
        perguntas = ["Telefonou para a vítima?",
                     "Esteve no local do crime?",
                     "Mora perto da vítima?",
                     "Devia para a vítima?",
                     "Já trabalhou com a vítima?"
                     ]
        for pergunta in perguntas:
            resposta = input(pergunta + " S/N: ").strip().upper()
            while resposta not in ("S", "N"):
                resposta = input(pergunta + "S/N: ").strip().upper()
            if resposta == "S":
                resultado += 1

        if resultado <= 1:
            print("Inocente!")
        elif resultado == 2:
            print("Suspeita!")
        elif resultado <= 4:
            print("Cúmplice!")
        else:
            print("Assassino!")

        while True:
            continuar = input("Deseja continuar? S/N: ").strip().upper()
            if continuar in ("S","N"):
                break
            print("Entrada inválida!")

        if continuar == "N":
            print("Encerrando!")
            break

