# ===== REVISÃO 02 - ECONOMIA PORQUINHO: while com ACUMULADOR =====
deposito = int(input("Valor do deposito mensal(R$):"))
meses = int(input("Quantidade de meses?"))

saldo = 0.0     # ACUMULADOR: começa em 0 e vai somando a cada volta
mes = 1         # CONTADOR: controla em qual volta estamos (começa em 1)

# Padrão clássico: while contador <= limite
while mes <= meses:
    saldo += deposito       # acumula (saldo = saldo + deposito)
    print("Mes",mes, "Saldo acumulado = R$", saldo)
    mes += 1                # incrementa o contador (NÃO ESQUECER, senão fica infinito)
# Para mostrar 2 casas decimais como no enunciado: print(f"Mes {mes}: saldo acumulado = R$ {saldo:.2f}")
# Alternativa com for: for mes in range(1, meses + 1):
