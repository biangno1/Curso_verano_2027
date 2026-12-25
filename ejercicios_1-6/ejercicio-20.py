#dados tres lados, determinar si no forman un triangulo
#valido, o si es equilatero, isoceles o escaleno
#cada lado debe ser mayor que cero y menor que
#la suma de los otros dos.

a = int(input("lado 1:"))
b = int(input("lado 2:"))
c = int(input("lado 3:"))
if a < b + c and b < a + c and c < a + b:
    if a == b and b ==c:
        print("equilatero")
        elif a == b:
            print("isosceles")
            elif b == c:
                print("isosceles")
                elif a == c:
                    print("isosceles")
                    else:
                        print("escaleno")
                        else:
                            print("no es un tirangulo valido")


# Martu: Rehacer. La indentación de los bloques if/elif/else es incorrecta, lo que provoca errores de sintaxis... :)