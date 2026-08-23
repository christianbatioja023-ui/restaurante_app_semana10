from modelos.producto import Producto


class Restaurante:
    def __init__(self):
        self.productos: list[Producto] = []

    def registrar_producto(self, producto: Producto) -> None:
        if self.buscar_producto(producto.id) is not None:
            raise ValueError("Ya existe un producto con ese ID.")

        self.productos.append(producto)

    def listar_productos(self) -> list[Producto]:
        return self.productos

    def buscar_producto(self, id: int) -> Producto | None:
        for producto in self.productos:
            if producto.id == id:
                return producto

        return None

    def actualizar_producto(
        self,
        id: int,
        nombre: str,
        precio: float,
        categoria: str
    ) -> None:
        producto = self.buscar_producto(id)

        if producto is None:
            raise ValueError("No existe un producto con ese ID.")

        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")

        if precio <= 0:
            raise ValueError("El precio debe ser mayor que 0.")

        if not categoria.strip():
            raise ValueError("La categoría no puede estar vacía.")

        producto.nombre = nombre
        producto.precio = precio
        producto.categoria = categoria

    def eliminar_producto(self, id: int) -> None:
        producto = self.buscar_producto(id)

        if producto is None:
            raise ValueError("No existe un producto con ese ID.")

        self.productos.remove(producto)

    def cargar_productos(self, productos: list[Producto]) -> None:
        self.productos = productos