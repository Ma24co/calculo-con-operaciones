
# Función para sumar dos números
def sumar(a, b):
    return a + b

# Función para restar dos números
def restar(a, b):
    return a - b

# Función para multiplicar dos números
def multiplicar(a, b):
    return a * b

# Función para dividir dos números
def dividir(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: División por cero"

# Uso de las funciones en la calculadora
print("Suma:", sumar(10, 5))
print("Resta:", restar(10, 5))
print("Multiplicación:", multiplicar(10, 5))
print("División:", dividir(10, 5))
print("División por cero:", dividir(10, 0))
# Función para calcular el total de una factura
# Función para calcular impuestos (ejemplo: 10% del subtotal)
def calcular_impuestos(subtotal):
    return subtotal * 0.10

# Función para aplicar descuentos (ejemplo: descuento fijo de 20)
def aplicar_descuentos():
    return 20.0

# Función para calcular el total de una factura
def calcular_factura():
    # Ejemplo: calcular el subtotal a partir de una lista de precios
    precios = [10.0, 70.0, 45.0]  # reemplaza con tus datos o lógica de entrada
    subtotal = sum(precios)
    impuestos = calcular_impuestos(subtotal)
    descuentos = aplicar_descuentos()
    total = subtotal + impuestos - descuentos
    return total