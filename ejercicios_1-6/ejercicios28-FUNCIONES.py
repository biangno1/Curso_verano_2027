def mas_caros(m, productos):
    precios = []
    for p in productos:
        precios.append(p["pre"])
    precios.sort(reverse=True)
    corte = precios[m - 1]

    resultado = []
    for p in productos:
        if p["pre"] >= corte:
            resultado.append(p)
    return resultado

productos = [
    {"prod": "pan", "pre": 135},
    {"prod": "azucar", "pre": 230},
    {"prod": "chocolate", "pre": 310},
    ]

print(mas_caros(2, productos))

# Martu: Muy bien!!