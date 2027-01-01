class Perro:

    vacunasObligatorias = ["rabia", "moquillo", "parvovirus"]

    def __init__(self, color, nombre, raza):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0
        self.vacunasRecibidas = []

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
        else:
            return False

    def vacunasFaltantes(self):
        faltantes = []

        for vacuna in Perro.vacunasObligatorias:
            if vacuna not in self.vacunasRecibidas:
                faltantes.append(vacuna)

        return faltantes

    def mostrar(self):
        print(
            self.nombre,
            "(" + self.raza + ", " + self.color + ")",
            "Edad:", self.edad,
            "(" + str(self.edadHumana()) + " en años humanos)",
            "Etapa:", self.etapa()
        )

        print("Le faltan", len(self.vacunasFaltantes()),
              "vacunas obligatorias")


p1 = Perro("negro", "Luna", "caniche")

p1.felizCumple()
p1.felizCumple()
p1.felizCumple()

p1.vacunar("rabia")

p1.mostrar()