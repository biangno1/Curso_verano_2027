def cadena_invertida(cadena):
    palabras = cadena.split()
    resultado = []

    for palabra in palabras:
        invertida = ""

        for letra in palabra: #Gonzalo: está muy bien, pero lo podés hacer más fácil con slice!! 
            invertida = letra + invertida

        resultado.append(invertida)

    return " ".join(resultado)

print(cadena_invertida("yanet hola"))

# Martu: Muy bien!

