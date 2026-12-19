# Dado un número entero, imprimir la cantidad de ceros que hay al final del número.

numero = 15010

texto = str(numero)
print(len(texto) - len(texto.rstrip("0")))

# Martu: Muy bien!