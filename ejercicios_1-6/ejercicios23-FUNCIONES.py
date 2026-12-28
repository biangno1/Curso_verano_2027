def puntos_al_comienzo(cadena):
    cantidad = 0
    for letra in cadena:
        if letra == ".":
            cantidad = cantidad + 1
        else:
          break # NOTE (Martu): OJO con la indentación!!!
    return cantidad

print(puntos_al_comienzo("..a................casa"))

# Martu: Excelente!!