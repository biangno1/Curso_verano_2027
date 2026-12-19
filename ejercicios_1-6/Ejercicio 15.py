# Un robot explora un terreno representado por un diccionario cuyas claves son tuplas de
# coordenadas (x, y) y cuyos valores indican el contenido de cada posición.
# Dada la posición actual del robot y un desplazamiento (dx, dy):
# Calcular las coordenadas de destino.
# Indicar si el destino pertenece a la zona explorada.
# Indicar si es posible desplazarse hasta allí (la posición debe estar registrada y no
# contener un obstáculo). El programa debe funcionar también cuando el destino no existe
# en el diccionario, sin generar un error.

mapa = {(0, 0): "libre", (1, 0): "obstaculo", (2, 0): "libre", (0, 1): "victima", (1, 1): "libre"}

posicion = (0, 0)
dx = 2
dy = 0

destino = (posicion[0] + dx, posicion[1] + dy)
en_zona = destino in mapa
puede_ir = en_zona and mapa[destino] != "obstaculo"

print("Destino:", destino)
print("Está en la zona explorada:", en_zona)
print("Puede desplazarse:", puede_ir)

# Martu: Excelente!!
