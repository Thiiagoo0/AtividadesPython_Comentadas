# ===== EXERCÍCIO 14: salário mensal pela hora trabalhada =====
nome = str(input("Digite o nome do Colaborador"))
salario_horas = float(input("Digite o valor da hora trabalhada"))

# 44 horas por semana x 4 semanas = horas do mês
horas = 44 * 4
# Salário mensal = valor da hora x horas do mês
print ("Salario mensal", salario_horas * horas)
