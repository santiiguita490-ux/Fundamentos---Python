class Personas:
    def __init__(self,nombre,edad):
        self.nombre = nombre
        self.edad  = edad 

nombre = input("ingrese su nombre: ")
edad = int(input("ingrese su edad"))

e1 = Personas(nombre,edad)

nombre2 = input("ingrese su nombre")
edad2 = int(input("ingrese su edad"))

e2 = Personas(nombre2,edad2)

print(f"nombre: {e1.nombre}, edad: {e1.edad}")
print(f"nombre: {e2.nombre}, edad: {e2.edad}")
