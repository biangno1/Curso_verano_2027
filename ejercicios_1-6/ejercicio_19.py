#dado un numero entero positivo, repetir
#si es par, dividirlo por 2;
#si es impar, multiplicarlo por 3 y sumar 1
#terminar al llegar a 1.

numero = int(input("numero positivo: "))
operaciones = 0

print(numero)

while numero != 1:
    if numero % 2 == 0:
        numero = numero // 2
    else:
        numero = numero * 3 + 1

    operaciones += 1
    print(numero)

print("operaciones:", operaciones)

# Martu: Rehacer. Los errores de sintaxis (indentación) hacen que no se pueda ejecutar el código.

# Martu: Genial!:)