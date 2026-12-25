# Dadas dos listas con los nombres de los participantes de dos competencias, que pueden
# contener nombres repetidos, determinar:
# Cuántas personas distintas participaron en total.
# Cuántas participaron en ambas competencias.
# Cuántas participaron en una sola competencia.
# Ejemplo: soccer = ["Ana", "Juan", "Pedro", "Ana"]
# rescue = ["Pedro", "Lucía", "Ana", "Sofía"]
# Resultado: 5 en total, 2 en ambas y 3 en una sola.

soccer = ["Ana", "Juan", "Pedro", "Ana"]
rescue = ["Pedro", "Lucía", "Ana", "Sofía"]

distintos = []


for nombre in soccer:
    if nombre not in distintos:
        distintos.append(nombre)

for nombre in rescue:
    if nombre not in distintos:
        distintos.append(nombre)

ambas = 0

for nombre in distintos:
    if nombre in soccer and nombre in rescue:
        ambas = ambas + 1

una_sola = len(distintos) - ambas

print("En total:", len(distintos))
print("En ambas:", ambas)
print("En una sola:", una_sola)

print("En total:", len(a | b))
print("En ambas:", len(a & b))
print("En una sola:", len(a ^ b))

# Martu: Muy bien! TODO: Te invito a resolver este ejercicio usando bucles en lugar de conjuntos!
