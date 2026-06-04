

class Estudiante :
    contadorAprobados = 0
    contadorNoAprobados = 0

    def __init__(self,nombre,nota):
        self.nombre = nombre
        self.nota = nota

        if self.nota >= 3:
            Estudiante.contadorAprobados += 1
        else:
            Estudiante.contadorNoAprobados += 1

    def mostrar_info(self):
        if self.nota >= 3:
            estado = "aprobado"
        else:
            estado = "reprueba"
        return f"nombre: {self.nombre} nota: {self.nota} estado: {self.estado}"
    
estudent = []

for i in range(3):
    print(f"\nregristro del estuadiante {i +1}")
    nombre = input("nombre:")

    while True:
        nota= float(input("ingrese la nota (0-5)"))
        if nota >=0 and nota <=5:
            break
        else:
            print("nota no valida")
e = Estudiante(nombre,nota)
estudent.append(e)

print("\nlista de estudiante ")
for est in estudent:
    print(est.mostrar_info())

    print("\n--- Resumen ---")
    print("Aprobados:",Estudiante.contadorAprobados)
    print("Reprobados:",Estudiante.contadorNoAprobados)
