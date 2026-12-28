def contar_digito(cadena):
    contador = 0

    for caracter in cadena:
        if caracter.isdigit():
          contador += 1
    return contador 


print(contar_digito("hi, how are you, i fine, i'm 2367 years old"))

# Martu: Bien!!