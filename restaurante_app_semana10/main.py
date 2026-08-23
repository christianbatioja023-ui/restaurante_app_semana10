from modelos.producto import Producto
from servicios.archivo_servicio import ArchivoServicio
from servicios.restaurante import Restaurante


RUTA_PRODUCTOS = "datos/productos.json"


def mostrar_menu() -> None:
    print("\n" + "=" * 40)
    print("       SISTEMA DE RESTAURANTE")
    print("=" * 40)
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=" * 40)


def registrar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:
    try:
        print("\n--- REGISTRAR PRODUCTO ---")

        id_producto = int(input("Ingrese el ID: "))
        nombre = input("Ingrese el nombre: ")
        precio = float(input("Ingrese el precio: "))
        categoria = input("Ingrese la categoría: ")

        producto = Producto(
            id=id_producto,
            nombre=nombre,
            precio=precio,
            categoria=categoria
        )

        restaurante.registrar_producto(producto)
        archivo_servicio.guardar_productos(
            restaurante.listar_productos()
        )

        print("Producto registrado correctamente.")

    except ValueError as error:
        print(f"Error: {error}")

    except PermissionError as error:
        print(f"Error de archivo: {error}")


def listar_productos(restaurante: Restaurante) -> None:
    print("\n--- LISTA DE PRODUCTOS ---")

    productos = restaurante.listar_productos()

    if not productos:
        print("No existen productos registrados.")
        return

    for producto in productos:
        print(producto)


def buscar_producto(restaurante: Restaurante) -> None:
    try:
        print("\n--- BUSCAR PRODUCTO ---")

        id_producto = int(input("Ingrese el ID del producto: "))

        producto = restaurante.buscar_producto(id_producto)

        if producto is None:
            print("Producto no encontrado.")
        else:
            print("\nProducto encontrado:")
            print(producto)

    except ValueError:
        print("El ID debe ser un número entero.")


def actualizar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:
    try:
        print("\n--- ACTUALIZAR PRODUCTO ---")

        id_producto = int(input("Ingrese el ID del producto: "))
        nombre = input("Ingrese el nuevo nombre: ")
        precio = float(input("Ingrese el nuevo precio: "))
        categoria = input("Ingrese la nueva categoría: ")

        restaurante.actualizar_producto(
            id_producto,
            nombre,
            precio,
            categoria
        )

        archivo_servicio.guardar_productos(
            restaurante.listar_productos()
        )

        print("Producto actualizado correctamente.")

    except ValueError as error:
        print(f"Error: {error}")

    except PermissionError as error:
        print(f"Error de archivo: {error}")


def eliminar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:
    try:
        print("\n--- ELIMINAR PRODUCTO ---")

        id_producto = int(input("Ingrese el ID del producto: "))

        restaurante.eliminar_producto(id_producto)

        archivo_servicio.guardar_productos(
            restaurante.listar_productos()
        )

        print("Producto eliminado correctamente.")

    except ValueError as error:
        print(f"Error: {error}")

    except PermissionError as error:
        print(f"Error de archivo: {error}")


def main() -> None:
    restaurante = Restaurante()
    archivo_servicio = ArchivoServicio(RUTA_PRODUCTOS)

    productos_cargados = archivo_servicio.cargar_productos()
    restaurante.cargar_productos(productos_cargados)

    print("\nProductos cargados correctamente.")
    print(f"Productos disponibles: {len(productos_cargados)}")

    while True:
        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_producto(restaurante, archivo_servicio)

        elif opcion == "2":
            listar_productos(restaurante)

        elif opcion == "3":
            buscar_producto(restaurante)

        elif opcion == "4":
            actualizar_producto(restaurante, archivo_servicio)

        elif opcion == "5":
            eliminar_producto(restaurante, archivo_servicio)

        elif opcion == "6":
            print("\nPrograma finalizado.")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()