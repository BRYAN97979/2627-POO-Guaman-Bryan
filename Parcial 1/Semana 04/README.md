# Semana 4: Sistema modular de gestión de restaurante

## Nombre completo

Bryan Guaman

## Descripción

Este proyecto representa de forma básica un restaurante. Permite registrar productos y clientes, y mostrar la información almacenada en consola. Las clases `Producto` y `Cliente` representan los datos del sistema; la clase `Restaurante` administra sus listas.

## Estructura del proyecto

```text
Semana 04/
├── README.md
└── restaurante_app/
    ├── modelos/
    │   ├── __init__.py
    │   ├── producto.py
    │   └── cliente.py
    ├── servicios/
    │   ├── __init__.py
    │   └── restaurante.py
    └── main.py
```

Los modelos contienen las clases que representan las entidades del restaurante. El servicio se encarga de registrar y mostrar productos y clientes. `main.py` crea los objetos, los registra en el restaurante y coordina la demostración del sistema.

## Ejecución

Desde la raíz del repositorio, ejecuta:

```powershell
python ".\Parcial 1\Semana 04\restaurante_app\main.py"
```

## Reflexión

Organizar el software en módulos ayuda a encontrar y mantener el código con mayor facilidad. Separar responsabilidades permite que cada clase se enfoque en una tarea: los modelos describen los datos, el servicio gestiona las operaciones y el archivo principal coordina la ejecución. Así, los cambios en una parte del sistema afectan menos a las demás.
