class RobotLucha:

    fuerzaMaxima = 10
    bonus = 3

    ventajas = {
        "fuego": "planta",
        "planta": "agua",
        "agua": "fuego"
    }

    def __init__(self, nombre, tipo, fuerza):
        self.nombre = nombre
        self.tipo = tipo
        self.fuerza = max(1, min(fuerza, self.fuerzaMaxima))
        self.vivo = True
        self.victorias = 0

    def agregarFuerza(self, valor):
        if self.vivo:
            self.fuerza = min(
                self.fuerza + valor,
                self.fuerzaMaxima
            )

    def poder(self, otroRobot):
        poderTotal = self.fuerza

        if RobotLucha.ventajas[self.tipo] == otroRobot.tipo:
            poderTotal += RobotLucha.bonus

        return poderTotal

    def luchar(self, otroRobot):

        if not self.vivo or not otroRobot.vivo or self is otroRobot:
            return None

        poderPropio = self.poder(otroRobot)
        poderRival = otroRobot.poder(self)

        if poderPropio > poderRival:
            self.fuerza = max(1, self.fuerza - poderRival)
            self.victorias += 1
            otroRobot.vivo = False
            return self

        elif poderRival > poderPropio:
            otroRobot.fuerza = max(1, otroRobot.fuerza - poderPropio)
            otroRobot.victorias += 1
            self.vivo = False
            return otroRobot

        else:
            self.vivo = False
            otroRobot.vivo = False
            return None


def torneo(robots):

    if len(robots) == 0:
        return None

    campeon = None

    for robot in robots:

        if not robot.vivo:
            continue

        if campeon is None:
            campeon = robot
            continue

        ganador = campeon.luchar(robot)

        if ganador is None:
            campeon = None

        else:
            campeon = ganador
            campeon.agregarFuerza(4)

    return campeon


r1 = RobotLucha("Fénix", "fuego", 8)
r2 = RobotLucha("Aqua", "agua", 7)
r3 = RobotLucha("Flora", "planta", 6)

campeon = torneo([r1, r2, r3])

if campeon is not None:
    print("Campeón:", campeon.nombre)
    print("Victorias:", campeon.victorias)
else:
    print("No quedó ningún campeón")