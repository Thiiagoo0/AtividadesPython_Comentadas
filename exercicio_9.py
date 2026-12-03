# ===== EXERCÍCIO 9: mesmas operações, mas com valores digitados =====
# float(input()) -> converte o texto digitado em número decimal
valor1 = float(input("digite o primeiro valor"))
valor2 = float(input("digite o segundo valor"))

soma = valor1 + valor2
multiplicacao = valor1 * valor2
divisao = valor1 / valor2          # CUIDADO: se valor2 for 0 dá erro ZeroDivisionError
subtracao = valor1 - valor2

print(soma)
print(multiplicacao)
print(divisao)
print(subtracao)
