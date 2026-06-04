from src.estadistica import calcular_promedio
from src.estadistica import promedio_diccionario
from src.estadistica import contar_aprobados
from src.estadistica import clasificar_notas

datos= [10,15,20,25,30]

resultado = calcular_promedio(datos)

print("El promedio de la lista es :",resultado) 

notas = {
    "Juan": 3.3,
    "Ana" : 4.5,
    "Pedro": 4.6,
    "Laura" : 3.9
} 
 
promedio_notas= promedio_diccionario(notas)
print("El promedio de las notas es:",promedio_notas)


aprobados = contar_aprobados(notas,3.5)
print("El numero de esrudiantes aprobados es:",aprobados)

clasificacion_notas = clasificar_notas(notas)
print("clasificacion de notas:",clasificacion_notas)
