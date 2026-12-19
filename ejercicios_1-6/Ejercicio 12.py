# Dada una cadena, generar una nueva cadena colocando primero los caracteres de las
# posiciones pares y luego los de las posiciones impares.
# A partir de la cadena cifrada, reconstruir la cadena original. Debe funcionar tanto
# para cadenas de longitud par como impar.
# Ejemplo: "ABCDEFG" → "ACEGBDF" → "ABCDEFG"

cadena = "ABCDEFG"

cifrada = cadena[::2] + cadena[1::2]
print(cifrada)

mitad = (len(cifrada) + 1) // 2
pares = cifrada[:mitad]
impares = cifrada[mitad:]

original = ""
for i in range(len(pares)):
    original = original + pares[i]
    if i < len(impares): # NOTE (Martu): Buena optimización para evitar un if adicional!!
        original = original + impares[i]

print(original)

# Martu: Genial!!