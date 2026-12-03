# ===== REVISÃO 01 - PLANO DE INTERNET: if/elif + cálculo com desconto =====
# Fluxo: 1) define preço do plano  2) soma streaming  3) subtotal  4) desconto 10% (cliente antigo)  5) total

velocidade = int(input("Digite a velociade desejada(300, 600 ou 1000 Mbps):"))
streaming = str(input("Deseja serviço de streaming (sim/não):"))
cliente = str(input("É cliente antigo (sim/não)?"))

# 1) Preço base conforme a velocidade
if velocidade == 300:
    plano = 79.90
elif velocidade == 600:
    plano = 109.90
elif velocidade == 1000:
    plano = 129.90
else:
    print("Opção inválida")
    # ATENÇÃO: aqui "plano" não é criado e o programa quebra (NameError) logo abaixo.
    # Solução: colocar exit() depois do print, ou definir plano = 0 antes do if.

# 2) Adicional de streaming
if streaming == "sim":
    adicional = 19.90

else:
    adicional = 0

# 3) Subtotal = plano + adicional (o desconto incide sobre ESTE valor)
subtotal = plano + adicional

# 4) Cliente antigo: 10% de desconto sobre o subtotal (0.10 = 10%)
if cliente == "sim":
    desconto = subtotal * 0.10
else:
    desconto = 0

# 5) Total = subtotal - desconto
total = subtotal - desconto

print("Plano:  ", plano)
print("Adicional:  ",adicional)
print(f"Desconto:{desconto:.2f}")      # :.2f = 2 casas decimais
print(f"Total:{total:.2f}")
