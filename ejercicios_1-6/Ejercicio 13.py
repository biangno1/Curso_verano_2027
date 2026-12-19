# Dada una cadena, imprimir True si cumple simultáneamente las siguientes condiciones,
# o False en caso contrario:
# Tiene exactamente nueve caracteres.
# Sus primeros tres caracteres son iguales a los últimos tres, pero en orden inverso.
# Los tres caracteres centrales son diferentes entre sí.
# Ejemplo: "ABC123CBA" → True.
# Ejemplo: "ABC121CBA" → False.

cadena = "ABC123CBA"

resultado = False

if len(cadena) == 9:
    inicio = cadena[:3]
    centro = cadena[3:6]
    final = cadena[6:]
    if inicio == final[::-1] and centro[0] != centro[1] and centro[0] != centro[2] and centro[1] != centro[2]:
        resultado = True

print(resultado)

# Martu: Muy bien! TODO: Te invito a que busques un poco acerca de los conjuntos y cómo podrían simplificar la 
# condición final... :)
