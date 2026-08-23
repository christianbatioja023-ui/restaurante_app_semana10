# Restaurante App - Semana 10

## Nombre del estudiante

Christian Vladimir Batioja Plaza

## Descripción del proyecto

Este proyecto corresponde a la Semana 10 de la asignatura de Programación Orientada a Objetos.

El sistema permite administrar productos de un restaurante mediante una aplicación de consola. En esta semana se incorporó la persistencia de datos utilizando archivos JSON, permitiendo que los productos registrados permanezcan almacenados aunque el programa sea cerrado.

El sistema permite registrar, listar, buscar, actualizar y eliminar productos.

## Estructura del proyecto

```text
restaurante_app/
├── datos/
│   └── productos.json
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
├── main.py
└── README.md
```

## Responsabilidad de los componentes

### Producto

La clase `Producto` representa los productos del restaurante. Contiene los datos del producto, sus validaciones y el método `to_dict()`, utilizado para convertir el objeto en una estructura compatible con JSON.

### Usuario

La clase `Usuario` representa a los usuarios del sistema. En esta semana no se realiza persistencia de usuarios.

### Restaurante

La clase `Restaurante` administra la colección de productos y contiene las operaciones para registrar, listar, buscar, actualizar y eliminar productos.

### ArchivoServicio

La clase `ArchivoServicio` se encarga exclusivamente de la persistencia de los productos. Utiliza `json.load()` para cargar información y `json.dump()` para guardar los productos en el archivo JSON.

### main.py

Es el punto de entrada del programa. Se encarga de mostrar el menú, solicitar información mediante `input()`, coordinar las operaciones y cargar o guardar los productos cuando corresponde.

### productos.json

Es el archivo utilizado para almacenar los productos de forma permanente. Los productos se almacenan como una lista de diccionarios en formato JSON.

## Persistencia de productos

Al iniciar el programa se intenta leer el archivo:

```text
datos/productos.json
```

La información almacenada se recupera mediante `json.load()`.

Después, cada registro válido se utiliza para crear nuevamente un objeto `Producto`. De esta manera, el programa continúa trabajando con objetos y no únicamente con diccionarios.

Cuando se registra, actualiza o elimina un producto, la colección se guarda nuevamente utilizando `json.dump()`.

## Manejo de excepciones

El proyecto controla diferentes situaciones que pueden ocurrir durante la ejecución:

* `FileNotFoundError`: permite iniciar el programa cuando todavía no existe el archivo JSON.
* `json.JSONDecodeError`: controla archivos que contienen un formato JSON inválido.
* `PermissionError`: controla problemas relacionados con los permisos de lectura o escritura.
* `KeyError`: controla registros JSON que no contienen alguna de las claves esperadas.
* `ValueError`: controla datos inválidos ingresados por el usuario y las validaciones de los productos.

## Instrucciones para ejecutar

1. Abrir una terminal dentro de la carpeta `restaurante_app`.
2. Ejecutar el siguiente comando:

```bash
python main.py
```

3. Seleccionar una opción del menú.
4. Registrar productos utilizando la opción correspondiente.
5. Los productos se guardan automáticamente en `datos/productos.json`.

## Comprobación de persistencia

Para comprobar que la persistencia funciona correctamente se realizó el siguiente procedimiento:

1. Se ejecutó `main.py`.
2. Se registró un producto.
3. Se verificó que el producto apareciera en `datos/productos.json`.
4. Se cerró completamente el programa.
5. Se ejecutó nuevamente `main.py`.
6. Se listaron los productos.
7. Se comprobó que el producto registrado anteriormente continuara disponible.

La prueba confirmó que los productos permanecen almacenados después de cerrar y volver a ejecutar la aplicación.

## Conclusión

La mejora implementada permite que los productos del restaurante dejen de depender únicamente de la memoria temporal del programa. Mediante el uso de archivos JSON, los datos pueden guardarse, cargarse y reconstruirse como objetos `Producto`, manteniendo la organización modular del proyecto y permitiendo conservar la información entre diferentes ejecuciones.
