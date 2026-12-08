# Semana 3: Comparación entre Programación Tradicional y POO

## Nombre completo

Bryan Guaman

## Descripción

Esta tarea presenta dos soluciones equivalentes para registrar y mostrar la información básica de mascotas. Los datos mínimos utilizados son el nombre, la especie y la edad.

### Programación Tradicional

La carpeta `programacion_tradicional` contiene el archivo `tradicional.py`. El programa utiliza funciones y variables para solicitar los datos por teclado, validar la edad y mostrar la información registrada. No utiliza clases ni objetos.

### Programación Orientada a Objetos

La carpeta `programacion_poo` contiene los archivos `mascota.py` y `main.py`. La clase `Mascota` encapsula los atributos `nombre`, `especie` y `edad`, además de los métodos `mostrar_informacion()` y `hacer_sonido()`. El programa principal crea al menos dos objetos y ejecuta sus métodos.

## Reflexión sobre las diferencias

En la programación tradicional, los datos y las operaciones se administran por separado mediante variables y funciones. Esta aproximación es sencilla para problemas pequeños, pero puede volverse más difícil de organizar cuando aumentan los datos y las acciones relacionadas.

En la programación orientada a objetos, la información y las operaciones relacionadas se reúnen dentro de una clase. Cada objeto tiene sus propios atributos y puede usar los métodos definidos en la clase. Esto mejora la organización, la reutilización y la abstracción del código, especialmente en sistemas de mayor tamaño.

## Ejecución

Abre PowerShell en la carpeta raíz del repositorio y ejecuta estos comandos. Las comillas dobles deben rodear la ruta completa porque contiene espacios; en PowerShell no agregues barras invertidas antes de las comillas:

```powershell
python ".\Parcial 1\Semana 03\programacion_tradicional\tradicional.py"
python ".\Parcial 1\Semana 03\programacion_poo\main.py"
```
