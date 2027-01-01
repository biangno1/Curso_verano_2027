import math


class Circulo:

    def __init__(self, x, y, radio):
        self.x = x
        self.y = y
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def perimetro(self):
        return 2 * math.pi * self.radio

    def escalar(self, factor):
        self.radio *= factor

    def distancia(self, x, y):
        return math.sqrt(
            (x - self.x) ** 2 + (y - self.y) ** 2
        )

    def contienePunto(self, x, y):
        return self.distancia(x, y) <= self.radio

    def relacion(self, otroCirculo):
        distanciaCentros = self.distancia(
            otroCirculo.x, otroCirculo.y
        )

        sumaRadios = self.radio + otroCirculo.radio
        diferenciaRadios = abs(
            self.radio - otroCirculo.radio
        )

        if distanciaCentros > sumaRadios:
            return "separados"

        elif distanciaCentros <= diferenciaRadios:
            return "uno dentro del otro"

        else:
            return "se tocan"


def esSeguro(x, y, zonas):

    for circulo in zonas:
        if circulo.contienePunto(x, y):
            return False

    return True


def caminoSeguro(puntos, zonas):

    for punto in puntos:
        if not esSeguro(punto[0], punto[1], zonas):
            return punto

    return None


c1 = Circulo(0, 0, 5)
c2 = Circulo(10, 0, 3)

print(c1.area())
print(c1.perimetro())
print(c1.contienePunto(2, 2))
print(c1.relacion(c2))

zonas = [c1, c2]
puntos = [(1, 1), (6, 6), (10, 0)]

print(esSeguro(1, 1, zonas))
print(caminoSeguro(puntos, zonas))