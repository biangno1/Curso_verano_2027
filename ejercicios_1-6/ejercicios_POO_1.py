class Perro:
    def  __init__(self, color, nombre, raza):

        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0

    def mostrar_datos(self):
            print(self.color)
            print(self.nombre)
            print(self.raza)
            print(self.edad)

    def feliz_cumple(self):
            self.edad += 1

p1 = Perro("blanco", "odi", "minitoy")
p1.mostrar_datos()
p1.feliz_cumple()
p1.mostrar_datos()
            
# Martu: Muy bien!! Eso sí, tené cuidado con la indentación. Poner enunciado!!!!