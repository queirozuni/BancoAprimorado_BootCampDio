import random

palpitesmaquina = ["S", "A", "X"]
jogador = 0
maquina = 0

resultados = {
    ("S", "X"): "Você ganhou!",
    ("A", "S"): "Você ganhou!",
    ("X", "A"): "Você ganhou!",
    ("X", "S"): "Você perdeu!",
    ("S", "A"): "Você perdeu!",
    ("A", "X"): "Você perdeu!"
}

while jogador < 10 and maquina < 10:
    palpitejogador = input("Digite seu palpite (pedra = S, papel = A ou tesoura = X): ").strip().upper()
    if palpitejogador in ["S", "A", "X"]:
        palpite_maquina = random.choice(palpitesmaquina)
        print(f"{palpite_maquina} + {palpitejogador}")
        if palpitejogador == palpite_maquina:
            print("Empate!")
            jogador += 1
            maquina += 1
        else:
            resultado = resultados.get((palpitejogador, palpite_maquina), "Resultado inválido.")
            print(resultado)
            if resultado == "Você ganhou!":
                jogador += 3
            elif resultado == "Você perdeu!":
                maquina += 3
            else:
                print("ERRO! Tente novamente.")
        print(f"Placar: Jogador {jogador} - Máquina {maquina}") 
    else:
        print("Palpite inválido. Tente novamente.")

print(f"Você ganhou {jogador} pontos e a máquina ganhou {maquina} pontos.")
        