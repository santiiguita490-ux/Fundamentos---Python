# =====================================
# CLASE PRODUCTO
# =====================================

class Producto:

    def __init__(self, codigo, nombre, precio, cantidad, categoria):

        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.categoria = categoria

    def mostrar_info(self):

        return (
            f"Codigo: {self.codigo}, "
            f"Nombre: {self.nombre}, "
            f"Precio: {self.precio}, "
            f"Cantidad: {self.cantidad}, "
            f"Categoria: {self.categoria}"
        )


# =====================================
# CLASE SISTEMA INVENTARIO
# =====================================

class SistemaInventario:

    def __init__(self):

        self.productos = []

    # =====================================
    # REGISTRAR PRODUCTO
    # =====================================

    def registrar_producto(self):

        codigo = input("Codigo del producto: ")

        # VALIDAR CODIGO REPETIDO
        for prod in self.productos:

            if prod.codigo == codigo:
                print("Error: El codigo ya existe")
                return

        nombre = input("Nombre: ")
        categoria = input("Categoria: ")

        # VALIDAR CAMPOS VACIOS
        if nombre == "" or categoria == "":
            print("No se permiten campos vacios")
            return

        precio = float(input("Precio: "))
        cantidad = int(input("Cantidad: "))

        # VALIDAR PRECIO
        if precio < 0:
            print("El precio no puede ser negativo")
            return

        # VALIDAR CANTIDAD
        if cantidad < 0:
            print("La cantidad no puede ser negativa")
            return

        nuevo_producto = Producto(
            codigo,
            nombre,
            precio,
            cantidad,
            categoria
        )

        self.productos.append(nuevo_producto)

        print("Producto registrado correctamente")

    # =====================================
    # MOSTRAR PRODUCTOS
    # =====================================

    def mostrar_productos(self):

        if len(self.productos) == 0:
            print("No hay productos registrados")

        else:

            print("\n===== LISTA DE PRODUCTOS =====")

            for prod in self.productos:
                print(prod.mostrar_info())

    # =====================================
    # BUSCAR PRODUCTO
    # =====================================

    def buscar_producto(self):

        opcion = input(
            "Buscar por:\n"
            "1. Codigo\n"
            "2. Nombre\n"
            "Seleccione una opcion: "
        )

        # BUSCAR POR CODIGO
        if opcion == "1":

            codigo_buscar = input(
                "Ingrese el codigo: "
            )

            for prod in self.productos:

                if prod.codigo == codigo_buscar:

                    print("\nProducto encontrado")
                    print(prod.mostrar_info())
                    return

        # BUSCAR POR NOMBRE
        elif opcion == "2":

            nombre_buscar = input(
                "Ingrese el nombre: "
            )

            for prod in self.productos:

                if prod.nombre.lower() == nombre_buscar.lower():

                    print("\nProducto encontrado")
                    print(prod.mostrar_info())
                    return

        print("Producto no encontrado")

    # =====================================
    # ELIMINAR PRODUCTO
    # =====================================

    def eliminar_producto(self):

        codigo_eliminar = input(
            "Ingrese el codigo del producto a eliminar: "
        )

        for prod in self.productos:

            if prod.codigo == codigo_eliminar:

                self.productos.remove(prod)

                print("Producto eliminado correctamente")
                return

        print("Producto no encontrado")

    # =====================================
    # ACTUALIZAR PRODUCTO
    # =====================================

    def actualizar_producto(self):

        codigo_buscar = input(
            "Ingrese el codigo del producto: "
        )

        for prod in self.productos:

            if prod.codigo == codigo_buscar:

                nuevo_precio = float(
                    input("Nuevo precio: ")
                )

                nueva_cantidad = int(
                    input("Nueva cantidad: ")
                )

                nueva_categoria = input(
                    "Nueva categoria: "
                )

                # VALIDACIONES
                if nuevo_precio < 0:
                    print("Precio invalido")
                    return

                if nueva_cantidad < 0:
                    print("Cantidad invalida")
                    return

                prod.precio = nuevo_precio
                prod.cantidad = nueva_cantidad
                prod.categoria = nueva_categoria

                print("Producto actualizado correctamente")
                return

        print("Producto no encontrado")

    # =====================================
    # CALCULAR TOTAL INVENTARIO
    # =====================================

    def calcular_total_inventario(self):

        if len(self.productos) == 0:

            print("No hay productos registrados")
            return

        total = 0

        for prod in self.productos:

            total += prod.precio * prod.cantidad

        print(f"Valor total del inventario: {total}")

    # =====================================
    # MOSTRAR PRODUCTOS AGOTADOS
    # =====================================

    def mostrar_agotados(self):

        encontrados = False

        for prod in self.productos:

            if prod.cantidad == 0:

                print(prod.mostrar_info())
                encontrados = True

        if encontrados == False:
            print("No hay productos agotados")

    # =====================================
    # GUARDAR ARCHIVO TXT
    # =====================================

    def guardar_archivo(self):

        with open("inventario.txt", "w") as archivo:

            for prod in self.productos:

                archivo.write(
                    prod.mostrar_info() + "\n"
                )

        print("Archivo guardado correctamente")

    # =====================================
    # MENU
    # =====================================

    def menu(self):

        while True:

            print("""
======== MENU ========

1. Registrar producto
2. Mostrar productos
3. Buscar producto
4. Eliminar producto
5. Actualizar producto
6. Calcular total inventario
7. Mostrar agotados
8. Guardar archivo
9. Salir

======================
""")

            opcion = input(
                "Seleccione una opcion: "
            )

            # REGISTRAR
            if opcion == "1":
                self.registrar_producto()

            # MOSTRAR
            elif opcion == "2":
                self.mostrar_productos()

            # BUSCAR
            elif opcion == "3":
                self.buscar_producto()

            # ELIMINAR
            elif opcion == "4":
                self.eliminar_producto()

            # ACTUALIZAR
            elif opcion == "5":
                self.actualizar_producto()

            # TOTAL INVENTARIO
            elif opcion == "6":
                self.calcular_total_inventario()

            # AGOTADOS
            elif opcion == "7":
                self.mostrar_agotados()
