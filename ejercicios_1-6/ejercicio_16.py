#analisis de palabras..
#dada una lista de palabras, generar un diccionario
#cuyas claves sean las palabras y cuyos valores
#sean la cantidad de letras.

lista = ["robot", "robotdos", "sensor", "dupont"]
diccionario = {}
for palabra in lista:
    diccionario[palabra] = len(palabra)
    print(diccionario)

# Martu: Rehacer. La definición del diccionario tiene errores, y eso provoca que el código falle. La parte lógica está bien!!!

# Martu: Bien!