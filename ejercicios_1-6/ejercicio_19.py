#dado un numero entero positivo, repetir
#si es par, dividirlo por 2;
#si es impar, multiplicarlo por 3 y sumar 1
#terminar al llegar al 1. imprimir los valores
#y la cantidad de operaciones

numero = int(input("numero positivo:"))
operaciones = 0
print(numero)
while 1 < numero:
    resto 0 numero
    mitad = 0
    while 1 < resto:
        resto = resto - 2
        mitad += 1
        if resto == 0:
            numero = mitad
            else:
                numero = numero + numero +numero + 1
                operaciones += 1
                print(numero)
                print("operaciones:", operaciones)

# Martu: Rehacer. Los errores de sintaxis (indentación) hacen que no se pueda ejecutar el código.