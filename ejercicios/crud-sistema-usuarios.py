import re

# =====================================
# CLASE USUARIO
# =====================================

class Usuario:

    def __init__(self, documento, nombre, correo, rol, estado):

        self.documento = documento
        self.nombre = nombre
        self.correo = correo
        self.rol = rol
        self.estado = estado

    def mostrar_info(self):

        return (
            f"Documento: {self.documento}, "
            f"Nombre: {self.nombre}, "
            f"Correo: {self.correo}, "
            f"Rol: {self.rol}, "
            f"Estado: {self.estado}"
        )


# =====================================
# CLASE SISTEMA USUARIOS
# =====================================

class SistemaUsuarios:

    def __init__(self):

        self.usuarios = []

    # =====================================
    # VALIDAR CORREO
    # =====================================

    def validar_correo(self, correo):

        patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if re.match(patron, correo):
            return True

        return False

    # =====================================
    # REGISTRAR USUARIO
    # =====================================

    def registrar_usuario(self):

        documento = input("Documento: ")

        # VALIDAR DOCUMENTO REPETIDO
        for usu in self.usuarios:

            if usu.documento == documento:
                print("Error: El documento ya existe")
                return

        nombre = input("Nombre: ")
        correo = input("Correo: ")
        rol = input("Rol: ")
        estado = input("Estado (Activo/Inactivo): ")

        # VALIDAR CAMPOS VACIOS
        if (
            nombre == ""
            or correo == ""
            or rol == ""
            or estado == ""
        ):

            print("No se permiten campos vacios")
            return

        # VALIDAR CORREO
        if not self.validar_correo(correo):

            print("Correo invalido")
            return

        # VALIDAR ROL
        roles_validos = [
            "Administrador",
            "Aprendiz",
            "Instructor"
        ]

        if rol not in roles_validos:

            print("Rol invalido")
            return

        nuevo_usuario = Usuario(
            documento,
            nombre,
            correo,
            rol,
            estado
        )

        self.usuarios.append(nuevo_usuario)

        print("Usuario registrado correctamente")

    # =====================================
    # MOSTRAR USUARIOS
    # =====================================

    def mostrar_usuarios(self):

        if len(self.usuarios) == 0:

            print("No hay usuarios registrados")

        else:

            print("\n===== LISTA DE USUARIOS =====")

            for usu in self.usuarios:
                print(usu.mostrar_info())

    # =====================================
    # BUSCAR USUARIO
    # =====================================

    def buscar_usuario(self):

        opcion = input(
            "Buscar por:\n"
            "1. Documento\n"
            "2. Correo\n"
            "Seleccione una opcion: "
        )

        # BUSCAR POR DOCUMENTO
        if opcion == "1":

            documento_buscar = input(
                "Ingrese el documento: "
            )

            for usu in self.usuarios:

                if usu.documento == documento_buscar:

                    print("\nUsuario encontrado")
                    print(usu.mostrar_info())
                    return

        # BUSCAR POR CORREO
        elif opcion == "2":

            correo_buscar = input(
                "Ingrese el correo: "
            )

            for usu in self.usuarios:

                if usu.correo == correo_buscar:

                    print("\nUsuario encontrado")
                    print(usu.mostrar_info())
                    return

        print("Usuario no encontrado")

    # =====================================
    # ELIMINAR USUARIO
    # =====================================

    def eliminar_usuario(self):

        documento_eliminar = input(
            "Ingrese el documento del usuario a eliminar: "
        )

        for usu in self.usuarios:

            if usu.documento == documento_eliminar:

                self.usuarios.remove(usu)

                print("Usuario eliminado correctamente")
                return

        print("Usuario no encontrado")

    # =====================================
    # ACTUALIZAR USUARIO
    # =====================================

    def actualizar_usuario(self):

        documento_buscar = input(
            "Ingrese el documento del usuario: "
        )

        for usu in self.usuarios:

            if usu.documento == documento_buscar:

                nuevo_nombre = input(
                    "Nuevo nombre: "
                )

                nuevo_correo = input(
                    "Nuevo correo: "
                )

                nuevo_rol = input(
                    "Nuevo rol: "
                )

                nuevo_estado = input(
                    "Nuevo estado: "
                )

                # VALIDAR CORREO
                if not self.validar_correo(
                    nuevo_correo
                ):

                    print("Correo invalido")
                    return

                # VALIDAR ROL
                roles_validos = [
                    "Administrador",
                    "Aprendiz",
                    "Instructor"
                ]

                if nuevo_rol not in roles_validos:

                    print("Rol invalido")
                    return

                usu.nombre = nuevo_nombre
                usu.correo = nuevo_correo
                usu.rol = nuevo_rol
                usu.estado = nuevo_estado

                print("Usuario actualizado correctamente")
                return

        print("Usuario no encontrado")

    # =====================================
    # MOSTRAR USUARIOS ACTIVOS
    # =====================================

    def mostrar_activos(self):

        encontrados = False

        for usu in self.usuarios:

            if usu.estado.lower() == "activo":

                print(usu.mostrar_info())
                encontrados = True

        if encontrados == False:
            print("No hay usuarios activos")

    # =====================================
    # CONTAR USUARIOS POR ROL
    # =====================================

    def contar_roles(self):

        administradores = 0
        aprendices = 0
        instructores = 0

        for usu in self.usuarios:

            if usu.rol == "Administrador":
                administradores += 1

            elif usu.rol == "Aprendiz":
                aprendices += 1

            elif usu.rol == "Instructor":
                instructores += 1

        print(f"Administradores: {administradores}")
        print(f"Aprendices: {aprendices}")
        print(f"Instructores: {instructores}")

    # =====================================
    # GUARDAR ARCHIVO TXT
    # =====================================

    def guardar_archivo(self):

        with open("usuarios.txt", "w") as archivo:

            for usu in self.usuarios:

                archivo.write(
                    usu.mostrar_info() + "\n"
                )

        print("Archivo guardado correctamente")

    # =====================================
    # MENU
    # =====================================

    def menu(self):

        while True:

            print("""
======== MENU ========

1. Registrar usuario
2. Mostrar usuarios
3. Buscar usuario
4. Eliminar usuario
5. Actualizar usuario
6. Mostrar usuarios activos
7. Contar usuarios por rol
8. Guardar archivo
9. Salir

======================
""")

            opcion = input(
                "Seleccione una opcion: "
            )

            # REGISTRAR
            if opcion == "1":
                self.registrar_usuario()

            # MOSTRAR
            elif opcion == "2":
                self.mostrar_usuarios()

            # BUSCAR
            elif opcion == "3":
                self.buscar_usuario()

            # ELIMINAR
            elif opcion == "4":
                self.eliminar_usuario()

            # ACTUALIZAR
            elif opcion == "5":
                self.actualizar_usuario()

            # ACTIVOS
            elif opcion == "6":
                self.mostrar_activos()

            # CONTAR ROLES
            elif opcion == "7":
                self.contar_roles()

            # GUARDAR TXT
            elif opcion == "8":
                self.guardar_archivo()

            # SALIR
            elif opcion == "9":

                print("Saliendo del sistema...")
                break

            else:
                print("Opcion invalida")


# =====================================
# PROGRAMA PRINCIPAL
# =====================================

sistema = SistemaUsuarios()
sistema.menu()