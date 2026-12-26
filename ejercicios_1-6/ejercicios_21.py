#decisiones de un robot, sensorse frontal, izquierdo y derecho (1 al 40 al azar)
#obstaculo: menos de 20 cm
#frente libre: avanzar
#frente y ambos lados con obstaculo: retroceder.
#ambos lados libres: girar al lado de mayor distancia
#(en empate, a la derecha)
#un solo lado libre: girar hacia ese lado.

import random
for i in range(20):
    frontal = random.randint(1, 40)
    izquierdo = random.randint(1, 40)
    derecho = random.randint(1, 40)
    print(frontal, izquierdo, derecho)
    if frontal >= 20:
        print("avanzar")
    elif izquierdo < 20 and derecho < 20:
        print("retroceder")
    elif izquierdo < 20:
        print("girar a la derecha")
    elif derecho < 20:
        print("girar a la izquierda")
    elif izquierdo > derecho:
        print("girar a la izquierda")
    else:
        print("girar a la derecha")

# Martu: Rehacer. La librería random está mal escrita (ramdom), y la función randint también está mal escrita (randin). Además, la indentación de los 
# bloques if/elif/else es incorrecta!

# Martu: Rehacer. El ejercicio pide que, el bloque de código que armaste correctamente, se ejecute 20 veces...