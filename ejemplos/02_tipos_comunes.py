"""
02_tipos_comunes.py
Sección del material: "Tipos comunes"

Explicación:
Python trae excepciones predefinidas para los errores más frecuentes.
Conocerlas permite manejar cada una de forma específica en vez de usar
siempre un except genérico. Se agrupan por el tipo de operación que
las provoca: matemáticas, tipos de datos, índices/claves, archivos,
atributos/nombres e importaciones.
"""

# ---------------------------------------------------------
# Excepciones relacionadas con operaciones matemáticas
# ---------------------------------------------------------
print("--- ZeroDivisionError ---")
try:
    resultado = 5 / 0
except ZeroDivisionError:
    print("No es posible dividir entre cero")

print("\n--- OverflowError ---")
try:
    resultado = 10.0 ** 1000000  # número demasiado grande para representarse
except OverflowError:
    print("El número es demasiado grande para ser representado")


# ---------------------------------------------------------
# Excepciones relacionadas con tipos de datos
# ---------------------------------------------------------
print("\n--- TypeError ---")
try:
    resultado = "42" + 10  # no se puede sumar string + entero
except TypeError:
    print("No se pueden sumar tipos diferentes")

print("\n--- ValueError ---")
try:
    numero = int("abc")  # cadena no numérica
except ValueError:
    print("La cadena no representa un número válido")


# ---------------------------------------------------------
# Excepciones relacionadas con índices y claves
# ---------------------------------------------------------
print("\n--- IndexError ---")
try:
    lista = [1, 2, 3]
    elemento = lista[10]
except IndexError:
    print("El índice está fuera del rango de la lista")

print("\n--- KeyError ---")
try:
    diccionario = {"nombre": "Ana", "edad": 25}
    valor = diccionario["telefono"]
except KeyError:
    print("La clave 'telefono' no existe en el diccionario")


# ---------------------------------------------------------
# Excepciones relacionadas con archivos
# ---------------------------------------------------------
print("\n--- FileNotFoundError ---")
try:
    with open("archivo_inexistente_2.txt", "r") as archivo:
        contenido = archivo.read()
except FileNotFoundError:
    print("El archivo no existe")

print("\n--- PermissionError ---")
print("(Nota: si ejecutas esto como administrador/root, Python puede no")
print(" respetar la restricción y el error no se lanzará. Es un")
print(" comportamiento normal del sistema operativo, no del código.)")
import os
import stat

# Creamos un archivo propio y le quitamos permisos de escritura,
# para provocar el error de forma controlada (en vez de depender de
# rutas del sistema como /etc/passwd, que varían según el usuario
# que ejecute el programa).
ruta_protegida = "archivo_protegido.txt"
with open(ruta_protegida, "w") as f:
    f.write("contenido inicial")
os.chmod(ruta_protegida, stat.S_IREAD)  # deja el archivo solo de lectura

try:
    with open(ruta_protegida, "w") as archivo:
        archivo.write("datos")
except PermissionError:
    print("No tienes permisos para modificar este archivo")
finally:
    os.chmod(ruta_protegida, stat.S_IWRITE | stat.S_IREAD)  # restaurar permisos


# ---------------------------------------------------------
# Excepciones relacionadas con atributos y nombres
# ---------------------------------------------------------
print("\n--- AttributeError ---")
try:
    texto = "Hola"
    longitud = texto.size  # el método correcto sería len(texto)
except AttributeError:
    print("El objeto string no tiene el atributo 'size'")

print("\n--- NameError ---")
try:
    print(variable_no_definida)
except NameError:
    print("La variable no está definida")


# ---------------------------------------------------------
# Excepciones relacionadas con importaciones
# ---------------------------------------------------------
print("\n--- ImportError ---")
try:
    import biblioteca_inexistente
except ImportError:
    print("No se pudo importar el módulo")

print("\n--- ModuleNotFoundError (subclase de ImportError) ---")
try:
    import modulo_que_no_existe
except ModuleNotFoundError:
    print("El módulo no existe")


# ---------------------------------------------------------
# Jerarquía de excepciones
# Explicación: todas las excepciones heredan de BaseException, y la
# mayoría de las que usamos heredan de Exception. Si capturamos
# Exception, capturamos casi cualquier error estándar.
# ---------------------------------------------------------
print("\n--- Capturando por la clase base Exception ---")
try:
    resultado = int("abc") / 0
except Exception as e:
    print(f"Se produjo un error: {type(e).__name__}")
    print(f"Descripción: {e}")


# ---------------------------------------------------------
# Identificando el tipo de excepción dinámicamente
# ---------------------------------------------------------
print("\n--- Identificar el tipo de excepción con type(e).__name__ ---")
try:
    resultado = 10 / 0
except Exception as e:
    print(f"Error de tipo: {type(e).__name__}")
    print(f"Descripción: {e}")


# ---------------------------------------------------------
# Excepciones en bibliotecas externas (referencia, no se ejecuta)
# Explicación: librerías de terceros como "requests" definen sus
# propias excepciones. No se ejecuta aquí porque requiere conexión
# a un servidor externo real, pero se deja documentado el patrón.
# ---------------------------------------------------------
# import requests
#
# try:
#     respuesta = requests.get("https://api.ejemplo.com/datos", timeout=1)
#     respuesta.raise_for_status()
# except requests.exceptions.ConnectionError:
#     print("No se pudo conectar al servidor")
# except requests.exceptions.Timeout:
#     print("La solicitud excedió el tiempo de espera")
# except requests.exceptions.HTTPError as e:
#     print(f"Error HTTP: {e}")