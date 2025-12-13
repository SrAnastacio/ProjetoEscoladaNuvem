# Calculadora Básica

print("Calculadora Básica")
print("Escolha a operação:")
print("1 - Soma (+)")
print("2 - Subtração (-)")
print("3 - Multiplicação (*)")
print("4 - Divisão (/)")

opcao = input("Digite o número da operação (1/2/3/4): ")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

if opcao == "1":
    resultado = num1 + num2
    print(f"Resultado: {resultado}")
elif opcao == "2":
    resultado = num1 - num2
    print(f"Resultado: {resultado}")
elif opcao == "3":
    resultado = num1 * num2
    print(f"Resultado: {resultado}")
elif opcao == "4":
    if num2 == 0:
        print("Erro: divisão por zero não é permitida.")
    else:
        resultado = num1 / num2
        print(f"Resultado: {resultado}")
else:
    print("Opção inválida.")
