
productos = {
    "Arroz:": 2500,
    "Leche:": 3000,
    "Pan:":  1500,
    "Huevos:": 5000
}  

for nombre, precio in productos.items():
    if precio > 3000:
      print(nombre,"es caro COP",precio)