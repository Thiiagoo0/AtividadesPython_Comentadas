# ===== EXERCÍCIO 12: tabuada de um número =====
numero = int(input("Digite um numero"))

# Jeito do curso (variável por variável, repetitivo):
multiplicacao1 = numero * 1
multiplicacao2 = numero * 2
multiplicacao3 = numero * 3
multiplicacao4 = numero * 4
multiplicacao5 = numero * 5
multiplicacao6 = numero * 6
multiplicacao7 = numero * 7
multiplicacao8 = numero * 8
multiplicacao9 = numero * 9
multiplicacao10 = numero * 10

print (multiplicacao1)
print (multiplicacao2)
print (multiplicacao3)
print (multiplicacao4)
print (multiplicacao5)
print (multiplicacao6)
print (multiplicacao7)
print (multiplicacao8)
print (multiplicacao9)
print (multiplicacao10)

# DICA DE PROVA: com laço de repetição fica bem mais curto (range(1, 11) vai de 1 a 10)
# for i in range(1, 11):
#     print(f"{numero} x {i} = {numero * i}")
