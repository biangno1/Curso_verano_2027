#el programa genera un numero secreto entre 1 y 100
#el usuario debe adivinarlo. despues de cada intento
#se indica si el secreto es mayor o menor. al acertar
#se lo felicita y se imprime la cantidad de intentos.

import ramdom
nume = ramdom.randint(1,100)
intentos = 0
while 0 < 1:
    intento = int(input("numero:"))
    intentos += 1
    if nume < intento:
        print("el secreto es menor")
        elif intento < nume:
            print("secreto es mayor")
            else:
            print("¡felicitaciones!
            intentos:", intentos)
break

# Martu: Rehacer. La librería random está mal escrita (ramdom). Además, la indentación de los bloques if/elif/else es incorrecta y el print 
# final tiene errores de sintaxis.