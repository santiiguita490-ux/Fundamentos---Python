  
class Estudiante:
    def __init__(self,nombre,nota,):
        self.nombre = nombre
        self.nota = nota
    
    def mostrar_info(self):
        if self.nota>= 3:
              estado = "Aprueba"
        else:
               estado ="Repruba" 
        return f"nombre: {self.nombre}, nota{self.nota},estado{self.estado}"
    
    

el = Estudiante("juan ",3.9)
print(el.mostrar_info())

