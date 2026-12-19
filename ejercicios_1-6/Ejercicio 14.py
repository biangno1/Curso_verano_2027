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

a = set(soccer)
b = set(rescue)

print("En total:", len(a | b))
print("En ambas:", len(a & b))
print("En una sola:", len(a ^ b))

# Martu: Muy bien! TODO: Te invito a resolver este ejercicio usando bucles en lugar de conjuntos!