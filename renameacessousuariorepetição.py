# ===== REPETIÇÃO (while): login com limite de tentativas =====
print("Sistema de acesso")

tentativas = 3          # contador: quantas chances restam

# while CONDIÇÃO: repete enquanto for verdadeira. Precisa ALGO que mude a condição (aqui: tentativas -= 1)
while tentativas > 0:
    usuario = str(input("Digite seu usuário:"))
    senha = str(input("Digite sua senha:"))
    autorizacao = str(input("Voçê possui autorização?"))

    if(usuario == "admin" and senha == "monster123") or autorizacao == "S":
        print("Acesso liberado!!")
        break           # break = SAI do while imediatamente (acertou, não precisa repetir)
    else:
        tentativas -= 1     # mesmo que: tentativas = tentativas - 1   (+= soma, -= subtrai)
        if tentativas > 0:
            print("Acesso negado. Tentativas restantes:", tentativas)
        else:
            print("Acesso negado. Número máximo de tentativas atingido.")
# Sem o "tentativas -= 1" o laço seria INFINITO (erro clássico de prova).
