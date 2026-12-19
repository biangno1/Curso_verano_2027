# Dada una lista y un número entero positivo N, desplazar los primeros N elementos
# al final de la lista. El valor de N es menor a la longitud de la lista.
# Ejemplo: [10, 20, 30, 40, 50], N = 3 → [40, 50, 10, 20, 30]

lista = [10, 20, 30, 40, 50]
n = 3

lista = lista[n:] + lista[:n]
print(lista)

# Martu: Muy bien!