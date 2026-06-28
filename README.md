# Sistema de Gestión de Restaurante

## Nombre del estudiante
Axel Dilan Yanes Urbano 

## Descripción del sistema
Sistema básico de gestión de restaurante desarrollado en Python con Programación Orientada a Objetos. Permite registrar productos del menú, gestionar clientes con sus mesas asignadas, agregar pedidos por cliente y calcular el total a pagar.

## Estructura del proyecto
```
restaurante_app/

├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py
```
- `modelos/producto.py`: clase que representa un plato o bebida del menú.
- `modelos/cliente.py`: clase que representa a un cliente registrado en el restaurante.
- `servicios/restaurante.py`: clase que administra las listas de productos y clientes.
- `main.py`: punto de inicio del programa, crea los objetos y muestra la información.

## Tipos de datos utilizados

| Tipo | Atributo | Clase |
|------|----------|-------|
| `str` | `nombre`, `categoria` | `Producto`, `Cliente`, `Restaurante` |
| `int` | `numero_mesa` | `Cliente` |
| `float` | `precio` | `Producto` |
| `bool` | `disponible`, `activo` | `Producto`, `Cliente` |
| `list` | `productos`, `clientes`, `pedidos` | `Restaurante`, `Cliente` |

## Reflexión
Los identificadores descriptivos permiten entender el propósito 
de cada elemento sin leer todo el código. Elegir el tipo de dato 
adecuado evita errores y representa mejor la información real. 
Las listas permiten almacenar múltiples objetos de forma ordenada. 
Estas prácticas hacen que el código sea más claro y fácil de mantener.