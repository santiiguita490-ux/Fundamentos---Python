
productos = {
    "Arroz:": 2500,
    "Leche:": 3000,
    "Pan:":  1500,
    "Huevos:": 5000
}  

# mayor = 0
# producto_mayor = ""

# for nombre ,precio in productos.items():
#     if precio > mayor:
#         mayor = precio 
#         producto_mayor = nombre
# print("producto mas costoso",nombre,"-",mayor) 

precio = list(productos.values())
mayor =precio[0]
productos_mayor = ""

for nombre,precio in productos.values():
    if precio > mayor:
        mayor = precio 
        productos_mayor = nombre
print("productos mas costoso:",nombre,"-",mayor)