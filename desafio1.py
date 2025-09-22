contador_positivo= 0                          # a cada número positivo e negativo ele soma mais 1 e no fim printa o total
contador_negativo= 0

for i in range (1, 6):
    numero = int(input("Digite o numero: "))        # ele repete até 5 vezes a pergunta

    if numero < 0:
        contador_negativo +=1                           

    elif numero > 0:                                    # a cada numero digitado ele faz a matematica e então soma
        contador_positivo +=1

print("========================================")           # pra deixar o terminal organizado

print(f"numero positivos: {contador_positivo}")                       
print(f"numero negativos: {contador_negativo}")