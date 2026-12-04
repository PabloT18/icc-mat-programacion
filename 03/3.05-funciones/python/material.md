# Programación

![UPS · Carrera de Computación](../../../assets/logos/ups-computacion.png)

## 3.05 · Funciones, contratos y descomposición · Python

**Universidad Politécnica Salesiana** · Ingeniería en Ciencias de la Computación · Cuenca  
**Unidad 3:** Lenguaje de Programación  
**Docente:** Ing. Pablo Torres, Mgtr.  
**Contacto:** ptorresp@ups.edu.ec


- [Conceptos](#concepto-1) 
- [Demostraciones](#demostracion) 
- [Ejercicios](#ejercicios) 
- [Práctica de clase](#pc) 
- [Lo esencial](#esencial)

<a id="descripcion"></a>

## Descripción general

Las estructuras secuenciales, condicionales e iterativas permiten construir algoritmos capaces de resolver problemas completos. Sin embargo, a medida que aumenta la cantidad de operaciones, concentrar todas las instrucciones en un único bloque dificulta comprender el programa, modificar sus reglas y comprobar sus resultados.

Las funciones permiten organizar un programa en unidades de comportamiento con responsabilidades específicas. Por ejemplo, un sistema de facturación puede calcular un subtotal, determinar un descuento y presentar el importe final mediante operaciones independientes. La regla de descuento se define una sola vez y puede utilizarse desde diferentes partes del programa sin duplicar su implementación.

Un contrato establece qué datos necesita una función, qué condiciones deben cumplir, qué resultado produce y qué efectos puede generar. La descomposición utiliza estos contratos para dividir un problema en operaciones verificables y posteriormente integrarlas. El objetivo no consiste únicamente en aprender la sintaxis de `def`, sino en diseñar soluciones modulares, reutilizables y comprobables.

**Prerrequisitos:** variables, tipos de datos, operadores, conversiones, `input()`, `print()`, f-strings, condiciones, operadores lógicos, ciclos `for` y `while`, contadores, acumuladores y trazas. No se requieren listas, diccionarios, matrices, clases, recursividad, funciones lambda ni archivos como estructuras de procesamiento. Las validaciones se implementan mediante condiciones, mensajes y retornos anticipados. Presuponer entradas del tipo indicado; no se aborda el manejo de excepciones en este tema.

### Objetivos de aprendizaje

- Definir e invocar funciones con diferentes parámetros y resultados.
- Diferenciar parámetros, argumentos, valores retornados y efectos observables.
- Interpretar el flujo de ejecución y el alcance de los nombres durante una llamada.
- Establecer contratos, validar dominios y comprobar casos de frontera.
- Descomponer problemas mediante funciones que integren decisiones y ciclos.
- Componer funciones y separar cálculo, entrada y presentación.

## Índice

- [Descripción general](#descripcion)
- [1. Conceptos y ejemplos](#conceptos)
  - [1.1 Funciones, modularidad y reutilización](#concepto-1)
  - [1.2 Definición, llamada y flujo de ejecución](#definicion)
  - [1.3 Parámetros y argumentos](#parametros)
  - [1.4 Parámetros opcionales y valores predeterminados](#opcionales)
  - [1.5 Retorno de valores y finalización de una llamada](#retorno)
  - [1.6 Diferencias entre retornar y mostrar](#concepto-2)
  - [1.7 Alcance, tiempo de vida y enlace de nombres](#concepto-3)
  - [1.8 Mutabilidad, efectos secundarios y funciones puras](#efectos)
  - [1.9 Contratos, anotaciones y validación](#contrato)
  - [1.10 Funciones con condiciones y ciclos](#control)
  - [1.11 Composición y descomposición de problemas](#descomposicion)
  - [1.12 Pruebas de funciones](#concepto-4)
  - [1.13 Errores frecuentes y buenas prácticas](#errores)
- [2. Demostraciones guiadas](#demostracion)
  - [2.1 Cálculo del costo por horas](#demo-1)
  - [2.2 Resumen de mediciones válidas](#demo-2)
- [3. Ejercicios prácticos](#ejercicios)
  - [Nivel fácil](#faciles)
  - [Nivel guiado](#guiados)
  - [Nivel autónomo](#autonomos)
- [4. PC3.05 · Práctica de clase](#pc)
- [Lo esencial](#esencial)
- [Referencias técnicas](#referencias)

<a id="conceptos"></a>
<a id="concepto-1"></a>

## 1. Conceptos y ejemplos

### 1.1 Funciones, modularidad y reutilización

#### Definición

Una función es una unidad de código que puede invocarse para realizar una operación. Puede recibir datos, ejecutar instrucciones y retornar un resultado. En Python existen funciones incorporadas, como `print()`, `input()`, `int()` y `abs()`, y funciones definidas dentro del programa mediante `def`.

La modularidad consiste en organizar una solución en componentes con responsabilidades delimitadas. Una función representa una forma básica de modularización; no requiere crear módulos o archivos separados.

#### Propósito

Evitar duplicar reglas, reducir la complejidad de cada bloque, facilitar la modificación de una operación y comprobar resultados sin ejecutar necesariamente toda la aplicación. Una función puede ser útil incluso si se invoca una sola vez, cuando permite expresar una responsabilidad claramente diferenciada.

**Analogía.** Una calculadora de tarifas recibe una cantidad y un precio, aplica una regla y entrega un importe. La persona que solicita el cálculo necesita conocer los datos admitidos y el significado del resultado, pero no necesariamente las instrucciones internas. En programación, la solicitud corresponde a una llamada, los datos a los argumentos y el importe al valor retornado. Esta separación constituye una forma de abstracción.

#### Comparación: duplicación y reutilización

Sin una función propia, una misma regla puede quedar distribuida en diferentes expresiones:

```python
print(80 * 0.90)
print(120 * 0.90)
print(200 * 0.90)
```

Con una función, la regla de descuento queda centralizada:

```python
def aplicar_descuento(monto):
    return monto * 0.90

print(aplicar_descuento(80))
print(aplicar_descuento(120))
print(aplicar_descuento(200))
```

**Salida esperada:**

```text
72.0
108.0
180.0
```

Si el descuento cambia del 10 % al 15 %, basta modificar la regla dentro de la función. Las tres llamadas continúan utilizando la misma operación. El ejemplo presupone montos numéricos no negativos.

<a id="definicion"></a>

### 1.2 Definición, llamada y flujo de ejecución

#### Sintaxis

Esquema conceptual, no programa ejecutable:

```python
def nombre_funcion(parametro_1, parametro_2):
    instrucciones
    return resultado
```

| Componente | Responsabilidad |
|---|---|
| `def` | Introducir la definición de una función. |
| `nombre_funcion` | Identificar la operación mediante un nombre. |
| Paréntesis | Delimitar los parámetros; pueden estar vacíos. |
| `:` | Introducir el cuerpo. |
| Sangría | Delimitar las instrucciones de la función. |
| `return` | Finalizar la llamada y, opcionalmente, entregar un valor. |

Al ejecutar la definición, Python crea un objeto función y lo enlaza al nombre indicado. El cuerpo no se ejecuta en ese momento: se ejecuta al invocar la función. Cada llamada dispone de sus propios parámetros y variables locales.

#### Ejemplo básico

```python
def doble(numero):
    return numero * 2

print("Inicio")
resultado = doble(7)
print(resultado)
print("Fin")
```

**Salida esperada:**

```text
Inicio
14
Fin
```

| Paso | Operación | Estado o resultado |
|---|---|---|
| 1 | Ejecutar la definición | El nombre `doble` identifica la función. |
| 2 | Ejecutar `print("Inicio")` | Mostrar Inicio. |
| 3 | Evaluar `doble(7)` | Enlazar el parámetro `numero` al entero 7. |
| 4 | Ejecutar `return numero * 2` | Retornar 14 y finalizar la llamada. |
| 5 | Completar la asignación | `resultado = 14`. |
| 6 | Ejecutar las impresiones restantes | Mostrar 14 y Fin. |

#### Función sin parámetros

```python
def mostrar_encabezado():
    print("REPORTE")

mostrar_encabezado()
mostrar_encabezado()
```

**Salida esperada:**

```text
REPORTE
REPORTE
```

Los paréntesis son necesarios para invocar la función, incluso si no recibe argumentos. Escribir `mostrar_encabezado` sin paréntesis hace referencia al objeto función, pero no ejecuta su cuerpo.

La definición debe haberse ejecutado antes de que una llamada necesite utilizar su nombre. Una función puede invocar otra definida más adelante en el archivo, siempre que ambas definiciones se hayan ejecutado antes de realizar esa llamada.

<a id="parametros"></a>

### 1.3 Parámetros y argumentos

Los parámetros son los nombres declarados en la definición. Los argumentos son los valores u objetos suministrados durante la llamada. Esta distinción permite diseñar una operación general sin depender de valores fijos.

```python
def calcular_area(base, altura):
    return base * altura

print(calcular_area(5, 4))
print(calcular_area(3, 8))
```

**Salida esperada:**

```text
20
24
```

#### Argumentos posicionales y por nombre

Los argumentos posicionales se asignan según su posición. Los argumentos por nombre se asocian explícitamente con el parámetro correspondiente.

```python
def restar(minuendo, sustraendo):
    return minuendo - sustraendo

print(restar(10, 3))
print(restar(3, 10))
print(restar(sustraendo=3, minuendo=10))
```

**Salida esperada:**

```text
7
-7
7
```

Invertir argumentos posicionales altera el resultado cuando la operación no es conmutativa. En una llamada ordinaria, colocar los argumentos posicionales antes de los argumentos por nombre y no proporcionar dos valores al mismo parámetro.

<a id="opcionales"></a>

### 1.4 Parámetros opcionales y valores predeterminados

#### Definición y propósito

Un parámetro opcional es un parámetro que dispone de un valor predeterminado en la definición de la función. El argumento correspondiente puede omitirse en la llamada; en ese caso se utiliza el valor predeterminado. Un parámetro obligatorio requiere un argumento explícito.

Esta característica permite reutilizar una operación con una configuración habitual sin impedir que cada llamada establezca una configuración diferente. No es necesario definir varias funciones para realizar el mismo cálculo con distintas tarifas.

**Sintaxis conceptual:**

```python
def nombre_funcion(obligatorio, opcional=valor_predeterminado):
    instrucciones
```

El signo `=` en la definición establece el valor predeterminado; en una llamada por nombre identifica el parámetro al que se asigna el argumento.

#### Ejemplo básico: tarifa configurable

```python
def calcular_tarifa(horas, tarifa=5):
    return horas * tarifa

print(calcular_tarifa(3))
print(calcular_tarifa(3, 8))
print(calcular_tarifa(horas=3, tarifa=2))
```

**Salida esperada:**

```text
15
24
6
```

En esta sintaxis ordinaria, ubicar los parámetros obligatorios antes de los que tienen valor predeterminado. Los valores predeterminados se evalúan al ejecutar la definición, no en cada llamada. Utilizar valores inmutables simples en este nivel.

| Llamada para `calcular_tarifa(horas, tarifa=5)` | Comportamiento |
|---|---|
| `calcular_tarifa(2)` | Utilizar la tarifa predeterminada. |
| `calcular_tarifa(2, 7)` | Sustituir el valor predeterminado. |
| `calcular_tarifa(tarifa=7, horas=2)` | Asociar los argumentos por nombre. |
| `calcular_tarifa()` | `TypeError`: falta un argumento obligatorio. |
| `calcular_tarifa(2, 7, 4)` | `TypeError`: exceso de argumentos. |
| `calcular_tarifa(2, horas=3)` | `TypeError`: dos valores para el mismo parámetro. |

#### Ejemplo aplicado: varios parámetros opcionales

```python
def calcular_total(cantidad, precio=10, descuento=0):
    subtotal = cantidad * precio
    return subtotal * (1 - descuento / 100)

print(calcular_total(3))
print(calcular_total(3, 20))
print(calcular_total(3, descuento=10))
print(calcular_total(3, precio=20, descuento=25))
```

**Salida esperada:**

```text
30.0
60.0
27.0
45.0
```

| Llamada | cantidad | precio | descuento |
|---|---:|---:|---:|
| `calcular_total(3)` | 3 | 10 | 0 |
| `calcular_total(3, 20)` | 3 | 20 | 0 |
| `calcular_total(3, descuento=10)` | 3 | 10 | 10 |
| `calcular_total(3, precio=20, descuento=25)` | 3 | 20 | 25 |

Los argumentos por nombre permiten omitir un parámetro opcional intermedio sin alterar su valor predeterminado. Proporcionar cero explícitamente no equivale a omitir un argumento. El ejemplo presupone cantidades y precios no negativos y descuentos entre 0 y 100.

#### Errores frecuentes

| Error | Causa | Corrección |
|---|---|---|
| `def calcular(precio=10, cantidad):` | Un parámetro obligatorio aparece después de uno opcional en esta sintaxis. | `def calcular(cantidad, precio=10):` |
| `calcular_total(3, descuento=10, 20)` | Argumento posicional después de uno por nombre. | `calcular_total(3, 20, descuento=10)` |
| `calcular_total(3, precio=20, cantidad=5)` | Se asigna dos veces el parámetro cantidad. | Proporcionar un único argumento por parámetro. |

Utilizar valores predeterminados que representen una configuración razonable. No convertir en opcional un dato indispensable para interpretar el problema.

<a id="retorno"></a>

### 1.5 Retorno de valores y finalización de una llamada

`return` entrega un resultado al código que realizó la llamada y finaliza inmediatamente esa ejecución de la función. El resultado puede almacenarse, utilizarse en una expresión, pasarse como argumento o evaluarse como condición.

```python
def es_par(numero):
    return numero % 2 == 0

print(es_par(8))
if es_par(7):
    print("Par")
else:
    print("Impar")
```

**Salida esperada:**

```text
True
Impar
```

#### Retornos en diferentes caminos

```python
def valor_absoluto(numero):
    if numero < 0:
        return -numero
    return numero

print(valor_absoluto(-6))
print(valor_absoluto(0))
```

**Salida esperada:**

```text
6
0
```

Para -6, el primer `return` finaliza la llamada; no se ejecuta el segundo. Para 0, la condición es falsa y se alcanza el retorno final. Cada camino válido produce un número.

#### Ausencia de retorno explícito

```python
def clasificar(numero):
    if numero > 0:
        return "Positivo"

print(clasificar(4))
print(clasificar(0))
```

**Salida esperada:**

```text
Positivo
None
```

`None` representa la ausencia de un valor significativo. Python retorna `None` cuando alcanza el final de una función sin ejecutar `return`, o cuando ejecuta `return` sin expresión. Si el contrato exige clasificar cualquier entero, la implementación anterior es incompleta: faltan los casos cero y negativo.

No confundir `return` con `break`: `break` termina el ciclo más interno, mientras que `return` termina toda la llamada, incluso si se ejecuta dentro de un ciclo.

<a id="concepto-2"></a>

### 1.6 Diferencias entre retornar y mostrar

Mostrar un dato mediante `print()` produce un efecto en la salida estándar. Retornar un dato permite utilizarlo posteriormente. La impresión de un número no convierte ese número en el resultado retornado de la función.

```python
def area_mostrada(base, altura):
    print(base * altura / 2)

def area_calculada(base, altura):
    return base * altura / 2

resultado_1 = area_mostrada(4, 3)
resultado_2 = area_calculada(4, 3)
print(resultado_1)
print(resultado_2 * 2)
```

**Salida esperada:**

```text
6.0
None
12.0
```

| Característica | `return` | `print()` |
|---|---|---|
| Finalizar la llamada actual | Sí | No, en condiciones normales. |
| Entregar el valor de cálculo al llamador | Sí | No; retorna `None`. |
| Escribir en la consola | No por sí mismo | Sí, por defecto. |
| Permitir reutilizar el resultado en otra operación | Sí | No mediante su valor retornado. |

Separar el cálculo de la presentación permite cambiar el formato de salida sin modificar la regla matemática.

```python
def calcular_total(cantidad, precio):
    return cantidad * precio

def mostrar_total(total):
    print(f"Total: {total:.2f}")

subtotal = calcular_total(4, 12)
mostrar_total(subtotal)
```

**Salida esperada:** `Total: 48.00`.

<a id="concepto-3"></a>

### 1.7 Alcance, tiempo de vida y enlace de nombres

El alcance determina dónde puede resolverse un nombre. Los parámetros y los nombres asignados dentro de una función son normalmente locales a esa función. Cada llamada crea un nuevo contexto de ejecución; las llamadas independientes no comparten automáticamente sus variables locales.

```python
def incrementar(numero):
    numero += 1
    return numero

valor = 4
print(incrementar(valor))
print(incrementar(valor))
print(valor)
```

**Salida esperada:**

```text
5
5
4
```

| Momento | `valor` en el código externo | `numero` en la llamada |
|---|---:|---:|
| Antes de llamar | 4 | No existe aún. |
| Al iniciar la llamada | 4 | 4 |
| Después de `numero += 1` | 4 | 5 |
| Después del retorno | 4 | Finalizó el contexto local. |

Python enlaza nombres a objetos. Al evaluar `numero += 1` sobre un entero se obtiene otro entero y se reasigna el nombre local. No se reasigna el nombre externo `valor`. Para actualizarlo, escribir `valor = incrementar(valor)`.

#### Alcance local y global

```python
saldo = 100

def calcular_saldo(saldo):
    saldo = saldo + 20
    return saldo

print(calcular_saldo(50))
print(saldo)
```

**Salida esperada:**

```text
70
100
```

El parámetro local `saldo` oculta al nombre global homónimo dentro de la función. Python puede consultar nombres globales cuando no encuentra un nombre local aplicable, pero utilizar datos globales modificables introduce dependencias que no aparecen en los parámetros.

El siguiente fragmento es intencionalmente incorrecto:

```python
contador = 0

def avanzar():
    contador = contador + 1

avanzar()
```

Produce `UnboundLocalError`: la asignación hace que `contador` sea local en la función, pero se intenta leer antes de asignarle un valor local. Aunque existe la declaración `global`, para este tipo de cálculo resulta preferible recibir el valor y retornar su actualización.

<a id="efectos"></a>

### 1.8 Mutabilidad, efectos secundarios y funciones puras

Un efecto secundario es un cambio observable fuera del resultado retornado, por ejemplo, escribir en consola, solicitar datos por teclado o modificar un objeto compartido. Los efectos no son necesariamente errores; son indispensables para interactuar con el exterior. El diseño debe hacer explícito cuándo ocurren.

Una función pura, en el sentido utilizado en este tema, produce el mismo resultado para los mismos argumentos y no genera efectos secundarios. Su comportamiento tampoco depende de estados externos cambiantes.

| Operación | Resultado | Efecto secundario |
|---|---|---|
| Calcular el doble de un entero | Entero | Ninguno. |
| Mostrar un total | `None` | Escribir en consola. |
| Leer una cantidad | Valor leído y convertido | Consumir entrada. |
| Modificar una colección recibida | Depende del contrato | Alterar un objeto compartido. |

#### Reasignar frente a modificar

Los enteros, los reales, los booleanos y las cadenas son inmutables. Una operación que produce otro valor no modifica el objeto original. Las listas, que se estudiarán posteriormente, son mutables y pueden cambiar su contenido sin cambiar su identidad.

Como anticipo conceptual, si dos nombres hacen referencia a una misma lista, modificar esa lista mediante uno de ellos puede observarse mediante el otro. Reasignar solamente un nombre local a otro objeto no reasigna el nombre externo. Python no copia automáticamente cada argumento al realizar una llamada.

Evitar valores predeterminados mutables como `[]`: el objeto predeterminado se crea al ejecutar la definición y puede reutilizarse entre llamadas. No se exige implementar colecciones en este tema.

#### Separar dependencias

Una función que consulta una variable global modificable para determinar una tarifa puede producir resultados diferentes para los mismos argumentos. Recibir la tarifa como parámetro vuelve visible esa dependencia y facilita la comprobación independiente.

<a id="contrato"></a>

### 1.9 Contratos, anotaciones y validación

El contrato de una función describe las condiciones de uso y el comportamiento que puede esperar el código llamador. No es equivalente a la implementación: dos implementaciones diferentes pueden satisfacer el mismo contrato.

| Elemento | Pregunta que responde | Ejemplo para `dividir(a, b)` |
|---|---|---|
| Entradas | ¿Qué datos recibe? | Dos números reales finitos. |
| Precondición | ¿Qué debe cumplirse? | `b != 0`. |
| Postcondición | ¿Qué garantiza el resultado? | Retornar el cociente `a / b`, con la precisión del tipo numérico. |
| Efectos | ¿Qué cambia fuera de la función? | Ninguno. |
| Incumplimiento | ¿Cómo se comunica un dato inválido? | Retornar `None` si el divisor es cero. |

#### Documentar un contrato

```python
def dividir(dividendo: float, divisor: float) -> float | None:
    """Retornar el cociente de dos números finitos o None si el divisor es cero."""
    if divisor == 0:
        return None
    return dividendo / divisor

print(dividir(10, 4))
```

**Salida esperada:** `2.5`.

La cadena situada al comienzo del cuerpo es una cadena de documentación o *docstring*. Las anotaciones `: float` y `-> float | None` describen los tipos previstos; el símbolo `|` indica que el retorno puede ser un número real o `None`. Python no utiliza estas anotaciones por sí solo para validar los argumentos ni el retorno. En este ejemplo se presupone que los tipos y la finitud de los datos están garantizados; solo se comprueba el divisor.

#### Validación mediante condiciones y retorno anticipado

Una función puede detectar un dato inválido mediante `if` y finalizar con `return`. En funciones de cálculo, utilizar `None` como indicador de ausencia de resultado cuando el contrato lo establezca. El código llamador comprueba ese valor antes de utilizarlo.

```python
def mitad_par(numero):
    if numero % 2 != 0:
        return None
    return numero // 2

resultado = mitad_par(8)
print(resultado)
resultado = mitad_par(7)
if resultado is None:
    print("Se requiere un entero par")
else:
    print(resultado)
```

**Salida esperada:**

```text
4
Se requiere un entero par
```

`is None` comprueba si el resultado es el objeto especial `None`. No utilizar `if not resultado` para detectar un error cuando cero es un resultado válido.

#### Mostrar un error y finalizar una función de presentación

```python
def mostrar_division(a, b):
    if b == 0:
        print("Divisor inválido")
        return
    print(a / b)

mostrar_division(10, 0)
mostrar_division(10, 2)
```

**Salida esperada:**

```text
Divisor inválido
5.0
```

`print()` muestra el mensaje, pero no detiene la función. El `return` sin expresión finaliza la llamada y retorna `None`. El programa continúa después de la llamada.

#### Diferenciar `break`, `continue` y `return`

| Instrucción | Comportamiento |
|---|---|
| `break` | Finalizar el ciclo más interno y continuar después de él. |
| `continue` | Omitir el resto de la iteración actual. |
| `return` | Finalizar toda la llamada a la función. |

```python
def comprobar_intervalo(inicio, fin):
    for numero in range(inicio, fin + 1):
        if numero < 0:
            print("Se encontró un negativo")
            return
    print("Recorrido completo")

comprobar_intervalo(-1, 3)
comprobar_intervalo(0, 3)
```

**Salida esperada:**

```text
Se encontró un negativo
Recorrido completo
```

Sustituir `return` por `break` en este ejemplo provocaría que también se mostrara `Recorrido completo` en la primera llamada. Elegir `break` cuando se necesite continuar ejecutando instrucciones de la función después del ciclo.

Distinguir formato, tipo y dominio. Presuponer que las conversiones de entrada son correctas en los ejercicios de este tema. Comprobar mediante condiciones únicamente las reglas de dominio indicadas en cada contrato.

<a id="control"></a>

### 1.10 Funciones con condiciones y ciclos

Las funciones no sustituyen las estructuras de control. Una función puede encapsular un algoritmo que utilice decisiones, contadores, acumuladores y ciclos. La diferencia consiste en delimitar las entradas, las variables locales y el resultado de ese algoritmo.

#### Ejemplo: sumar un intervalo inclusivo

```python
def sumar_rango(inicio, fin):
    if inicio > fin:
        return None
    suma = 0
    for numero in range(inicio, fin + 1):
        suma += numero
    return suma

print(sumar_rango(3, 6))
print(sumar_rango(5, 5))
```

**Salida esperada:**

```text
18
5
```

| Iteración para `sumar_rango(3, 6)` | `numero` | `suma` después de acumular |
|---|---:|---:|
| Inicialización | — | 0 |
| 1 | 3 | 3 |
| 2 | 4 | 7 |
| 3 | 5 | 12 |
| 4 | 6 | 18 |

`range(inicio, fin + 1)` incorpora el extremo superior. El acumulador se inicializa en cada llamada. Si el intervalo está invertido, la función retorna `None` antes de iniciar el ciclo. Ubicar `return suma` fuera del ciclo permite completar todas las iteraciones.

#### Ejemplo: retorno anticipado durante una búsqueda

```python
def tiene_divisor(numero):
    for divisor in range(2, numero):
        if numero % divisor == 0:
            return True
    return False

print(tiene_divisor(9))
print(tiene_divisor(7))
print(tiene_divisor(2))
```

**Contrato:** recibir un entero mayor o igual a 2 e indicar si tiene algún divisor entre 2 y `numero - 1`.

**Salida esperada:**

```text
True
False
False
```

Para 9, la búsqueda termina al encontrar 3. Para 7, deben agotarse las alternativas antes de retornar `False`. Para 2, el intervalo de búsqueda está vacío y se alcanza el retorno final. Retornar `False` dentro del ciclo después del primer divisor que no divide al número produciría una conclusión prematura.

<a id="descomposicion"></a>

### 1.11 Composición y descomposición de problemas

Descomponer consiste en dividir un problema en subproblemas con responsabilidades claras. Componer consiste en utilizar los resultados de esas operaciones para construir una solución mayor.

#### Estrategia de diseño

1. Identificar entradas, salidas, reglas y restricciones del problema.
2. Separar las operaciones que pueden describirse mediante contratos propios.
3. Determinar las dependencias entre operaciones y los datos que deben intercambiar.
4. Implementar y comprobar cada función de forma aislada.
5. Integrar las funciones mediante un flujo principal.
6. Verificar el comportamiento del programa completo.

#### Ejemplo: cálculo de una compra

**Problema:** calcular el total de una compra y aplicar un descuento porcentual. Presuponer cantidades enteras no negativas, precios finitos no negativos y porcentajes de 0 a 100.

| Función | Entrada | Resultado | Responsabilidad |
|---|---|---|---|
| `costo` | Cantidad y precio | Subtotal | Multiplicar. |
| `aplicar_descuento` | Subtotal y porcentaje | Total | Aplicar el porcentaje. |
| `mostrar_total` | Total | `None` | Presentar el resultado. |

```python
def costo(cantidad, precio):
    return cantidad * precio

def aplicar_descuento(total, porcentaje):
    return total * (1 - porcentaje / 100)

def mostrar_total(total):
    print(f"Total: {total:.2f}")

subtotal = costo(4, 12)
total = aplicar_descuento(subtotal, 25)
mostrar_total(total)
```

**Salida esperada:** `Total: 36.00`.

El flujo puede representarse como `cantidad, precio → costo → subtotal → aplicar_descuento → total → mostrar_total`. También es posible escribir `mostrar_total(aplicar_descuento(costo(4, 12), 25))`; Python evalúa las llamadas internas necesarias antes de ejecutar la externa. Conservar variables intermedias cuando faciliten la lectura y la depuración.

Una función no necesita corresponder a cada línea de código. Extraer una operación cuando posea significado propio, una regla reutilizable o una responsabilidad que convenga comprobar por separado. Evitar funciones excesivamente generales que mezclen lectura, validación, cálculo y presentación sin una razón de diseño.

<a id="concepto-4"></a>

### 1.12 Pruebas de funciones

Una prueba comprueba si el comportamiento observado coincide con el contrato para una entrada determinada. Probar directamente una función permite aislar la regla de cálculo de las operaciones de entrada y salida.

```python
def factorial(numero):
    if numero < 0:
        return None
    producto = 1
    for factor in range(1, numero + 1):
        producto *= factor
    return producto

if factorial(0) == 1 and factorial(1) == 1 and factorial(5) == 120:
    print("Pruebas correctas")
else:
    print("Revisar implementación")

if factorial(-1) is None:
    print("Entrada inválida detectada")
else:
    print("Revisar validación")
```

**Salida esperada:**

```text
Pruebas correctas
Entrada inválida detectada
```

Las condiciones comparan los resultados reales con los esperados. Una prueba negativa comprueba que la función no realice un cálculo fuera de su dominio. No confundir el resultado válido `1` de factorial de cero con la ausencia de resultado `None`.

| Tipo de prueba | Caso para factorial | Objetivo |
|---|---|---|
| Normal | 5 → 120 | Comprobar la operación principal. |
| Frontera inferior | 0 → 1 | Comprobar el producto vacío. |
| Frontera siguiente | 1 → 1 | Detectar errores de inicialización. |
| Inválida | -1 → `None` | Verificar el rechazo del dominio. |
| Repetición | Invocar 5, 0 y 5 | Detectar dependencias no previstas entre llamadas. |

Para resultados reales, considerar que la representación de punto flotante puede introducir aproximaciones. Cuando corresponda, comparar con una tolerancia en lugar de exigir igualdad exacta; por ejemplo, `abs(resultado - esperado) <= 0.000001` para magnitudes pequeñas de estos ejercicios.

<a id="errores"></a>

### 1.13 Errores frecuentes y buenas prácticas

| Error | Causa | Corrección |
|---|---|---|
| Omitir `:` o sangría después de `def` | Definición sintácticamente incorrecta. | Escribir los dos puntos e indentar el cuerpo. |
| Llamar una función antes de ejecutar su definición | El nombre todavía no está disponible. | Ejecutar la definición antes de la llamada. |
| Escribir `resultado = calcular` | Se asigna el objeto función, no su resultado. | Invocar `calcular()` con los argumentos requeridos. |
| Omitir un argumento obligatorio | No se satisface la firma. | Proporcionar los argumentos necesarios. |
| Utilizar `print()` en lugar de `return` | El llamador recibe `None`. | Retornar el resultado del cálculo. |
| Retornar solo en una rama | Otros caminos retornan `None`. | Cubrir todas las rutas válidas del contrato. |
| Ubicar `return` dentro de un ciclo acumulador | La llamada finaliza antes de completar el procesamiento. | Retornar después del ciclo, salvo búsquedas con salida anticipada. |
| Leer un nombre local antes de asignarlo | Se produce `UnboundLocalError`. | Inicializarlo o recibirlo mediante un parámetro. |
| Esperar que una reasignación local cambie un entero externo | Los nombres son independientes. | Retornar y reasignar en el llamador. |
| Confiar en anotaciones como validación | No se verifican automáticamente en tiempo de ejecución. | Implementar las comprobaciones que exige el contrato. |
| Retornar números o mensajes sin especificarlo | El resultado tiene un contrato ambiguo. | Documentar el resultado válido y utilizar `None` cuando no sea posible calcularlo. |
| Mostrar un error sin finalizar la función | El cálculo continúa con datos inválidos. | Utilizar `return` después del mensaje o estructurar las alternativas con `else`. |

Utilizar nombres en `snake_case` que indiquen la responsabilidad. Preferir `es_primo` para un predicado, `contar_primos` para una cantidad y `mostrar_resultado` para una operación de presentación. Evitar redefinir nombres incorporados como `sum`, `max`, `input` o `print` cuando se necesita conservar su significado habitual.

<a id="demostracion"></a>

## 2. Demostraciones guiadas

<a id="demo-1"></a>

### 2.1 Cálculo del costo por horas

#### Problema y contrato

Calcular el importe de un servicio a partir de las horas trabajadas y la tarifa por hora. Recibir horas enteras no negativas y una tarifa numérica finita no negativa. Retornar el producto sin imprimir dentro de la función de cálculo. Retornar `None` ante valores negativos y mostrar el mensaje desde el código llamador. Presuponer tipos correctos y valores finitos; la comprobación explícita se concentra en el dominio no negativo.

#### Análisis

Separar la validación y el cálculo de la presentación y la gestión de errores. Utilizar una condición que rechace cualquiera de los dos valores negativos antes de efectuar la multiplicación.

#### Implementación

**Fuente:** [ejemplos/demo.py](ejemplos/demo.py).

<!-- example: demo.py -->
```python
def costo_horas(horas, tarifa):
    if horas < 0 or tarifa < 0:
        return None
    return horas * tarifa

def mostrar_costo(horas, tarifa):
    resultado = costo_horas(horas, tarifa)
    if resultado is None:
        print("Valores negativos")
        return
    print(f"Costo: {resultado:.2f}")

mostrar_costo(3, 2.5)
mostrar_costo(-1, 2.5)
```

#### Interpretación

- `horas` y `tarifa` son parámetros locales. Los valores `3` y `2.5` constituyen los argumentos de la primera llamada.
- La condición `horas < 0 or tarifa < 0` comprueba el dominio. Basta que uno de los valores sea negativo para interrumpir la llamada.
- `return horas * tarifa` entrega el producto al llamador. La función no decide cómo presentar el resultado.
- La función de presentación comprueba el retorno antes de aplicar el formato de dos decimales.
- En la segunda llamada, el retorno anticipado entrega `None`. La función de presentación muestra el mensaje y finaliza mediante `return`.

#### Salida esperada

```text
Costo: 7.50
Valores negativos
```

#### Casos de comprobación

| Llamada | Resultado esperado | Tipo de caso |
|---|---|---|
| `costo_horas(3, 2.5)` | 7.5 | Normal |
| `costo_horas(0, 2.5)` | 0.0 | Frontera de horas |
| `costo_horas(4, 0)` | 0 | Frontera de tarifa |
| `costo_horas(-1, 2.5)` | `None` | Horas inválidas |
| `costo_horas(2, -1)` | `None` | Tarifa inválida |

#### Ejecución

Abrir una terminal dentro de `03/3.05-funciones/python/ejemplos/` y ejecutar:

```bash
python3 demo.py
```

En Windows, utilizar `py demo.py` si corresponde a la instalación disponible. Comprobar previamente la versión mediante `python3 --version` o `py --version`.

<a id="demo-2"></a>

### 2.2 Resumen de mediciones válidas

#### Problema

Procesar una cantidad determinada de mediciones enteras de uso de disco. Aceptar únicamente porcentajes entre 0 y 100. Contabilizar las mediciones válidas, las inválidas y las válidas críticas, cuyo valor es mayor o igual a 90. Calcular el promedio de las mediciones válidas cuando exista al menos una.

#### Requisitos y contrato

- Leer primero un entero no negativo que indique la cantidad de mediciones; leer después exactamente esa cantidad de enteros, uno por línea.
- Presuponer formato entero correcto. Rechazar una cantidad negativa mediante un mensaje y finalizar sin leer mediciones.
- No incorporar mediciones inválidas a la suma ni a los contadores de aceptadas o críticas.
- Retornar `None` desde el cálculo del promedio cuando no existan mediciones válidas.
- Separar predicados, cálculo del promedio, presentación y coordinación del procesamiento.
- No utilizar listas, diccionarios ni funciones de agregación que sustituyan los ciclos.

#### Análisis y descomposición

| Función | Entrada | Resultado o efecto |
|---|---|---|
| `es_medicion_valida` | Medición entera | Booleano que indica pertenencia al intervalo. |
| `es_critica` | Medición entera | Booleano que indica si es válida y alcanza 90. |
| `calcular_promedio` | Suma y cantidad de aceptadas | Promedio o `None`. |
| `mostrar_resumen` | Contadores y promedio | Mostrar el informe. |
| `procesar_mediciones` | Cantidad entera | Leer mediciones y coordinar el procesamiento. |

#### Implementación completa

```python
def es_medicion_valida(valor):
    return 0 <= valor <= 100


def es_critica(valor):
    return es_medicion_valida(valor) and valor >= 90


def calcular_promedio(suma, cantidad):
    if cantidad == 0:
        return None
    return suma / cantidad


def mostrar_resumen(aceptadas, invalidas, criticas, promedio):
    print(f"Aceptadas: {aceptadas}")
    print(f"Inválidas: {invalidas}")
    print(f"Críticas: {criticas}")
    if promedio is None:
        print("Sin datos válidos")
    else:
        print(f"Promedio: {promedio:.2f}")


def procesar_mediciones(cantidad):
    if cantidad < 0:
        print("Cantidad inválida")
        return

    aceptadas = 0
    invalidas = 0
    criticas = 0
    suma = 0

    for intento in range(cantidad):
        valor = int(input())
        if not es_medicion_valida(valor):
            invalidas += 1
            continue

        aceptadas += 1
        suma += valor
        if es_critica(valor):
            criticas += 1

    promedio = calcular_promedio(suma, aceptadas)
    mostrar_resumen(aceptadas, invalidas, criticas, promedio)


cantidad = int(input())
procesar_mediciones(cantidad)
```

#### Explicación de la implementación

**Predicados.** `es_medicion_valida` retorna el resultado de una comparación encadenada. `es_critica` reutiliza ese predicado para garantizar que una medición superior a 100 no se considere crítica. Ambos pueden comprobarse sin teclado ni consola.

**Procesamiento.** `procesar_mediciones` inicializa sus contadores locales al comenzar cada llamada. Al detectar un dato inválido, incrementar `invalidas` y ejecutar `continue` impide actualizar la suma y los demás contadores. El ciclo sigue consumiendo exactamente una lectura por iteración.

**Promedio.** El contrato de `calcular_promedio` presupone una cantidad no negativa de mediciones aceptadas y su suma correspondiente. Retornar `None` para cero aceptadas evita dividir entre cero. No confundir la ausencia de promedio con un promedio igual a cero: si todas las mediciones válidas son cero, el promedio es `0.0`.

**Presentación.** `mostrar_resumen` comprueba `promedio is None`. El operador `is` permite comprobar la identidad con el objeto especial `None`; no sustituye a `==` en comparaciones numéricas. El formato de dos decimales pertenece a la presentación, no al cálculo.

**Coordinación.** El código principal obtiene la cantidad e invoca el procesamiento. La condición inicial muestra el mensaje de cantidad inválida y el retorno anticipado impide leer mediciones. El formato numérico está garantizado por el enunciado; no se exige recuperación de texto no convertible.

#### Traza de ejecución

Para cinco mediciones: 20, -5, 90, 101 y 100.

| Lectura | Valor | Aceptadas | Inválidas | Críticas | Suma |
|---|---:|---:|---:|---:|---:|
| Inicial | — | 0 | 0 | 0 | 0 |
| 1 | 20 | 1 | 0 | 0 | 20 |
| 2 | -5 | 1 | 1 | 0 | 20 |
| 3 | 90 | 2 | 1 | 1 | 110 |
| 4 | 101 | 2 | 2 | 1 | 110 |
| 5 | 100 | 3 | 2 | 2 | 210 |

#### Entrada y salida esperadas

Entrada:

```text
5
20
-5
90
101
100
```

Salida:

```text
Aceptadas: 3
Inválidas: 2
Críticas: 2
Promedio: 70.00
```

#### Casos de comprobación

Cada secuencia incluye primero la cantidad. La barra `/` separa líneas de entrada.

| Entrada | Aceptadas | Inválidas | Críticas | Promedio o estado |
|---|---:|---:|---:|---|
| 5 / 20 / -5 / 90 / 101 / 100 | 3 | 2 | 2 | 70.00 |
| 3 / 89 / 90 / 100 | 3 | 0 | 2 | 93.00 |
| 2 / -1 / 101 | 0 | 2 | 0 | Sin datos válidos |
| 1 / 0 | 1 | 0 | 0 | 0.00 |
| 0 | 0 | 0 | 0 | Sin datos válidos |
| -1 | — | — | — | Cantidad inválida |

#### Ejecución

Guardar el bloque completo en un archivo local denominado `resumen_mediciones.py` y ejecutar `python3 resumen_mediciones.py` o `py resumen_mediciones.py` en Windows. Este nombre es una propuesta de archivo para la demostración, no una referencia a un recurso preexistente del repositorio.

<a id="ejercicios"></a>

## 3. Ejercicios prácticos

Resolver los ejercicios de forma progresiva. Implementar las funciones solicitadas y comprobarlas mediante llamadas directas con los argumentos indicados. Presuponer tipos correctos y números reales finitos, salvo indicación contraria. Cuando se solicite rechazar un dominio en una función de cálculo, retornar `None` y mostrar un mensaje descriptivo desde el código llamador. Comprobar `is None` antes de utilizar un retorno en otra operación. En funciones de coordinación o presentación, mostrar el mensaje y finalizar con `return` cuando corresponda. No utilizar listas, diccionarios, recursividad ni variables globales modificables. Registrar al menos una comprobación adicional por ejercicio, preferentemente de frontera cuando exista.

Las tablas muestran valores retornados, salvo que se especifique una salida de presentación. Los argumentos separados por comas corresponden a una misma llamada. No incluir el código de comprobación dentro de las funciones de cálculo.

<a id="faciles"></a>

### Nivel fácil

#### 3.01 · Fácil · Doble de un número

**Enunciado.** Definir `doble(numero)` para retornar dos veces cualquier entero recibido. Invocar la función con distintos argumentos y almacenar al menos un resultado para utilizarlo en una operación posterior. No imprimir dentro de la función.

**Casos de comprobación**

| Argumento | Retorno esperado |
|---|---:|
| 6 | 12 |
| 0 | 0 |
| -7 | -14 |

#### 3.02 · Fácil · Área de un rectángulo

**Enunciado.** Definir `area_rectangulo(base, altura)` para calcular el producto de dos dimensiones reales positivas. Presuponer dimensiones válidas. Mostrar el área desde el código llamador con dos decimales. Comprobar una llamada posicional y otra por nombre.

| Argumentos | Retorno esperado |
|---|---:|
| 5, 4 | 20 |
| 2.5, 3 | 7.5 |
| 0.5, 0.5 | 0.25 |

#### 3.03 · Fácil · Paridad retornada

**Enunciado.** Definir `es_par(numero)` para retornar un booleano que indique si un entero es divisible por dos. Admitir cero y enteros negativos. Utilizar el resultado en una condición externa para mostrar `Par` o `Impar`.

| Argumento | Retorno esperado | Presentación |
|---|---|---|
| 7 | False | Impar |
| 0 | True | Par |
| -8 | True | Par |

#### 3.04 · Fácil · Máximo de tres

**Enunciado.** Definir `mayor(a, b, c)` para retornar el mayor de tres enteros. Admitir empates y números negativos. No utilizar `max()` ni ordenar valores.

| Argumentos | Retorno esperado |
|---|---:|
| 8, 3, 8 | 8 |
| -8, -3, -5 | -3 |
| 4, 4, 4 | 4 |
| 1, 2, 3 | 3 |

#### 3.05 · Fácil · Tarifa configurable

**Enunciado.** Definir `tarifa_servicio(horas, tarifa=6)` para calcular el costo de una cantidad entera no negativa de horas. Admitir una tarifa real no negativa; presuponer ambos dominios válidos. Utilizar el valor predeterminado, proporcionar otro valor y realizar una llamada por nombre.

| Llamada | Retorno esperado |
|---|---:|
| `tarifa_servicio(4)` | 24 |
| `tarifa_servicio(4, 8)` | 32 |
| `tarifa_servicio(tarifa=3, horas=2)` | 6 |
| `tarifa_servicio(0)` | 0 |

#### 3.05.1 · Fácil · Mensaje configurable

**Enunciado.** Definir `mostrar_mensaje(nombre, saludo="Hola", despedida=False)` para mostrar un saludo seguido del nombre. Si `despedida` es verdadera, mostrar una segunda línea con `Hasta pronto`. Comprobar llamadas con los valores predeterminados, argumentos posicionales y argumentos por nombre. Omitir el saludo en una llamada que active la despedida.

| Llamada | Salida esperada |
|---|---|
| `mostrar_mensaje("Ana")` | Hola Ana |
| `mostrar_mensaje("Luis", "Bienvenido")` | Bienvenido Luis |
| `mostrar_mensaje("Ana", despedida=True)` | Hola Ana / Hasta pronto |

La barra `/` separa líneas de salida.

<a id="guiados"></a>

### Nivel guiado

#### 3.06 · Guiado · Suma de un intervalo

**Enunciado.** Definir `sumar_rango(inicio, fin)` para retornar la suma de todos los enteros del intervalo inclusivo. Admitir valores negativos, cero y positivos. Rechazar un intervalo invertido. No utilizar `sum()` ni la fórmula de progresión aritmética.

**Guía de construcción.** Comprobar el orden de los extremos; inicializar un acumulador local; recorrer el intervalo; retornar después de completar el procesamiento.

| Argumentos | Retorno esperado |
|---|---|
| 3, 6 | 18 |
| -3, 2 | -3 |
| 5, 5 | 5 |
| 6, 3 | `None` |

#### 3.07 · Guiado · Factorial validado

**Enunciado.** Definir `factorial(numero)` para retornar el producto de los enteros desde 1 hasta el número recibido. Establecer `0! = 1`. Rechazar negativos. No utilizar `math.factorial()` ni recursividad.

**Guía de construcción.** Identificar el elemento neutro de la multiplicación, seleccionar el intervalo de factores y analizar el ciclo vacío para cero.

| Argumento | Retorno esperado |
|---|---|
| 0 | 1 |
| 1 | 1 |
| 5 | 120 |
| 7 | 5040 |
| -2 | `None` |

#### 3.08 · Guiado · Contar divisores positivos

**Enunciado.** Definir `contar_divisores(numero)` para retornar cuántos enteros positivos dividen exactamente al entero recibido. Admitir únicamente enteros mayores que cero y rechazar los demás.

**Guía de construcción.** Recorrer los candidatos entre 1 y el número inclusive; comprobar el residuo de cada división; incrementar un contador únicamente cuando la división sea exacta.

| Argumento | Retorno esperado |
|---|---|
| 12 | 6 |
| 1 | 1 |
| 13 | 2 |
| 36 | 9 |
| 0 | `None` |

#### 3.09 · Guiado · Composición de costos y descuentos

**Enunciado.** Definir `costo(cantidad, precio)` y `aplicar_descuento(total, porcentaje=0)`. Comprobar también una llamada que omita el porcentaje. La primera retorna el subtotal de una cantidad entera no negativa y un precio real no negativo. La segunda retorna el importe después de aplicar un porcentaje en [0,100] a un total no negativo. Rechazar cualquier valor fuera de esos dominios. Definir `mostrar_total(total)` para presentar el importe con dos decimales.

**Guía de construcción.** Comprobar primero cada función de forma independiente y luego utilizar el retorno de la primera como entrada de la segunda. Mantener el formato únicamente en la función de presentación. Si el subtotal es `None`, mostrar `Cantidad o precio inválido` y no invocar el descuento. Si el descuento retorna `None`, mostrar `Porcentaje inválido` y no presentar un importe.

| Cantidad, precio, porcentaje | Salida esperada |
|---|---|
| 4, 12, 25 | 36.00 |
| 3, 10, 0 | 30.00 |
| 3, 10, 100 | 0.00 |
| 0, 10, 25 | 0.00 |
| 3, 10, 101 | Porcentaje inválido |
| -1, 10, 0 | Cantidad o precio inválido |

#### 3.10 · Guiado · Potencia mediante iteración

**Enunciado.** Definir `potencia(base, exponente)` para retornar una potencia de base entera y exponente entero no negativo. Establecer que cualquier base elevada a cero produce 1, incluido el caso `0, 0`, como convención de este ejercicio. Rechazar exponentes negativos. No utilizar `**` ni `pow()`.

**Guía de construcción.** Inicializar el producto con el elemento neutro, repetir la multiplicación tantas veces como indique el exponente y comprobar exponentes cero, pares e impares.

| Argumentos | Retorno esperado |
|---|---|
| 2, 10 | 1024 |
| -3, 3 | -27 |
| -3, 4 | 81 |
| 0, 0 | 1 |
| 2, -1 | `None` |

<a id="autonomos"></a>

### Nivel autónomo

#### 3.11 · Autónomo · Número perfecto

**Enunciado.** Un entero positivo es perfecto cuando equivale a la suma de sus divisores positivos propios, es decir, los menores que él. Diseñar `sumar_divisores_propios(numero)` y `es_perfecto(numero)`; reutilizar la primera en la segunda. Retornar un entero y un booleano, respectivamente, para entradas válidas. Rechazar valores menores que 1 retornando `None` en ambas funciones; comprobar el resultado de la primera antes de compararlo. No utilizar funciones de agregación.

| Argumento | Suma de divisores propios | Retorno de `es_perfecto` |
|---|---:|---|
| 1 | 0 | False |
| 6 | 6 | True |
| 8 | 7 | False |
| 28 | 28 | True |
| 0 | `None` | `None` |

#### 3.12 · Autónomo · Máximo común divisor

**Enunciado.** Definir `mcd(a, b)` mediante el algoritmo de Euclides. Admitir cualquier par de enteros, trabajar con sus valores absolutos y retornar un entero no negativo. Establecer `mcd(0, 0) = 0` como convención. No utilizar `math.gcd()`. El algoritmo de Euclides conserva el máximo común divisor al sustituir el par de números por el segundo número y el residuo de la división, hasta obtener un segundo número igual a cero. Registrar una traza para un caso no trivial.

| Argumentos | Retorno esperado |
|---|---:|
| 48, 18 | 6 |
| -48, 18 | 6 |
| 0, 15 | 15 |
| 15, 0 | 15 |
| 0, 0 | 0 |
| 35, 64 | 1 |

#### 3.13 · Autónomo · Consumo de energía por tramos

**Enunciado.** Calcular el importe de un consumo entero no negativo de energía mediante una tarifa progresiva simulada: los primeros 100 kWh a 0.10 por unidad, los siguientes 100 a 0.15 y los que excedan 200 a 0.20. Sumar un cargo fijo de 3.00 incluso cuando el consumo sea cero. Definir `costo_consumo(kwh)`, `total_factura(kwh)` y una función de presentación. Rechazar consumos negativos retornando `None` en ambas funciones de cálculo y mostrar `Consumo inválido` desde la presentación. No sumar el cargo fijo si el costo variable es `None`. Aplicar cada tarifa solo a las unidades que pertenecen a su tramo. No redondear resultados intermedios; mostrar el total con dos decimales.

| Consumo | Costo variable | Total presentado |
|---:|---:|---:|
| 0 | 0.00 | 3.00 |
| 100 | 10.00 | 13.00 |
| 101 | 10.15 | 13.15 |
| 200 | 25.00 | 28.00 |
| 250 | 35.00 | 38.00 |
| -1 | `None` | Consumo inválido |

#### 3.14 · Autónomo · Control de calidad de lotes

**Enunciado.** Leer una cantidad entera no negativa de productos y después una medición entera de cada producto. Considerar inválidas las mediciones fuera de [0,100]. Clasificar las válidas como conformes si pertenecen a [70,90] y no conformes en otro caso. Definir funciones para validar, determinar conformidad y calcular el porcentaje de conformes respecto de las mediciones válidas. Diseñar una función de coordinación y otra de presentación. Si no existen válidas, mostrar `Sin mediciones válidas` en lugar del porcentaje. Rechazar una cantidad negativa antes de leer mediciones. Presuponer formato entero correcto.

| Cantidad y mediciones | Válidas | Inválidas | Conformes | No conformes | Porcentaje presentado |
|---|---:|---:|---:|---:|---|
| 5: 70, 90, 69, 91, 101 | 4 | 1 | 2 | 2 | 50.00% |
| 3: 70, 80, 90 | 3 | 0 | 3 | 0 | 100.00% |
| 2: -1, 101 | 0 | 2 | 0 | 0 | Sin mediciones válidas |
| 0: sin mediciones | 0 | 0 | 0 | 0 | Sin mediciones válidas |
| -1 | — | — | — | — | Cantidad inválida |

#### 3.15 · Autónomo · Clasificación por suma de dígitos

**Enunciado.** Definir `sumar_digitos(numero)` para retornar la suma de los dígitos decimales del valor absoluto de un entero. Definir `contar_digitos(numero)` para retornar la cantidad de dígitos, considerando que cero tiene un dígito. Definir `clasificar(numero)` para retornar `Alta` si el promedio de sus dígitos es mayor o igual a 5 y `Baja` en otro caso. Reutilizar las funciones anteriores. No convertir el número a cadena ni utilizar colecciones; realizar el procesamiento mediante operaciones aritméticas y ciclos. Justificar cómo se resuelve el caso cero.

| Número | Suma | Cantidad de dígitos | Clasificación |
|---:|---:|---:|---|
| 1234 | 10 | 4 | Baja |
| -987 | 24 | 3 | Alta |
| 0 | 0 | 1 | Baja |
| 55 | 10 | 2 | Alta |
| 10009 | 10 | 5 | Baja |

<a id="pc"></a>

## 4. PC3.05 · Práctica de clase: identificación de números primos en un intervalo

### Contexto y enunciado

Construir un programa que analice intervalos enteros y determine cuántos números primos contiene cada intervalo. Un número primo es un entero mayor o igual a 2 que posee exactamente dos divisores positivos: 1 y él mismo. Los números negativos, cero y uno no son primos.

Separar la determinación de primalidad, el conteo dentro del intervalo y la presentación. El programa debe permitir comprobar cada responsabilidad por separado, sin depender del teclado para probar las funciones de cálculo.

### Requisitos funcionales y contratos

| Función | Entradas | Resultado y comportamiento |
|---|---|---|
| `es_primo(n)` | Un entero | Retornar `True` si es primo; `False` en otro caso. Admitir cualquier entero. |
| `contar_primos(inicio, fin)` | Dos enteros | Retornar la cantidad de primos del intervalo inclusivo. Retornar `None` si `inicio > fin`. |
| `mostrar_resultado(cantidad)` | Entero no negativo | Mostrar `Cantidad de primos: N`; retornar `None`. |

Leer dos enteros, uno por línea. Presuponer formato entero correcto. Invocar la función de conteo, presentar su resultado mediante la función correspondiente y comprobar si el retorno es `None` y, en ese caso, mostrar únicamente `Intervalo inválido`. No volver a solicitar datos.

### Restricciones de implementación

- Resolver en Python, de acuerdo con el lenguaje de este material. La versión Java del tema, si corresponde, constituye una alternativa independiente.
- Mantener los nombres y responsabilidades de las funciones indicadas.
- Utilizar condiciones, ciclos, operadores aritméticos y funciones propias.
- Reutilizar `es_primo` desde `contar_primos`; no duplicar la regla de primalidad.
- No utilizar listas, matrices, diccionarios, recursividad ni bibliotecas que resuelvan directamente la primalidad.
- No utilizar variables globales modificables ni efectuar lecturas o impresiones dentro de las funciones de cálculo.
- Si el conteo retorna `None`, mostrar `Intervalo inválido` desde el código principal y no invocar `mostrar_resultado`.
- Comprobar el intervalo antes de recorrerlo y no tratar como inválidos sus extremos negativos cuando estén ordenados.

### Casos de aceptación

| Entrada (inicio, fin) | Retorno del conteo | Salida esperada |
|---|---|---|
| 2, 10 | 4 | Cantidad de primos: 4 |
| -3, 1 | 0 | Cantidad de primos: 0 |
| 7, 7 | 1 | Cantidad de primos: 1 |
| 10, 2 | `None` | Intervalo inválido |
| 0, 2 | 1 | Cantidad de primos: 1 |
| 14, 16 | 0 | Cantidad de primos: 0 |
| 20, 40 | 4 | Cantidad de primos: 4 |
| 49, 49 | 0 | Cantidad de primos: 0 |

Comprobar además `es_primo` de forma aislada con -1, 0, 1, 2, 9 y 97. Los resultados esperados son `False`, `False`, `False`, `True`, `False` y `True`, respectivamente.

### Entregables y evidencias

Crear una carpeta personal `PC3.05` separada de las demostraciones. Guardar la implementación en `solucion.py`. Registrar en `evidencias/PC3.05.md` los contratos, una breve descripción de la descomposición, la versión real de Python, comandos utilizados, entradas, resultados esperados, resultados obtenidos y una prueba adicional de frontera con la justificación del error que permitiría detectar.

Ejecutar desde la carpeta de trabajo:

```bash
python3 --version
python3 solucion.py
```

En Windows, utilizar `py --version` y `py solucion.py` cuando corresponda. Para pruebas mediante archivos de entrada, crear `casos/entrada-01.txt` con los dos enteros en líneas separadas. En Bash utilizar:

```bash
python3 solucion.py < casos/entrada-01.txt
```

En CMD utilizar:

```bat
py solucion.py < casos\entrada-01.txt
```

En PowerShell utilizar:

```powershell
Get-Content casos/entrada-01.txt | py solucion.py
```

Para comprobar las funciones de manera aislada, realizar llamadas directas con argumentos concretos, sin ejecutar simultáneamente la lectura interactiva. Se puede organizar el código de prueba por separado o utilizar temporalmente llamadas de comprobación en lugar del bloque principal.

### Registro en Git

- Crear un commit funcional, por ejemplo `feat(pc3.05): implementar-regla-principal`.
- Obtener el hash real mediante `git rev-parse HEAD` y anotarlo en la evidencia.
- Revisar el cambio con `git show HASH` y comparar avances mediante `git diff HASH_ANTERIOR HASH_ACTUAL`, cuando exista un commit anterior. Sustituir los marcadores por hashes reales.
- Conservar evidencias coherentes con la versión del código entregada.

No se requiere proyecto acumulativo ni rúbrica individual adicional para esta PC.

<a id="esencial"></a>

## Lo esencial

- Una función delimita una responsabilidad y permite reutilizar y comprobar una operación de manera independiente.
- `def` define la función; una llamada con paréntesis ejecuta su cuerpo. Los parámetros pertenecen al contexto local de cada llamada.
- Los argumentos pueden suministrarse por posición o por nombre; los parámetros pueden disponer de valores predeterminados.
- `return` finaliza la llamada y entrega un resultado; `print()` produce un efecto y retorna `None`.
- La ausencia de retorno explícito también produce `None`. Diferenciar la ausencia de resultado de valores válidos como cero o `False`.
- Reasignar un parámetro local no reasigna el nombre externo. Modificar un objeto mutable compartido es una operación diferente.
- Un contrato especifica entradas, precondiciones, resultados, efectos y tratamiento de incumplimientos. Las anotaciones de tipos no validan automáticamente.
- Los ciclos acumuladores suelen retornar después de finalizar; las búsquedas pueden retornar anticipadamente cuando existe evidencia suficiente.
- Separar cálculo, validación, coordinación y presentación según las responsabilidades del problema.
- Comprobar casos normales, fronteras, errores y llamadas repetidas. Utilizar condiciones para validar dominios y comparar resultados esperados. Retornar `None` ante un cálculo inválido cuando el contrato lo indique.

<a id="referencias"></a>

## Referencias técnicas

- [Tutorial oficial de Python 3.14](https://docs.python.org/3.14/tutorial/).
- [Python: definición de funciones](https://docs.python.org/3.14/tutorial/controlflow.html#defining-functions).
- [Python: argumentos predeterminados](https://docs.python.org/3.14/tutorial/controlflow.html#default-argument-values).
- [Python: argumentos por nombre](https://docs.python.org/3.14/tutorial/controlflow.html#keyword-arguments).
- [Python: modelo de ejecución y resolución de nombres](https://docs.python.org/3.14/reference/executionmodel.html#naming-and-binding).
- [Python: instrucción return](https://docs.python.org/3.14/reference/simple_stmts.html#the-return-statement).
- [Python: biblioteca estándar](https://docs.python.org/3.14/library/).

[Anterior: Iteración](../../3.04-iteracion/python/material.md) · [Siguiente: Cadenas](../../3.06-cadenas/python/material.md)
