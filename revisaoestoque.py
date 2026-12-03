# ===== REVISÃO 03 - CONTROLE DE ESTOQUE: MENU com while True + limites =====
# Regras: começa com 10 | nunca passa de 10 | nunca fica abaixo de 0

estoque = 10
LIMITE = 10         # constante (MAIÚSCULA por convenção): capacidade máxima

# MENU: while True repete "para sempre" até um break (opção 4 = sair)
while True:
    print("\nEscolha uma opção:")
    print("1 - Adicionar unidades")
    print("2 - Remover unidades")
    print("3 - Exibir estoque")
    print("4 - Sair")
    opcao = int(input("Digite a opção desejada: "))

    if opcao == 1:
        qtd = int(input("Quantas unidades deseja adicionar? "))
        # VALIDAR ANTES de alterar: se somar passar do limite, recusa
        if qtd <= 0 or estoque + qtd > LIMITE:
            print("Operação inválida.")
        else:
            estoque += qtd
            print("Unidades adicionadas com sucesso.")

    elif opcao == 2:
        qtd = int(input("Quantas unidades deseja remover? "))
        # VALIDAR ANTES: não dá pra remover mais do que existe (evita estoque negativo)
        if qtd <= 0 or qtd > estoque:
            print("Operação inválida.")
        else:
            estoque -= qtd
            print("Unidades removidas com sucesso.")

    elif opcao == 3:
        print("Estoque atual:", estoque)

    elif opcao == 4:
        print("Encerrando o programa.")
        break               # sai do while True

    else:
        print("Opção inválida.")   # qualquer número fora de 1-4
