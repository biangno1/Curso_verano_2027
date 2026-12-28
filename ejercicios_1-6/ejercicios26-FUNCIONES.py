def cadena_invertida(cadena):
    invertida = ""

    for letra in cadena:
        invertida = letra + invertida
    return invertida

print(cadena_invertida("yanet hola"))

 # Martu: Rehacer. Al ingresar una cadena de más de una palabra, lo que debería suceder es que solo se invierta el orden de las 
 # letras dentro de la palabra, pero no el orden de las palabras en la cadena.