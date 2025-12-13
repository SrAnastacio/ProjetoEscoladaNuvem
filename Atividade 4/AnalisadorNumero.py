# Analisador de números pares e ímpares

quantidade = int(input("Quantos números você deseja digitar? "))

pares = 0
impares = 0

for i in range(1, quantidade + 1):
    numero = int(input(f"Digite o número {i}: "))

    if numero % 2 == 0:
        print("Número par")
        pares += 1
    else:
        print("Número ímpar")
        impares += 1

print("\nResultado final:")
print(f"Quantidade de números pares: {pares}")
print(f"Quantidade de números ímpares: {impares}")
