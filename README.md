# Manejo de Excepciones en Python

Evidencia GA1-220501096-01-AA1-EV05 — Python Intermedio: Manejo de Excepciones.

## Estructura del proyecto

```
excepciones/
├── ejemplos/
│   ├── 01_try_except_basico.py
│   ├── 02_tipos_comunes.py
│   ├── 03_else_finally.py
│   └── 04_raise_excepciones_personalizadas.py
├── reto/
│   └── dividir_numeros.py
└── README.md
```

## ¿Qué son las excepciones?

Una excepción es un error que ocurre **durante la ejecución** de un programa (no al escribir el código, sino al correrlo) y que, si no se maneja, detiene el programa por completo. Por ejemplo, pedirle al usuario un número y que escriba texto, o dividir entre cero. En vez de dejar que el programa se caiga, Python permite **anticipar esos errores** y decidir qué hacer cuando ocurren, usando los bloques `try`, `except`, `else` y `finally`.

## Diferencia entre `except`, `else` y `finally`

| Bloque | ¿Cuándo se ejecuta? |
|---|---|
| `try` | Contiene el código que puede fallar. Se intenta ejecutar siempre. |
| `except` | Se ejecuta **solo si** ocurrió un error dentro del `try`. Puede haber varios `except` para distintos tipos de error. |
| `else` | Se ejecuta **solo si NO** ocurrió ningún error en el `try` (es el "camino feliz"). |
| `finally` | Se ejecuta **siempre**, haya error o no. Se usa típicamente para liberar recursos, cerrar archivos/conexiones, o mostrar un mensaje de cierre como en el reto de este proyecto. |

Un error común es meter en el `try` código que no puede fallar, o meter en el `except` código que debería ir en `else`. La regla práctica: en `try` va solo lo que realmente puede lanzar una excepción; en `else`, lo que depende de que ese código haya funcionado bien.

## Ejemplos replicados (`ejemplos/`)

Cada archivo replica, en orden, los ejemplos de la sección correspondiente del material del instructor:

- **`01_try_except_basico.py`**: try/except genérico, captura de excepciones específicas (`ZeroDivisionError`, `ValueError`), acceso al mensaje de error con `as error`, combinación de varias excepciones en una tupla, y validación de entrada en un bucle (`obtener_edad()`).
- **`02_tipos_comunes.py`**: recorrido por las excepciones predefinidas más usadas — matemáticas (`ZeroDivisionError`, `OverflowError`), de tipos (`TypeError`, `ValueError`), de índices/claves (`IndexError`, `KeyError`), de archivos (`FileNotFoundError`, `PermissionError`), de atributos/nombres (`AttributeError`, `NameError`) y de importaciones (`ImportError`, `ModuleNotFoundError`). Incluye también cómo capturar por la clase base `Exception` e identificar el tipo real del error con `type(e).__name__`.
- **`03_else_finally.py`**: uso de `else` (código que solo corre si NO hubo error) y `finally` (código que corre siempre), por separado y combinados, el orden real de ejecución de las cuatro cláusulas, y cómo se comporta `finally` cuando hay un `return` dentro del `try`/`except`.
- **`04_raise_excepciones_personalizadas.py`**: lanzamiento manual de excepciones con `raise`, validación de parámetros y precondiciones, relanzar una excepción (`raise` solo) y encadenarla con `raise ... from e`, y la creación de una excepción personalizada (`SaldoInsuficienteError`) heredada de `Exception`, con atributos propios (`saldo`, `cantidad`, `deficit`).

## Reto: `dividir_numeros()`

La función solicita dos números al usuario, los convierte a enteros y realiza la división, manejando específicamente:

- **`ValueError`**: si el usuario ingresa algo que no es un número entero.
- **`ZeroDivisionError`**: si el segundo número es 0.
- **`finally`**: imprime siempre `"Operación finalizada"`, sin importar si hubo error o no.

```python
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
```

### Capturas de ejecución

**Caso 1 — división válida:**
```
Ingrese el primer número: 10
Ingrese el segundo número: 2
Resultado de la división: 10 / 2 = 5.0
Operación finalizada
```

**Caso 2 — división entre cero:**
```
Ingrese el primer número: 8
Ingrese el segundo número: 0
Error: no es posible dividir entre cero.
Operación finalizada
```

**Caso 3 — entrada inválida (texto en vez de número):**
```
Ingrese el primer número: diez
Error: debe ingresar únicamente números enteros.
Operación finalizada
```

## Cómo ejecutar

Requiere Python 3.10+.

```bash
python ejemplos/01_try_except_else_finally.py
python ejemplos/02_excepciones_especificas.py
python ejemplos/03_raise_y_excepciones_personalizadas.py
python reto/dividir_numeros.py
```

## Reflexión personal

Antes de este taller solía usar `except` de forma genérica, capturando "cualquier error" sin distinguir de qué tipo era, lo cual esconde el problema real en vez de resolverlo. Ver la diferencia entre capturar `ValueError` y `ZeroDivisionError` por separado deja claro que cada tipo de error necesita una respuesta distinta para el usuario, no un mensaje genérico de "algo salió mal".

También quedó claro el propósito real de `finally`: no es solo "código que se ejecuta al final", sino la garantía de que cierta acción ocurra sin importar el resultado — como cerrar una conexión a una base de datos o, en este caso, avisar que la operación terminó. Y el uso de `raise` con excepciones personalizadas (como `SaldoInsuficienteError`) mostró que Python permite modelar errores propios del dominio del problema, haciendo que el código sea más legible que si todo se manejara con `ValueError` o `Exception` genéricos.

En general, el manejo de excepciones no es solo "evitar que el programa se caiga": es una forma de comunicarle al usuario, con claridad, qué salió mal y por qué, en lugar de mostrarle un traceback críptico de Python.