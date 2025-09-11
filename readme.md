#  Clase Perro en Python

Este proyecto es un ejemplo básico en Python de cómo crear una clase para representar a un perro con atributos y métodos. La clase permite instanciar un objeto `Perro` con características como edad, nombre y color, y realizar acciones como **comer**, **jugar** y **acariciar**.

---

## Descripción

La clase `Perro` contiene:

- **Atributos**:
  - `nombre`: Nombre del perro.
  - `edad`: Edad del perro.
  - `color`: Color del perro.

- **Métodos**:
  - `comer()`: Muestra un mensaje indicando que el perro está comiendo.
  - `jugar()`: Muestra un mensaje indicando que el perro está jugando.
  - `acariciar()`: Muestra un mensaje indicando que estás acariciando al perro.

---

##  Ejemplo de uso

```python
# Crear un objeto de la clase Perro
mi_perro = Perro(2, "Firulais", "negro")

# Mostrar sus características
print(f"Mi perro se llama {mi_perro.nombre}, tiene {mi_perro.edad} años y es de color {mi_perro.color}.")

# Acciones del perro
mi_perro.jugar()
mi_perro.comer()
mi_perro.acariciar()
