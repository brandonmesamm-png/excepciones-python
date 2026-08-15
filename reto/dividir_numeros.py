"""
Reto - Manejo de excepciones
GA1-220501096-01-AA1-EV05

La función dividir_numeros():
- Solicita al usuario dos números mediante input().
- Convierte los datos ingresados a enteros.
- Realiza la división del primer número entre el segundo.
- Maneja ValueError (si el usuario no ingresa un número entero válido)
  y ZeroDivisionError (si el segundo número es 0).
- Muestra mensajes personalizados de error.
- Ejecuta un bloque finally que siempre imprime "Operación finalizada".
"""


def dividir_numeros():
    try:
        primer_numero = int(input("Ingrese el primer número: "))
        segundo_numero = int(input("Ingrese el segundo número: "))
        resultado = primer_numero / segundo_numero

    except ValueError:
        print("Error: debe ingresar únicamente números enteros.")

    except ZeroDivisionError:
        print("Error: no es posible dividir entre cero.")

    else:
        print(f"Resultado de la división: {primer_numero} / {segundo_numero} = {resultado}")

    finally:
        print("Operación finalizada")


if __name__ == "__main__":
    dividir_numeros()