"""
03_else_finally.py
Sección del material: "Else y finally"

Explicación:
- else: se ejecuta ÚNICAMENTE si NO ocurrió ninguna excepción en el try.
  Sirve para separar el código que puede fallar del código que depende
  de que haya salido bien.
- finally: se ejecuta SIEMPRE, haya o no excepción. Se usa para tareas
  de limpieza (cerrar archivos, conexiones) o para registrar que un
  proceso terminó.
"""

# ---------------------------------------------------------
# else básico
# ---------------------------------------------------------
print("--- Ejemplo 1: else básico ---")
try:
    numero = int(input("Introduce un número: "))
    resultado = 100 / numero
except ValueError:
    print("Debes introducir un número válido.")
except ZeroDivisionError:
    print("No puedes dividir entre cero.")
else:
    print(f"El resultado es: {resultado}")
    # Este código solo se ejecuta si NO hubo excepciones


# ---------------------------------------------------------
# else con manejo de archivos
# ---------------------------------------------------------
print("\n--- Ejemplo 2: else con archivos ---")
try:
    archivo = open("datos_prueba.txt", "w")
    archivo.write("contenido de prueba")
    archivo.close()

    archivo = open("datos_prueba.txt", "r")
    contenido = archivo.read()
except FileNotFoundError:
    print("El archivo no existe.")
    contenido = ""
else:
    print("Archivo leído correctamente.")
    archivo.close()  # Solo cerramos si se abrió con éxito


# ---------------------------------------------------------
# finally básico
# ---------------------------------------------------------
print("\n--- Ejemplo 3: finally básico ---")
try:
    archivo = open("registro.txt", "w")
    archivo.write("Operación iniciada\n")
    numero_ingresado = int(input("Introduce un número: "))
    resultado = 10 / numero_ingresado
    archivo.write(f"Resultado: {resultado}\n")
except ZeroDivisionError:
    archivo.write("Error: División por cero\n")
except ValueError:
    archivo.write("Error: Valor no válido\n")
finally:
    archivo.write("Operación finalizada\n")
    archivo.close()  # el archivo se cierra siempre
    print("Proceso completado")


# ---------------------------------------------------------
# Combinando else y finally
# ---------------------------------------------------------
print("\n--- Ejemplo 4: else + finally combinados ---")
try:
    archivo = open("datos_prueba.txt", "r")
    contenido = archivo.read()
except FileNotFoundError:
    print("El archivo no existe, se creará uno nuevo.")
    archivo = open("datos_prueba.txt", "w")
    archivo.write("Archivo creado automáticamente")
else:
    print(f"Contenido leído: {contenido}")
finally:
    print("Operación de archivo completada.")
    archivo.close()


# ---------------------------------------------------------
# Orden de ejecución de try / except / else / finally
# ---------------------------------------------------------
print("\n--- Ejemplo 5: orden de ejecución ---")


def demostrar_orden():
    try:
        print("1. Ejecutando bloque try")
        # Descomentar para generar una excepción:
        # x = 1 / 0
    except ZeroDivisionError:
        print("2. Ejecutando bloque except")
    else:
        print("3. Ejecutando bloque else")
    finally:
        print("4. Ejecutando bloque finally")

    print("5. Continuando después del bloque try")


demostrar_orden()


# ---------------------------------------------------------
# finally se ejecuta ANTES de que se devuelva un return
# ---------------------------------------------------------
print("\n--- Ejemplo 6: finally con return ---")


def dividir(a, b):
    try:
        resultado = a / b
        return resultado
    except ZeroDivisionError:
        print("Error: División por cero")
        return None
    finally:
        print("División finalizada")  # se ejecuta antes de devolver el valor


print(dividir(10, 2))  # imprime "División finalizada" y luego 5.0
print(dividir(10, 0))  # imprime "Error...", "División finalizada" y luego None