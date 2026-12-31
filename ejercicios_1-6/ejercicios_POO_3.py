class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def calcular_area(self):
        return 3.1416 * self.radio ** 2

    def calcular_perimetro(self):
        return 2 * 3.1416 * self.radio

c1 = Circulo(5)

print(c1.calcular_area())
print(c1.calcular_perimetro())

# Martu: Excelente! Como tip, te recomiendo que importes la librería math y uses math.pi en lugar de 3.1416 para mayor precisión.