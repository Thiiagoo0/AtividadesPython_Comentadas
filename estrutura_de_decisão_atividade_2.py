# ===== DECISÃO: reprovação por frequência =====
# OBS: o arquivo original estava incompleto e com erros de sintaxe (marcados abaixo).
# A versão completa deste exercício está em estrutura_de_decisão_exercicio_3.py

nota1 = float(input("digite sua primeira nota:"))
nota2 = float(input("digite sua segunda nota:"))
# ERRO CORRIGIDO: era "frequencia: float(...)" -> atribuição usa "=" (":" é anotação de tipo e não guarda o valor)
frequencia = float(input("digte sua frequencia:"))

# ERRO CORRIGIDO: o print estava aberto "print(" sem fechar parênteses
# Regra: frequência abaixo de 75% reprova, independente da nota
if frequencia < 75:
    print("Reprovado por frequência")

soma = nota1 + nota2
