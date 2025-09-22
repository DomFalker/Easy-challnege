contador_positivo=0
contador_negativo=0


big= 0            #variaveis "globais?"
small = 0

for i in range(1,6):
    numero=int(input("Digite o numero que deseja: "))

    if numero > 0:
        contador_positivo += 1                          # aonde conta os positivos e os negativos
    elif numero < 0:
        contador_negativo +=1
#####################################################
    if numero > big:
        big = numero
    elif numero < small:                                # aonde o numero que for maior ocupa o big e o menor o small sempre se revesando caso haja alguem maior oub menor
        small = numero

print("-------------------------------------------")
print(f"numero positivos: {contador_positivo}")
print(f"numeros negativos: {contador_negativo}")
print(f"Maior numero: {big}")                        #prints e organização final
print(f"Menor numero: {small}")