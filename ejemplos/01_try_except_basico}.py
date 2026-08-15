"""
01_try_except_basico.py
Sección del material: "Try-except"

Explicación:
En Python, los errores durante la ejecución se llaman EXCEPCIONES.
Si no se manejan, detienen el programa. El bloque try/except funciona
como un "plan B": Python intenta ejecutar el código dentro de try, y
si algo falla, en vez de detener el programa, ejecuta el código de
except.
"""

# ---------------------------------------------------------
# Ejemplo básico: dividir entre cero con except genérico
# ---------------------------------------------------------
print("--- Ejemplo 1: try-except genérico ---")
try:
    numero1 = 10
    numero2 = 0
    resultado = numero1 / numero2
    print(f"El resultado es: {resultado}")
except:
    print("¡Ups! No se puede dividir entre cero.")


# ---------------------------------------------------------
# Capturando excepciones específicas
# Explicación: es buena práctica capturar tipos concretos de error
# (ZeroDivisionError, ValueError) en vez de un except genérico, porque
# así podemos dar una respuesta distinta según qué falló.
# ---------------------------------------------------------
print("\n--- Ejemplo 2: excepciones específicas ---")
try:
    numero = int(input("Introduce un número: "))
    resultado = 100 / numero
    print(f"100 dividido por {numero} es {resultado}")
except ZeroDivisionError:
    print("No puedes dividir entre cero.")
except ValueError:
    print("Debes introducir un número válido.")


# ---------------------------------------------------------
# Accediendo a la información de la excepción
# Explicación: con "except TipoError as variable" podemos guardar el
# objeto de la excepción y leer su mensaje con print(variable).
# ---------------------------------------------------------
print("\n--- Ejemplo 3: acceder a la información del error (as error) ---")
try:
    with open("archivo_inexistente.txt", "r") as archivo:
        contenido = archivo.read()
except FileNotFoundError as error:
    print(f"Error: {error}")
    print("Creando un archivo nuevo...")
    with open("archivo_inexistente.txt", "w") as archivo:
        archivo.write("Este es un archivo nuevo")


# ---------------------------------------------------------
# Combinando múltiples excepciones en una tupla
# Explicación: si varias excepciones deben manejarse igual, se agrupan
# en una tupla dentro de un mismo except.
# ---------------------------------------------------------
print("\n--- Ejemplo 4: combinando excepciones con una tupla ---")
try:
    archivo = open("datos.txt", "w")
    archivo.write("0")
    archivo.close()

    archivo = open("datos.txt", "r")
    valor = int(archivo.readline().strip())
    resultado = 100 / valor
except (FileNotFoundError, ValueError, ZeroDivisionError) as e:
    print(f"Ocurrió un error: {type(e).__name__}")
    print(f"Descripción: {e}")
finally:
    archivo.close()


# ---------------------------------------------------------
# Uso práctico: validar entrada de usuario en un bucle
# Explicación: la función sigue pidiendo el dato hasta que sea válido,
# capturando ValueError cada vez que la conversión falla.
# ---------------------------------------------------------
print("\n--- Ejemplo 5: validación de entrada en bucle ---")


def obtener_edad():
    while True:
        try:
            edad = int(input("¿Cuál es tu edad? "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            return edad
        except ValueError:
            print("Por favor, introduce un número entero.")


edad_usuario = obtener_edad()
print(f"Tu edad es: {edad_usuario}")