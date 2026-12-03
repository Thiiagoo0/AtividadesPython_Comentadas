# ===== DECISÃO COM OPERADORES LÓGICOS: cálculo de frete =====
# Frete grátis: retirada na loja OU compra >= 200 OU cupom.
# Senão: sul/sudeste = 10 | demais regiões = 20.
# (versão corrigida: o original tinha 3 erros, marcados abaixo)

valorcompra = float(input("Valor da compra: "))
regiao = input("Região (sul/sudeste/norte/nordeste/centro-oeste): ")
temcupom = input("Cupom ? (s/n): ")
retiradaloja = input("Retirada na loja? (s/n): ")

# ERRO CORRIGIDO 1: "if retiradaloja or ..." é SEMPRE verdadeiro (texto não vazio = True).
#   Tem que comparar: retiradaloja == "s"
# Operadores lógicos: and (todas verdadeiras) | or (basta uma) | not (inverte)
if retiradaloja == "s" or valorcompra >= 200 or temcupom == "s":
    frete = 0
# ERRO CORRIGIDO 2: regiao("sul","sudeste") tentava "chamar" a variável como função.
#   Para testar se está numa lista de opções use:  in
elif regiao in ("sul", "sudeste"):
    frete = 10
else:
    frete = 20

# ERRO CORRIGIDO 3: o print não mostrava a variável frete
print("Valor total do frete:", frete)
