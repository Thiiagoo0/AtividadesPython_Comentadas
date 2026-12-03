# ===== INTRODUÇÃO: variáveis, input, conversão de tipos e média =====

# Variável = nome que guarda um valor.  Sintaxe:  nome = valor
# Tipos principais: str (texto, entre aspas) | int (inteiro) | float (decimal, usa PONTO)
nome = "Thiago"
item1 = 50.30
item2 = 20.00
item3 = 10.00

# Operadores: +  -  *  /   (parênteses mandam na ordem da conta)
valor_total_compra = (item1 + item2+ item3)

print(valor_total_compra)
print(nome)

# input() = usuário digita. ATENÇÃO: input SEMPRE devolve texto (str)!
# Por isso: int(input()) para inteiro | float(input()) para decimal | str(input()) para texto
aluno = str(input("digite o nome do aluno"))
prova = float(input("digite a nota da prova"))
trabalho = float(input("digite a nota do trabalho"))
atividade = float(input("digite a nota da atividade"))

nota_total = prova + trabalho + atividade

# Média = soma / quantidade de notas (aqui 3)
media = (nota_total) /3
print(media)
