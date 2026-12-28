def puntos_al_comienzo(cadena):
    cantidad = 0
    for letra in cadena:
        if letra == ".":
            cantidad = cantidad + 1
        else:
          break
    return cantidad

print(puntos_al_comienzo(".......a................casa"))