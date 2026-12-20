# Dadas dos listas con los nombres de los participantes de dos competencias, que pueden
# contener nombres repetidos, determinar:
# Cuántas personas distintas participaron en total.
# Cuántas participaron en ambas competencias.
# Cuántas participaron en una sola competencia.
# Ejemplo: soccer = ["Ana", "Juan", "Pedro", "Ana"]
# rescue = ["Pedro", "Lucía", "Ana", "Sofía"]
# Resultado: 5 en total, 2 en ambas y 3 en una sola.

soccer = ["Ana", "Juan", "Pedro", "Ana"]
rescue = ["Pedro", "Lucía", "Sofía"]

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

# Martu: Muy bien!! Anque el ejercicio también podría resolverse usando conjuntos, esta solución me gusta mucho!! Siento que te hace
# entender mejor el paso a paso del problema.