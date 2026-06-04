
productos = {
    "Arroz:": 2500,
    "Leche:": 3000,
    "Pan:":  1500,
    "Huevos:": 5000
}  

contador = 0
for precio in productos.values():
    if precio < 2000:
        contador += 1
print("productos baratos:",contador)