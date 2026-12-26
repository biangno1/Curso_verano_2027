#el programa genera un numero secreto entre 1 y 100
#el usuario debe adivinarlo. despues de cada intento
#se indica si el secreto es mayor o menor. al acertar
#se lo felicita y se imprime la cantidad de intentos..

import random
numero = random.randint(1,100)
intentos = 0
while True:
    intento = int(input("numero:"))
    intentos += 1
    if numero < intento:
        print("el secreto es menor")
    elif numero > intento:
            print("secreto es mayor")
    else:
            print("¡felicitaciones!")
            print("intentos")
            print(intentos)
            print("intentos:", intentos)
            break

# Martu: Rehacer. La librería random está mal escrita (ramdom). Además, la indentación de los bloques if/elif/else es incorrecta y el print 
# final tiene errores de sintaxis.

# Martu: Está casi bien, solo falta corregir el print final para que muestre la variable intentos 
# en lugar de la cadena "intentos". También, tené cuidado con la indentación!