# ===== REVISÃO: acesso com usuário, senha OU autorização =====
# Libera se (usuário "admin" E senha certa) OU autorização "S"

usuario = str(input("Digite seu usuário:"))
senha = str(input("Digite sua senha:"))
autorizacao = str(input("Voçê possui autorização?"))

# and = as DUAS partes precisam ser verdadeiras
# or  = basta UMA parte verdadeira
# Os parênteses agrupam: primeiro resolve (usuario and senha), depois o "or"
if (usuario == "admin" and senha == "monster123") or autorizacao == "S":
    print("Acesso liberado!!")
else:
    print("Acesso negado.")
# Atenção: "S" maiúsculo. Se digitar "s", falha. Use autorizacao.upper() == "S" para aceitar os dois.
