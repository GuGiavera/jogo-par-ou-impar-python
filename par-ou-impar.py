import random

modo = input("Escolha o modo (1 - PvP ou 2 - Máquina): ")

jogador1 = input("Jogador 1: ")

if modo == "1":
    jogador2 = input("Jogador 2: ")
else:
    jogador2 = "Máquina"

pontos1 = 0
pontos2 = 0 

while True:

    while True:
        escolha = input(f"{jogador1}, escolha (par ou impar): ").lower()

        if escolha == "par" or escolha == "impar":
            break
        else:
            print("Escolha inválida! Digite 'par' ou 'impar'")

    numero1 = int(input(f"{jogador1}, digite um número: "))

    if modo == "1":
        numero2 = int(input(f"{jogador2}, digite um número: "))
    else:
        numero2 = random.randint(0, 10)
        print(f"{jogador2} escolheu: {numero2}")

    soma = numero1 + numero2

    if soma % 2 == 0:
        resultado = "par"
    else:
        resultado = "impar"

    if escolha == resultado:
        print(f"{jogador1} ganhou!")
        pontos1 += 1
    else:
        print(f"{jogador2} ganho!")
        pontos2 += 1
    
    print(f"Placar: {jogador1} {pontos1} x {pontos2} {jogador2}")

    continuar = input("Quer continuar? (S ou N): ").lower()
    if continuar == "n":
        break