# ===== EXERCÍCIO 13: resumo de compra =====
clinte= str(input("Cliente:"))          # (nome da variável com erro de digitação: "clinte" - funciona, mas o certo é "cliente")
produto = str(input("Produto:"))
quantidade = float(input("Quantidade:"))     # float porque pode ser fracionada (ex.: 1.5 kg)
valor = float(input("Preço Unitário:"))

print ("=====Resumo da Compra=====")
# Total = preço unitário x quantidade
print ("Total da Compra",valor * quantidade)
# Dica: print(f"Total: R$ {valor * quantidade:.2f}") mostra com 2 casas decimais
