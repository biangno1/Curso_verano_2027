class Perro:

    vacunasObligatorias = ["rabia", "moquillo", "parvovirus"]

    def __init__(self, color, nombre, raza):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0
        self.vacunasRecibidas = []
        self.hambre = 3
        self.energia = 5

    def etapa(self):
        if self.edad < 1:
            return "cachorro"
        elif self.edad <= 7:
            return "adulto"
        else:
            return "mayor"

    def edadHumana(self):
        if self.edad == 0:
            return 0
        elif self.edad == 1:
            return 15
        else:
            return 15 + 9 + (self.edad - 2) * 5

    def felizCumple(self):
        etapaAnterior = self.etapa()
        self.edad += 1

        if self.etapa() != etapaAnterior:
            print("El perro cambió de etapa:", self.etapa())

    def vacunar(self, vacuna):
        if vacuna not in self.vacunasRecibidas:
            self.vacunasRecibidas.append(vacuna)
            return True
        return False

    def vacunasFaltantes(self):
        faltantes = []

        for vacuna in Perro.vacunasObligatorias:
            if vacuna not in self.vacunasRecibidas:
                faltantes.append(vacuna)

        return faltantes

    def mostrar(self):
        print(self.nombre, self.raza, self.color)
        print("Edad:", self.edad)
        print("Etapa:", self.etapa())
        print("Hambre:", self.hambre)
        print("Energía:", self.energia)

    def alimentar(self, cantidad):
        comidaUsada = min(cantidad, self.hambre)
        self.hambre -= comidaUsada

        if self.hambre == 0:
            print(self.nombre, "¡Estoy lleno!")

        return cantidad - comidaUsada

    def puedeJugar(self):
        return self.energia >= 2 and self.hambre < 5

    def jugar(self, otroPerro):
        if self == otroPerro:
            return False

        if self.puedeJugar() and otroPerro.puedeJugar():
            self.energia -= 2
            otroPerro.energia -= 2

            self.hambre = min(5, self.hambre + 1)
            otroPerro.hambre = min(5, otroPerro.hambre + 1)

            return True

        return False

    def dormir(self):
        self.energia = 5
        self.hambre = min(5, self.hambre + 1)


def repartirComida(perros, porciones):

    while porciones > 0:

        disponibles = [
            perro for perro in perros if perro.hambre > 0
        ]

        if len(disponibles) == 0:
            break

        perroElegido = disponibles[0]

        for perro in disponibles:
            if perro.hambre > perroElegido.hambre:
                perroElegido = perro

        perroElegido.alimentar(1)
        porciones -= 1

    return porciones


p1 = Perro("negro", "Luna", "caniche")
p2 = Perro("blanco", "Odi", "caniche")

print(repartirComida([p1, p2], 5))