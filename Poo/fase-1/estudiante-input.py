class Estudiante :
    def __init__(self,nombre,nota):
        self.nombre = nombre
        self.nota = nota 

    def mostrar_info(self):
        if self.nota >=3:
            estado = "Aprueba"
        else:
            estado = "Reprueba"
            return f"nombre: {self.nombre}, nota{self.nota},estado{self.estado}"

nombre= input("ingrese el nombr")
nota= float(input("ingrese su nota."))

el = Estudiante(nombre,nota)
print(el.mostrar_info())


