# ===== DECISÃO: if / elif / else (idade e autorização) =====
# Regra: maior de 18 entra | menor só com autorização do responsável

idade = int(input("Digite a sua idade:"))      # int() porque idade é número inteiro
responsavel = str(input("Tem autorização? (sim/nao)"))

# Python testa de cima para baixo e PARA no primeiro verdadeiro
if idade >= 18:
    print("Você tem permissão")
elif responsavel == "sim":      # só chega aqui se idade < 18
    print("Você tem permissão")
else:                           # nenhuma condição anterior foi verdadeira
    print("Voçê não tem permissão")
# Dica: texto digitado deve bater EXATAMENTE ("Sim" != "sim"). Use .lower() para evitar.
# Versão curta equivalente: if idade >= 18 or responsavel == "sim":
