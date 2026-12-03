# ===== ESTRUTURA DE DECISÃO: if / else =====

valor_1 = 5
valor_2 = 30

soma = valor_1 + valor_2

# if CONDIÇÃO:  (não esquecer os ":" e a indentação/recuo de 4 espaços)
# Operadores de comparação: ==  !=  >  <  >=  <=
# CUIDADO: "==" compara | "=" atribui
if soma >= 100:
    print("A soma é maior que 100")   # roda se a condição for verdadeira
else:                                  # roda em todos os outros casos
    print("A soma é menor que 100")
# Obs.: com ">=", soma == 100 também cai no primeiro bloco (texto diz "maior", mas inclui igual)
