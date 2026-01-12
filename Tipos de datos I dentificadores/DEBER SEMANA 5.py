# -----------------------------------------------
# Programa: Conversor y Calculadora de Área
# Autor: Wilmer Ruperto Aucatoma Quishpe
# Descripción:
# Este programa convierte metros a centímetros
# y calcula el área de un rectángulo.
# -----------------------------------------------

# Solicitar el nombre del usuario (string)
user_name = input("Ingrese su nombre: ")

# Mostrar saludo
print("Hola", user_name, ", bienvenido al programa.")

# Solicitar una longitud en metros (float)
meters = float(input("Ingrese una cantidad en metros: "))

# Convertir metros a centímetros
centimeters = meters * 100

# Mostrar el resultado
print(meters, "metros equivalen a", centimeters, "centímetros.")

# Solicitar datos para calcular el área
length = float(input("Ingrese la longitud del rectángulo: "))
width = float(input("Ingrese el ancho del rectángulo: "))

# Calcular el área
area = length * width

# Mostrar el área
print("El área del rectángulo es:", area)

# Evaluar si el área es grande o pequeña (boolean)
is_large_area = area > 100

# Mostrar resultado lógico
print("¿El área es mayor a 100?", is_large_area)

# Mensaje final
print("Gracias por usar el programa.")
