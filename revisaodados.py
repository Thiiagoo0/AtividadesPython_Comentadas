# ===== REVISÃO 04 - JOGO DOS DADOS: random + while com pergunta de repetição =====
import random       # biblioteca de sorteio. SEMPRE importar no topo do arquivo

jogar = "S"         # começa "S" para entrar na 1ª rodada

while jogar == "S":
    # randint(a, b) sorteia um inteiro de a até b (incluindo os dois) -> dado de 6 lados
    voce = random.randint(1, 6)
    computador = random.randint(1, 6)

    print("Você tirou:", voce)
    print("Computador tirou:", computador)

    # Três resultados possíveis: maior vence, igual empata
    if voce > computador:
        print("Você venceu!")
    elif computador > voce:
        print("O computador venceu!")
    else:
        print("Empate!")

    # .upper() transforma em maiúscula: aceita "s" e "S"
    jogar = input("Deseja jogar novamente? (S/N): ").upper()

print("Fim de jogo!")
