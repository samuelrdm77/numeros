import random

# Gerar número secreto
numero_secreto = random.randint(1, 100)

tentativa = 0

print("🎯 Jogo de adivinhação de números!")
print("Tente adivinhar o número entre 1 e 100")

while True:
    try:
        palpite = int(input("Digite seu palpite: "))
        tentativa += 1

        if palpite < numero_secreto:
            print("🔼 Muito baixo! Tente novamente.")
        elif palpite > numero_secreto:
            print("🔽 Muito alto! Tente novamente.")
        else:
            print(f"🎉 Parabéns! Você acertou em {tentativa} tentativas.")
            break

    except ValueError:
        print("⚠️ Por favor, digite um número válido.")