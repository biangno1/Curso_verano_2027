#dada una lista de mediciones de un robot,
#generar una nueva lisya con las diferencias emtre 
#cada medicion y la anterior.


mediciones = [100, 85, 70, 75, 50]
diferencias = []
list(range(len(mediciones)-1)) # NOTE (Martu): Esto no es necesario... Con simplemente iterar sobre len(mediciones) -1 alcanza... 
for i in range(len(diferencias)):
    diferencias[i] = mediciones[i+1] - mediciones [i]
    print(diferencias)

# Martu: Rehacer. El bucle for está recorriendo una lista vacía (diferencias), por eso al ejecutar el código, no se imprime nada
# por pantalla...