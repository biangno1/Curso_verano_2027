# Dada una cadena, imprimir la primer palabra (la cadena sólo contiene letras y espacios).

cadena = "amo la robótica"

palabras = cadena.split()

if len(palabras) > 0:
    print("Primer palabra:", palabras[0])
else:
    print("La cadena no tiene palabras")

# Martu: Excelente!!