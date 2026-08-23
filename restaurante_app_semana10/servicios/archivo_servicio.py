import json

from modelos.producto import Producto


class ArchivoServicio:
    def __init__(self, ruta_archivo: str):
        self.ruta_archivo = ruta_archivo

    def guardar_productos(self, productos: list[Producto]) -> None:
        datos = [producto.to_dict() for producto in productos]

        try:
            with open(
                self.ruta_archivo,
                "w",
                encoding="utf-8"
            ) as archivo:
                json.dump(datos, archivo, ensure_ascii=False, indent=4)

        except PermissionError:
            raise PermissionError(
                "No se tienen permisos para escribir el archivo."
            )

    def cargar_productos(self) -> list[Producto]:
        try:
            with open(
                self.ruta_archivo,
                "r",
                encoding="utf-8"
            ) as archivo:
                datos = json.load(archivo)

            if not isinstance(datos, list):
                raise ValueError(
                    "El archivo JSON debe contener una lista de productos."
                )

            productos: list[Producto] = []

            for registro in datos:
                try:
                    producto = Producto(
                        id=int(registro["id"]),
                        nombre=str(registro["nombre"]),
                        precio=float(registro["precio"]),
                        categoria=str(registro["categoria"])
                    )

                    productos.append(producto)

                except KeyError as error:
                    print(
                        f"Se omitió un registro porque falta la clave: {error}"
                    )

                except (ValueError, TypeError) as error:
                    print(
                        f"Se omitió un producto con datos inválidos: {error}"
                    )

            return productos

        except FileNotFoundError:
            return []

        except json.JSONDecodeError:
            print("El archivo productos.json no contiene un JSON válido.")
            return []

        except PermissionError:
            print(
                "No se tienen permisos para leer el archivo productos.json."
            )
            return []