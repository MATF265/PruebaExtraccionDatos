## Prueba Técnica – Sección 2

Problema: Encontrar el número faltante de un conjunto de los primeros 100 números naturales (1–100) después de extraer uno.

## Objetivo

Implementar una clase que represente el conjunto de números.

Implementar un método para extraer un número.

Calcular cuál número fue extraído.

Validar que el argumento sea un número válido (entero, dentro del rango).

Ejecutar el programa con un argumento en consola.


## Tecnologías utilizadas

Lenguaje: Python 3.x

Librerías externas: Ninguna (solo librerías estándar de Python - sys).



## Ejecución

Desde la terminal, posicionarse en la carpeta del proyecto y ejecutar:
python Extraccion.py <numero>

Ejemplo:
python Extraccion.py 45

Salida:
El número extraído fue: 45



## Manejo de errores

Sin argumento: python Extraccion.py

Salida:
Error: No se agregó un argumento válido para realizar la extracción.
Ejemplo: Extraccion.py <50>


Argumento no entero: 
python Extraccion.py e

Salida:
Error: El argumento debe ser un número entero (por ejemplo, 45).

Número fuera de rango: 
python Extraccion.py 150

Salida:
Error: El número debe estar entre 1 y 100.

Número ya extraido:
python Extraccion.py 45

Salida: 
Error: El número ya fue extraído.


## Explicación técnica
ConjuntoNumeros: clase que inicializa un conjunto (set) con números del 1 hasta MAX_NUM que para este ejercicio es 100.

extraer_num: elimina un número del conjunto validando que sea correcto y no repetido.

calcula_valor_extraido: utiliza la fórmula matemática de la suma de 1..n para calcular cuál número falta:

main: gestiona la entrada desde consola (sys.argv) y captura excepciones para mostrar mensajes claros al usuario.

if __name__ == "__main__":: asegura que el script se ejecute solo cuando se corre directamente desde consola.


## Conclusión

Este programa demuestra:

Manejo de clases y métodos en Python.

Validación de entradas por consola.

Uso de conjuntos (set) para modelar un rango de datos.

Control de excepciones para una experiencia de usuario clara.