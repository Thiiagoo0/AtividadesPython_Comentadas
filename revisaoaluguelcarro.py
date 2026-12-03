# ===== REVISÃO: aluguel de carro =====
# Regra: R$ 60 por dia + R$ 0,15 por km rodado

dias = int(input("Quantos dias o carro foi alugado?"))     # dias = inteiro
km = int(input("Quantos km foram rodados?"))

# Padrão de cálculo: quantidade x preço unitário, depois soma das partes
valordia = dias * 60
valorkm = km * 0.15
total = valordia + valorkm

print("Valor gasto com diária do carro:", valordia)
print("Valor gasto com km rodado:", valorkm)
print("Valor total a pagar:", total)
