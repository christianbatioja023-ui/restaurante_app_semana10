class Producto:
    def __init__(self, id: int, nombre: str, precio: float, categoria: str):
        if id <= 0:
            raise ValueError("El ID debe ser mayor que 0.")

        if not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")

        if precio <= 0:
            raise ValueError("El precio debe ser mayor que 0.")

        if not categoria.strip():
            raise ValueError("La categoría no puede estar vacía.")

        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nombre": self.nombre,
            "precio": self.precio,
            "categoria": self.categoria
        }

    def __str__(self) -> str:
        return (
            f"ID: {self.id} | "
            f"Nombre: {self.nombre} | "
            f"Precio: ${self.precio:.2f} | "
            f"Categoría: {self.categoria}"
        )