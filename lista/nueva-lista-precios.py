
precios = [2500,1500,3000,5000]
 
precios_con_iva =[]

for precio in precios:
  impuesto = precio + (precio * 0.19)
  precios_con_iva.append(impuesto)
print("precio_con_iva",precios_con_iva)