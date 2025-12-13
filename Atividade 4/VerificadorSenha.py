# Verificador de Senha

senha = input("Digite uma senha: ")

tem_numero = False

for caractere in senha:
    if caractere.isdigit():
        tem_numero = True
        break

if len(senha) >= 8 and tem_numero:
    print("Senha válida")
else:
    print("Senha inválida")
    print("Regras:")
    print("- Deve ter pelo menos 8 caracteres")
    print("- Deve conter pelo menos um número")
