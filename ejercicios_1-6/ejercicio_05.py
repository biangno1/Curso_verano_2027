# ¿Existe un método "opuesto" a join? Buscarlo y dar un ejemplo de uso.
# "1,2,3,4,5" -> [1, 2, 3, 4, 5]

# Sí: el opuesto de join es split.
# join une una lista en una cadena; split separa una cadena en una lista.

texto = "1,2,3,4,5"

# split corta la cadena en cada coma (queda una lista de textos)
partes = texto.split(",")
print(partes)  # ['1', '2', '3', '4', '5']

# Convertimos cada elemento a número entero
numeros = []
for parte in partes:
    numeros.append(int(parte))

print(numeros)  # [1, 2, 3, 4, 5]

# Martu Bien!!! Aunque no es necesario convertir a enteros la lista... :)
