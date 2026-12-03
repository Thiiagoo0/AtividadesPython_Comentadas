# ===== DECISÃO ANINHADA: aprovação por frequência + média =====
# Regra: freq < 75 reprova direto | senão calcula média: >=7 aprovado, >=3 exame, <3 reprovado

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
frequencia = float(input("Digite a frequência (%): "))

# 1º filtro: frequência. Se reprovou aqui, nem calcula a média
if frequencia < 75:
    print("Reprovado")
else:
    media = (nota1 + nota2) / 2
    # f-string: f"...{variavel:.1f}" -> mostra com 1 casa decimal (.2f = 2 casas)
    print(f"Média: {media:.1f}")

    # if dentro de else = estrutura ANINHADA
    # A ORDEM importa: do maior para o menor (>=7 antes de >=3)
    if media >= 7:
        print("Aprovado")
    elif media >= 3:     # chega aqui só se media < 7, ou seja: de 3 a 6.99
        print("Em exame")
    else:                # media < 3
        print("Reprovado")
