# Programa principal con menú interactivo
from inventario import Inventario
from producto import Producto

def menu():
    inventario = Inventario()

    while True:
        print("\n📋 Sistema de Gestión de Inventario")
        print("1. Añadir producto")
        print("2. Eliminar producto")
        print("3. Actualizar producto")
        print("4. Buscar producto por nombre")
        print("5. Mostrar todos los productos")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                id_prod = int(input("Ingrese ID único: "))
                nombre = input("Ingrese nombre: ")
                cantidad = int(input("Ingrese cantidad: "))
                precio = float(input("Ingrese precio: "))
                nuevo_producto = Producto(id_prod, nombre, cantidad, precio)
                inventario.agregar_producto(nuevo_producto)
            except ValueError:
                print("❌ Error: Datos inválidos.")

        elif opcion == "2":
            try:
                id_prod = int(input("Ingrese ID del producto a eliminar: "))
                inventario.eliminar_producto(id_prod)
            except ValueError:
                print("❌ Error: ID inválido.")

        elif opcion == "3":
            try:
                id_prod = int(input("Ingrese ID del producto a actualizar: "))
                cantidad = input("Nueva cantidad (enter para omitir): ")
                precio = input("Nuevo precio (enter para omitir): ")

                cantidad = int(cantidad) if cantidad else None
                precio = float(precio) if precio else None

                inventario.actualizar_producto(id_prod, cantidad, precio)
            except ValueError:
                print("❌ Error: Datos inválidos.")

        elif opcion == "4":
            nombre = input("Ingrese nombre o parte del nombre: ")
            inventario.buscar_por_nombre(nombre)

        elif opcion == "5":
            inventario.mostrar_todos()

        elif opcion == "6":
            print("👋 Saliendo del sistema...")
            break
        else:
            print("❌ Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    menu()
