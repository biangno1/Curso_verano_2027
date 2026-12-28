def segunda_aparicion(c1,c2):
    primera = c1.find(c2)
    if primera == -1:
        return None
    segunda = c1.find(c2, primera + 1)
    if segunda == -1:
        return None
    return segunda
print(segunda_aparicion("abcabcabcabc", "abc"))

# Martu: Impecable!! :)