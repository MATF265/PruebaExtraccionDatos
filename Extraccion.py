import sys #Se importa la libreria sys para leer los argumentos en consola

MAX_NUM = 100  # Constante, valor máximo del conjunto

class ConjuntoNumeros:
    def __init__(self, n = MAX_NUM): #Se crea constructor que contendrá el valor de la constante
        self.n = n #Se agrega el valor al argumento de la clase
        self._set_num_rango = set(range(1, n + 1)) #Se crea el conjunto de datos que va desde el 1 hasta n

    def extraer_num(self, num: int): #Función para extraer el numero del conjunto de datos
        if num < 1 or num > self.n: #Si el numéro a extraer es menor que 1 y mayor al valor de n
            raise ValueError(f"El número debe estar entre 1 y {self.n}.") #Se genera un error
        if num not in self._set_num_rango: #Si el número ya fue extraido
            raise ValueError("El número ya fue extraído.") #Se genera el error
        self._set_num_rango.remove(num) #Se extrae el numero del conjunto de datos

    def calcula_valor_extraido(self) -> int: # Se crea función para calcular el valor extraido
        valor_origin = self.n * (self.n + 1) // 2 #Se aplica la formula para obtener el valor total de n, como si fuera el conjunto de datos completo del 1 a n
        valor_actual = sum(self._set_num_rango) #Se realiza la suma de todos los valores del conjunto de datos, excepto el que ya se extrajo
        return valor_origin - valor_actual #Se retorna la resta entre el valor original y el valor actual ya con el numero extraido y el resultado sería el valor que el usuario decidio extraer

def main(): #Función de arranque
    if len(sys.argv) != 2: #Si se tiene un total de argumentos diferente de 2
        print("Error: No se agregó un argumento válido para realizar la extracción.\nEjemplo: Extraccion.py <50>") #Se genera el error
        sys.exit(1) #Se termina el flujo del código
    try: #Se crea un try anidado para controlar la conversión a entero del argumento recibido
        num = int(sys.argv[1]) #Se convierte el argumento recibido a entero
    except ValueError: #Si ocurre algún error en la conversión
        print("Error: El argumento debe ser un número entero (por ejemplo, 45).") #Se manda error al usuario
        sys.exit(1) #Se termina el flujo del código

    try: #Se crea un try para controlar las excepciones
        ns = ConjuntoNumeros() #Se manda a llamar a la clase donde definimos el conjunto de los numéros
        ns.extraer_num(num) #Mandamos a llamar a la función para extraer el numéro que se recibió como argumento
        print(f"El número extraído fue: {ns.calcula_valor_extraido()}") #Se muestra el numéro extraido realizando los cálculos necesarios
    except ValueError as e: #Si ocurre algún error durante la ejecución
        print(f"Error: {e}") #Se muestra al usuario

if __name__ == "__main__": #Si se está llamando a la función
    main() #Se inicia el proceso
