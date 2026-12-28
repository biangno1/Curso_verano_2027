def dividir_en_pares(cadena):
    if len(cadena) % 2 == 1:
        cadena = cadena + "-"
    pares = []
    for i in range(0, len(cadena), 2):
        pares.append(cadena[i:i+2])
    return pares

print(dividir_en_pares("uno ejemplo"))

# Martu: Muy bien!!