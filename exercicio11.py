# ===== EXERCÍCIO 11: soma de notas com checagem de frequência =====
# OBS: o original tinha 2 erros de sintaxe (marcados abaixo)

nota1 = float(input("digite sua primeira nota:"))
nota2 = float(input("digite sua segunda nota:"))
# ERRO CORRIGIDO: era "frequencia: float(...)". Para guardar valor usa-se "="
frequencia = float(input("digte sua frequencia:"))

# ERRO CORRIGIDO: faltava ":" no fim do if e um comando dentro dele (bloco indentado)
if frequencia < 75:
    print("Reprovado por frequência")

soma = nota1 + nota2

print (soma)
