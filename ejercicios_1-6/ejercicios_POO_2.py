class Perro:
    def  __init__(self, color, nombre, raza  ):

        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0
        self.hambre = 3

    def mostrar_datos(self):
            print(self.color)
            print(self.nombre)
            print(self.raza)
            print(self.edad)
            print(self.hambre)

    def feliz_cumple(self):
            self.edad += 1

    def comer(self, cantidad):
          self.hambre -= cantidad

          if self.hambre < 0:
                self.hambre = 0

          if self.hambre == 0:
             print("ya no tengo hambre")


p1 = Perro("blanco", "odi", "minitoy")
p1.mostrar_datos()
p1.feliz_cumple()
p1.comer(10)
p1.mostrar_datos()

# Martu: Rehacer para que el perro no pueda tener hambre negativa... :)