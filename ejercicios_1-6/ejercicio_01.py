# Dado un número entero, imprimir la cantidad de dígitos.

numero = int(input("Ingresá un número entero: "))

# abs() saca el signo, así -123 también cuenta 3 dígitos
cantidad = len(str(abs(numero)))
print("Cantidad de dígitos:", cantidad)
