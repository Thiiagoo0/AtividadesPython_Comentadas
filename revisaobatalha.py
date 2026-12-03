# ===== REVISÃO 05 (EXTRA) - BATALHA POR TURNOS =====
# Ideia: variáveis de ESTADO (vida, poções, defesa) + while enquanto os dois estiverem vivos.
# Cada rodada: jogador age -> (se o inimigo sobreviveu) inimigo age -> mostra situação.
import random

# --- ESTADO INICIAL ---
vida_jogador = 100
pocoes_jogador = 3
defendendo_jogador = False      # True = recebe metade do dano no PRÓXIMO ataque

vida_inimigo = 100
pocoes_inimigo = 3
defendendo_inimigo = False

rodada = 1

# O jogo continua enquanto OS DOIS tiverem vida > 0 (condição com "and")
while vida_jogador > 0 and vida_inimigo > 0:
    print(f"\n--- Rodada {rodada} ---")
    print(f"Jogador -> Vida: {vida_jogador} | Poções: {pocoes_jogador}")
    print(f"Inimigo -> Vida: {vida_inimigo} | Poções: {pocoes_inimigo}")

    print("\nEscolha sua ação:")
    print("1 - Atacar")
    print("2 - Defender")
    print("3 - Curar")
    acao = int(input("Digite a opção: "))

    # ================= TURNO DO JOGADOR =================
    if acao == 1:
        dano = 20
        if defendendo_inimigo:          # inimigo defendendo -> metade do dano
            dano = dano // 2            # // = divisão inteira (20 // 2 = 10)
            defendendo_inimigo = False  # a defesa é CONSUMIDA ao receber o ataque
        vida_inimigo -= dano
        print(f"Você atacou o inimigo e causou {dano} de dano.")

    elif acao == 2:
        defendendo_jogador = True       # só liga a "flag"; o efeito acontece quando for atacado
        print("Você está defendendo.")

    elif acao == 3:
        # Cura só vale se TEM poção E a vida está abaixo de 100 (duas condições com "and")
        if pocoes_jogador > 0 and vida_jogador < 100:
            vida_jogador += 40
            if vida_jogador > 100:      # trava: vida nunca passa de 100
                vida_jogador = 100
            pocoes_jogador -= 1         # gasta 1 poção
            print("Você se curou 40 de vida.")
        else:
            print("Não foi possível curar (sem poções ou vida cheia). Você perdeu a vez.")
    else:
        print("Opção inválida. Você perdeu a vez.")

    # Se o inimigo já morreu, ele não joga (o while encerra na próxima checagem)
    if vida_inimigo <= 0:
        rodada += 1
        continue                        # continue = pula pro início do while

    # ================= TURNO DO INIMIGO (aleatório) =================
    acao_inimigo = random.randint(1, 3)  # sorteia 1, 2 ou 3 (mesmas ações)

    if acao_inimigo == 1:
        dano = 20
        if defendendo_jogador:           # jogador defendendo -> metade do dano
            dano = dano // 2
            defendendo_jogador = False   # defesa consumida
        vida_jogador -= dano
        print(f"O inimigo atacou e causou {dano} de dano em você.")

    elif acao_inimigo == 2:
        defendendo_inimigo = True
        print("O inimigo está defendendo.")

    else:
        if pocoes_inimigo > 0 and vida_inimigo < 100:
            vida_inimigo += 40
            if vida_inimigo > 100:
                vida_inimigo = 100
            pocoes_inimigo -= 1
            print("O inimigo se curou 40 de vida.")
        else:
            print("O inimigo tentou se curar, mas não conseguiu.")

    rodada += 1

# ================= FIM DE JOGO =================
# Vida negativa é só efeito de conta; mostramos 0 com max()
print("\n=== FIM DA BATALHA ===")
print(f"Jogador -> Vida: {max(vida_jogador, 0)}")
print(f"Inimigo -> Vida: {max(vida_inimigo, 0)}")

# Como o inimigo não age após morrer, só um dos dois chega a 0
if vida_jogador > 0:
    print("Você venceu!")
else:
    print("O inimigo venceu!")
