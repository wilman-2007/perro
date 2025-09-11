class Perro:
    def __init__(self, edad, nombre, color):
        self.edad = edad
        self.nombre = nombre
        self.color = color

    def comer(self):
        print(f"Mi perro {self.nombre} está comiendo. ¡Yummy!")

    def jugar(self):
        print(f"Mi perro {self.nombre} está jugando. ¡Guau, guau!")

    def acariciar(self):
        print(f"Estoy acariciando a mi perro {self.nombre}. Le encanta.")

# Crear un objeto de la clase Perro
mi_perro = Perro(2, "Firulais", "negro")

# Mostrar sus características para confirmar que no cambiaron
print(f"Mi perro se llama {mi_perro.nombre}, tiene {mi_perro.edad} años y es de color {mi_perro.color}.")

print("\n¡Haciendo feliz a Firulais! ")

# Ahora, llama a las acciones que lo hacen feliz
mi_perro.jugar()
mi_perro.comer()
mi_perro.acariciar()
