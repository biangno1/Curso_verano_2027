# Dada una cadena, imprimir True si cumple simultáneamente las siguientes condiciones,
# o False en caso contrario:
# Tiene exactamente nueve caracteres.
# Sus primeros tres caracteres son iguales a los últimos tres, pero en orden inverso.
# Los tres caracteres centrales son diferentes entre sí.
# Ejemplo: "ABC123CBA" → True.
# Ejemplo: "ABC121CBA" → False.

cadena = "ABC133CBA"

resultado = False

if len(cadena) == 9:
    primeras = cadena[0:3]
    ultimas = cadena[6:9]
    centro = cadena[3:6]

    ultimas_al_reves = ultimas[::-1]
    sin_repetidos = set(centro)

    if primeras == ultimas_al_reves and len(sin_repetidos) == 3:
        resultado = True

print(resultado)

# Martu: Excelente!!! :)