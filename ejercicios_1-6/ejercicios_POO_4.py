class RobotLucha:
    def __init__(self, fuerza):
        self.fuerza = fuerza
        self.vivo = True

    def agregar_fuerza(self, valor):
        self.fuerza += valor

        if self.fuerza > 10:
            self.fuerza = 10

    def luchar(self, otroRobot):

        if self.fuerza > otroRobot.fuerza:
             self.fuerza -= otroRobot.fuerza
             otroRobot.vivo = False
             return True
        else:
            otroRobot.fuerza -= self.fuerza
            self.vivo = False
            return False

r1 = RobotLucha(8)
r2 = RobotLucha(6)

print(r1.fuerza)
print(r2.fuerza)
print(r1.luchar(r2))
print(r1.fuerza)
print(r2.vivo)

# Martu: Rehacer. El código ahora mismo da error, ya que le falta el parámetro 'valor' en el método agregar_fuerza. Una vez termines eso, 
# como TODO podrías hacer que la fuerza se disminuya también cuando el robot pierde una lucha.