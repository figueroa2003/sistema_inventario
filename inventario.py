# Clase Inventario
# Contiene una lista de productos y métodos para gestionarlos.

from producto import Producto

class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        """
        Agrega un producto si el ID no está repetido.
        """
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("❌ Error: Ya existe un producto con ese ID.")
                return False
        self.productos.append(producto)
        print("✅ Producto añadido con éxito.")
        return True

    def eliminar_producto(self, id_producto):
        """
        Elimina un producto por su ID.
        """
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                print("✅ Producto eliminado correctamente.")
                return True
        print("❌ No se encontró un producto con ese ID.")
        return False

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        """
        Actualiza cantidad o precio de un producto.
        """
        for p in self.productos:
            if p.get_id() == id_producto:
                if nueva_cantidad is not None:
                    p.set_cantidad(nueva_cantidad)
                if nuevo_precio is not None:
                    p.set_precio(nuevo_precio)
                print("✅ Producto actualizado correctamente.")
                return True
        print("❌ No se encontró un producto con ese ID.")
        return False

    def buscar_por_nombre(self, nombre):
        """
        Busca productos que contengan el nombre (parcial o completo).
        """
        resultados = [p for p in self.productos if nombre.lower() in p.get_nombre().lower()]
        if resultados:
            print("🔍 Resultados de la búsqueda:")
            for p in resultados:
                print(p)
        else:
            print("❌ No se encontraron productos con ese nombre.")

    def mostrar_todos(self):
        """
        Muestra todos los productos en el inventario.
        """
        if not self.productos:
            print("📦 Inventario vacío.")
        else:
            print("📦 Inventario actual:")
            for p in self.productos:
                print(p)
