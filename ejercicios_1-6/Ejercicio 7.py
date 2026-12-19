# Dada una lista, el primer elemento debe pasar al final. Si la lista está vacía o tiene un único elemento, debe quedar igual.

lista = [1, 2, 3, 4]

if len(lista) > 1:
    primero = lista.pop(0)
    lista.append(primero)

print(lista)

# Martu: Excelente!

# TODO: ORDENAR LOS EJERCICIOS EN CARPETAS!!