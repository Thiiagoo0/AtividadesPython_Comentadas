# ===== ATIVIDADE: reajuste de salário + bônus por tempo de serviço =====
# Duas tabelas independentes (dois if/elif separados), depois junta os resultados.

nome = str(input("Nome do trabalhador:"))
salario_atual = float(input("Salário atual:"))
tempo_servico = float(input("Tempo de serviço:"))

# --- Tabela 1: percentual de reajuste pela faixa salarial ---
# Em elif encadeado só precisa testar o limite SUPERIOR (as faixas anteriores já foram descartadas)
if salario_atual <= 500:
    reajuste = 0.25         # 25%
elif salario_atual <= 1000:
    reajuste = 0.20
elif salario_atual <= 1500:
    reajuste = 0.15
elif salario_atual <= 2000:
    reajuste = 0.10
else:
    reajuste = 0.00

# --- Tabela 2: bônus fixo por tempo de serviço ---
# "1 <= x <= 3" = comparação encadeada (x entre 1 e 3)
# CUIDADO: como tempo_servico é float, valores como 3.5 não entram em nenhuma faixa e caem no else (R$ 500)!
# Jeito mais seguro: if t < 1 ... elif t <= 3 ... elif t <= 6 ... elif t <= 10 ... else
if tempo_servico < 1:
    bonus = 0.0
elif 1 <= tempo_servico <= 3:
    bonus = 100.00
elif 4 <= tempo_servico <= 6:
    bonus = 200.00
elif 7 <= tempo_servico <= 10:
    bonus = 300.00
else:
    bonus = 500.00

# --- PARTE COMPLETADA (o original terminava antes de calcular/mostrar; fórmula é suposição) ---
# Novo salário = salário + valor do reajuste (salário x percentual) + bônus
valor_reajuste = salario_atual * reajuste
novo_salario = salario_atual + valor_reajuste + bonus

print(f"Trabalhador: {nome}")
print(f"Reajuste: R$ {valor_reajuste:.2f}")
print(f"Bônus: R$ {bonus:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")
