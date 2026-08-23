class Usuario:
    def __init__(self, id: int, nombre: str, correo: str):
        if id <= 0:
            raise ValueError("El ID debe ser mayor que 0.")

        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")

        if not correo.strip():
            raise ValueError("El correo no puede estar vacío.")

        self.id = id
        self.nombre = nombre
        self.correo = correo

    def __str__(self) -> str:
        return (
            f"ID: {self.id} | "
            f"Nombre: {self.nombre} | "
            f"Correo: {self.correo}"
        )