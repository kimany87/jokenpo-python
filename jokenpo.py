import random

opcoes = ["pedra", "papel", "tesoura"]

#O jogador escolhe uma dessas opções que ele quer jogar
jogador = input("Escolha entre pedra, papel ou tesoura: ").lower()

#random.choice faz com que o computador escolha aleatoriamente uma das opções
computador = random.choice(opcoes)
print(f'O computador escolheu: {computador}')

if jogador == computador:
    print("Empate! 🤝")

elif jogador == "pedra" and computador == "tesoura":
    print("Você venceu 🥳, pedra quebra tesoura")

elif jogador == "papel" and computador == "pedra":
    print("Você venceu 😁, papel embrulha pedra")

elif jogador == "tesoura" and computador == "papel":
    print("Você venceu 😌, tesoura corta papel")

else:
    print("Você perdeu 😢")