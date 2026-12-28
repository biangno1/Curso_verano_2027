def mas_cercano(conjunto, numero):
    mejor = None
    for n in conjunto:
        if mejor is None or abs(n - numero) < abs(mejor - numero):
            mejor = n
        return mejor

print(mas_cercano({4, 8, 69}, 7))