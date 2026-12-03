# ===== DECISÃO ANINHADA: login com nível de acesso =====
# Regra: senha correta ("123") + perfil define o acesso. Senha errada = negado.

usuario = str(input("Usuário: "))
# ERRO CORRIGIDO: estava int(input()) e depois comparava com "123" (texto).
# int nunca é igual a texto -> nunca liberava. Senha comparada com texto => use str.
senha = str(input("Senha: "))

if senha == "123":                  # 1º nível: valida a senha
    if usuario == "admin":          # 2º nível: define o perfil
        print("Acesso total")
    elif usuario == "professor":
        print("Acesso intermediário")
    elif usuario == "aluno":
        print("Acesso básico")
    else:
        print("Acesso negado")      # senha certa, mas usuário desconhecido
else:
    print("Acesso negado")          # senha errada
