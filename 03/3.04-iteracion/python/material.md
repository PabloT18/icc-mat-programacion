# Programación

![UPS · Carrera de Computación](../../../assets/logos/ups-computacion.png)

## 3.04 · Repetición, contadores y acumuladores · Python

**Universidad Politécnica Salesiana** · Computación · Cuenca  
**Unidad 3:** Lenguaje de Programación  
**Docente:** Ing. Pablo Torres, Mgtr.  
**Contacto:** ptorresp@ups.edu.ec

[Anterior: Condicionales](../../3.03-estructuras-control/python/material.md) · [Siguiente: Funciones](../../3.05-funciones/python/material.md)

## Descripción general

Procesar varias mediciones, revisar intentos o construir un resumen exige repetir una operación y conservar información entre pasos. Diseñar una repetición implica decidir qué se repite, qué cambia y qué permite terminar. Escribir menos líneas es una ventaja de organización; utilizar un bucle no garantiza por sí solo que un algoritmo sea más rápido.

**Prerrequisitos:** utilizar variables, conversiones, operaciones aritméticas, comparaciones, condicionales y operadores lógicos. Desarrollar los ejemplos sin listas ni funciones propias. Presentar un recorrido breve de texto como anticipo de cadenas; reservar su tratamiento completo para 3.06.

## Índice

- [Conceptos y ejemplos](#concepto-1)
- [Demostraciones guiadas](#demostracion)
- [Ejercicios y PC](#ejercicios)
- [Práctica de clase](#pc)
- [Lo esencial](#esencial)

<a id="concepto-1"></a>

## 1. Conceptos y ejemplos

### 1.1 Repetición y estado

**Definición.** Una iteración es una ejecución del cuerpo de un bucle. El estado es el conjunto de valores relevantes que el programa conserva en un momento. Un bucle transforma ese estado y vuelve a comprobar cómo continuar.

**Propósito.** Aplicar una misma regla a varios datos sin copiar instrucciones. Separar la regla de procesamiento del mecanismo que proporciona cada dato.

Antes de programar, responder:

| Decisión | Pregunta de diseño | Ejemplo |
|---|---|---|
| Inicialización | ¿Con qué valores comenzar? | Cantidad y suma en cero |
| Continuación | ¿Cuándo ejecutar otra vuelta? | Mientras queden datos |
| Procesamiento | ¿Qué hacer con el dato actual? | Validar y acumular |
| Actualización | ¿Qué cambia para avanzar? | Leer otro dato o aumentar un contador |
| Resultado | ¿Qué mostrar al terminar? | Cantidad y promedio |

Distinguir el dato actual del resumen acumulado. Reasignar `total = dato` reemplaza el historial; usar `total += dato` conserva lo anterior y agrega el nuevo valor.

### 1.2 `for`: recorrer elementos

**Definición.** `for` obtiene sucesivamente elementos de un iterable y ejecuta el cuerpo con cada uno. Un iterable es un objeto del que se pueden obtener elementos para recorrer, como un rango o un texto. No definir `for` únicamente como «repetir un número conocido de veces»: esa es una aplicación frecuente, no su significado general.

**Sintaxis conceptual:**

```text
for variable in iterable:
    instrucciones
```

**Funcionamiento.** Obtener el siguiente elemento, asignarlo a la variable y ejecutar el bloque. Al agotarse los elementos, continuar después del bucle. Con un iterable vacío, ejecutar cero vueltas.

```python
for turno in range(1, 4):
    print(f"Turno {turno}")
print("Fin")
```

**Salida esperada:**

```text
Turno 1
Turno 2
Turno 3
Fin
```

La sangría ubica `print("Fin")` fuera del cuerpo: ejecutarlo una vez. Indentarlo dentro produciría tres mensajes. Elegir nombres con significado; la variable `turno` representa el elemento actual y no un acumulador.

**Recorrido de texto:**

```python
for letra in "sol":
    print(letra)
```

**Salida esperada:** `s`, `o`, `l`, una letra por línea. No necesitar índices para visitar los caracteres en orden.

### 1.3 `range`: inicio, límite y paso

**Definición.** `range` representa una secuencia de enteros. Utilizar uno, dos o tres argumentos. El límite de parada siempre queda excluido, tanto al ascender como al descender.

| Forma | Inicio | Paso | Interpretación |
|---|---|---|---|
| `range(fin)` | 0 | 1 | Avanzar desde cero antes de fin |
| `range(inicio, fin)` | inicio | 1 | Avanzar de uno en uno |
| `range(inicio, fin, paso)` | inicio | paso | Avanzar según el signo y tamaño del paso |

| Expresión | Valores recorridos | Vueltas |
|---|---|---|
| `range(4)` | 0, 1, 2, 3 | 4 |
| `range(2, 7)` | 2, 3, 4, 5, 6 | 5 |
| `range(2, 20, 3)` | 2, 5, 8, 11, 14, 17 | 6 |
| `range(15, 3, -4)` | 15, 11, 7 | 3 |
| `range(6, 6)` | Ninguno | 0 |
| `range(2, 8, -1)` | Ninguno | 0 |

Con paso positivo, continuar mientras el valor sea menor que `fin`; con paso negativo, mientras sea mayor. No describir todos los rangos como «hasta fin menos uno»: un paso distinto de uno puede detenerse mucho antes. Rechazar paso cero: produciría `ValueError`. Usar argumentos enteros; `range(1.5)` produce `TypeError`.

Para incluir n al contar de 1 a n, usar `range(1, n + 1)`. Para incluir cero al descender desde n, usar `range(n, -1, -1)`. El signo del paso debe conducir hacia el límite; Python no lo deduce a partir del inicio y del fin.

```python
for numero in range(5, 0, -2):
    print(numero)
print(len(range(5, 0, -2)))
```

**Salida esperada:** `5`, `3`, `1`, `3`, en líneas separadas. `len` informa la cantidad de elementos. No confundir el último valor con el número de vueltas.

Un rango no necesita guardar una lista con todos sus enteros. En preguntas que utilicen `list(range(...))`, interpretar `list` únicamente como una forma de visualizar sus valores; no necesitar listas para resolver las prácticas.

### 1.4 Variable de recorrido y número de ejecuciones

Cambiar la variable dentro de `for` no modifica el siguiente elemento del rango:

```python
for numero in range(3):
    numero = 20
    print(numero)
```

**Salida esperada:** tres líneas con `20`. Al comenzar cada vuelta, `for` vuelve a asignar el siguiente elemento. No intentar controlar el recorrido con `numero += 1` dentro de este bucle.

También construir el rango una sola vez al iniciar el `for`. Cambiar después la variable usada como límite no reconstruye ese rango. En cambio, un `while` vuelve a evaluar su condición en cada entrada.

### 1.5 `while`: repetir mientras una condición sea verdadera

**Definición.** Evaluar una condición antes de cada vuelta y ejecutar el cuerpo mientras su resultado sea verdadero. Es una prueba de entrada: el cuerpo puede no ejecutarse ninguna vez.

**Propósito.** Repetir hasta alcanzar un estado, recibir una señal de salida o satisfacer una validación. También poder realizar conteos conocidos, aunque un `for` con rango suele comunicar mejor ese propósito.

```python
restantes = 3
while restantes > 0:
    print(restantes)
    restantes -= 1
print("Fin")
```

**Salida esperada:** `3`, `2`, `1`, `Fin`, en líneas separadas.

| Comprobación | restantes antes | ¿Entrar? | Salida | restantes después |
|---|---|---|---|---|
| 1 | 3 | Sí | 3 | 2 |
| 2 | 2 | Sí | 2 | 1 |
| 3 | 1 | Sí | 1 | 0 |
| 4 | 0 | No | — | 0 |

La condición se comprueba cuatro veces, pero el cuerpo se ejecuta tres. Inicializar `restantes = 0` produciría solamente `Fin`.

### 1.6 Terminación y progreso

**Concepto.** Para justificar que un bucle termina, identificar un avance que no pueda repetirse indefinidamente. En el conteo anterior, `restantes` disminuye hasta cero. En una lectura interactiva, la terminación puede depender de que el usuario proporcione finalmente el dato esperado.

No basta con escribir una condición de salida: verificar que el estado pueda alcanzarla. Si comenzar en 1 y sumar 2, nunca obtener 10. En ese caso, `while numero != 10` no terminaría por alcanzar igualdad; una condición basada en un límite puede ser más adecuada, según el contrato.

| Problema | Causa | Corrección de diseño |
|---|---|---|
| Repetir el mismo dato | No volver a leer | Actualizar la entrada en todas las rutas que continúan |
| Contador inmóvil | Omitir actualización | Avanzar una vez por vuelta |
| Alejarse del límite | Usar el signo incorrecto | Revisar la magnitud de progreso |
| Esperar igualdad imposible | Saltar sobre el objetivo | Usar un límite adecuado o garantizar alcanzabilidad |
| Depender de entrada externa | El usuario nunca envía salida | Declarar la dependencia o establecer máximo de intentos |

Para interrumpir un bucle accidental en terminal, usar `Ctrl+C`; en un notebook, interrumpir la ejecución de la celda. Corregir la causa antes de volver a ejecutar.

### 1.7 Elegir `for` o `while`

| Situación | Elección natural | Justificación |
|---|---|---|
| Leer exactamente seis mediciones | `for` | Tener un lote de tamaño conocido |
| Recorrer un texto completo | `for` | Visitar sus elementos |
| Repetir una entrada hasta validarla | `while` | Depender del dato recibido |
| Leer hasta una marca de cierre | `while` | Desconocer la cantidad de datos |
| Lograr tres válidos con máximo cinco lecturas | `while` | Combinar dos condiciones de continuidad |

No decidir por una regla absoluta de «conocido frente a desconocido». Elegir la estructura que muestre con claridad cómo avanza el algoritmo. Un `for` puede terminar anticipadamente y un `while` puede ejecutar exactamente cinco vueltas.

### 1.8 Contadores, acumuladores y banderas

**Contador.** Registrar cuántas veces ocurre un evento. Aumentar normalmente en uno. **Acumulador.** Combinar valores, por ejemplo una suma. **Bandera.** Conservar un estado lógico, como haber encontrado un dato.

```python
cantidad = 0
total = 0
hay_multiplo = False
for numero in range(1, 7):
    if numero % 3 == 0:
        cantidad += 1
        total += numero
        hay_multiplo = True
print(cantidad, total, hay_multiplo)
```

**Salida esperada:** `2 9 True`. Recorrer seis números, contar dos coincidencias y sumar sus magnitudes. No usar el total como si fuera la cantidad.

**Inicialización.** Usar cero para sumas y conteos. Para productos, usar uno: multiplicar desde cero mantendría siempre cero. El producto vacío permite definir `0! = 1` cuando no se ejecuta ninguna multiplicación.

**Invariante.** Expresar una propiedad que se conserva tras cada vuelta. En el ejemplo, después de procesar cada número, `cantidad` cuenta los múltiplos de 3 ya visitados y `total` contiene su suma. Si reiniciar `total = 0` dentro del bucle, romper esta interpretación.

### 1.9 Condiciones dentro del bucle y posición de las instrucciones

Una condición decide qué hacer en una vuelta; no detiene automáticamente el bucle. Separar «dato rechazado», «iteración omitida» y «proceso terminado».

```python
aceptados = 0
for valor in range(1, 5):
    if valor > 2:
        aceptados += 1
    print(aceptados)
```

**Salida esperada:** `0`, `0`, `1`, `2`, una por línea. El `print` está dentro del `for` pero fuera del `if`: mostrar un resultado parcial en cada vuelta. Moverlo fuera del `for` produciría solo `2`.

Al predecir una salida, seguir operaciones y sangría. Un mensaje es una cadena literal; escribir `print("Aceptado")` dentro de una condición de rechazo no vuelve verdadero el requisito ni corrige el programa. No inferir el flujo a partir de los nombres o del texto impreso.

### 1.10 Centinelas y entradas inválidas

**Centinela.** Reservar un valor para indicar cierre. No incluirlo en la suma, cantidad, mínimo ni máximo. Elegir uno distinguible del dominio permitido y comprobarlo antes de rechazar un dato fuera del dominio.

**Ejemplo.** Sumar enteros no negativos hasta `-1`. Garantizar formato entero en este primer caso.

```python
total = 0
valor = int(input())
while valor != -1:
    if valor >= 0:
        total += valor
    else:
        print("Dato inválido")
    valor = int(input())
print(f"Suma: {total}")
```

Para entradas `4`, `-2`, `6`, `-1`, esperar:

```text
Dato inválido
Suma: 10
```

La lectura final pertenece al `while`, no al `if`: también avanzar después de un inválido. Si el primer valor es `-1`, mostrar `Suma: 0`. Declarar que se espera una marca de cierre; no confundir fin de archivo con centinela.

### 1.11 `break` y `continue`

**`break`.** Terminar inmediatamente el bucle más interno que contiene la instrucción. Continuar después de ese bucle.

```python
for numero in range(1, 8):
    if numero == 4:
        break
    print(numero)
print("Cierre")
```

**Salida esperada:** `1`, `2`, `3`, `Cierre`, en líneas separadas. No imprimir 4 porque la salida ocurre antes de `print(numero)`.

**`continue`.** Omitir el resto de la vuelta actual. En `for`, solicitar el siguiente elemento; en `while`, volver a evaluar la condición.

```python
for numero in range(1, 6):
    if numero == 3:
        continue
    print(numero)
```

**Salida esperada:** `1`, `2`, `4`, `5`, en líneas separadas. No terminar al encontrar 3.

En `while`, actualizar antes de una ruta con `continue` si ese avance es necesario:

```python
numero = 0
while numero < 5:
    numero += 1
    if numero == 3:
        continue
    print(numero)
```

Obtener la misma salida. Si ubicar el incremento después de `continue`, podría repetirse indefinidamente el estado que activa el salto. Preferir un `if` claro cuando no sea necesario saltar.

### 1.12 Validar formato y dominio sin perder progreso

El formato responde si el texto se puede convertir; el dominio responde si el valor convertido es permitido. `int("abc")` y `int("3.5")` producen `ValueError`; el entero 200 puede convertirse correctamente y aun así estar fuera de un intervalo permitido.

```python
valido = False
while not valido:
    texto = input()
    try:
        numero = int(texto)
    except ValueError:
        print("Formato inválido")
    else:
        if numero <= 0:
            print("Debe ser positivo")
        else:
            valido = True
print(f"Aceptado: {numero}")
```

Para `abc`, `0`, `3`, esperar `Formato inválido`, `Debe ser positivo` y `Aceptado: 3`, en líneas separadas. La lectura ocurre al inicio de cada vuelta. El `else` alineado con `except` pertenece al manejo de excepciones y se ejecuta cuando la conversión no falla; no es la alternativa de un `if`.

### 1.13 Mínimo, máximo y promedio de datos aceptados

No inicializar máximo en cero si todos los datos pueden ser negativos. Tampoco inicializar mínimo en cero si todos pueden ser positivos. Tomar el primer dato aceptado como referencia inicial de ambos extremos.

**Esquema conceptual:**

```text
Si el dato es válido:
    Si todavía no hay aceptados:
        mínimo = dato
        máximo = dato
    En otro caso:
        actualizar los extremos cuando corresponda
    aumentar cantidad y sumar el dato
Al terminar:
    calcular promedio solo si cantidad es mayor que cero
```

Después de k aceptados, mantener que suma corresponde a esos k valores y que los extremos también pertenecen al conjunto aceptado. Rechazar un dato no debe alterar ese resumen. El caso sin datos requiere una salida propia y evita dividir entre cero.

### 1.14 Condiciones de parada combinadas

Para reunir tres aceptados con un máximo de cinco lecturas, continuar mientras `aceptados < 3 and lecturas < 5`. Terminar cuando se alcance cualquiera de los dos límites. Usar `or` obligaría a seguir mientras falte cualquiera de los objetivos y podría exceder el máximo de lecturas.

Separar los contadores: una entrada inválida puede consumir un intento sin incrementar aceptados. Especificar además si un error de formato consume intento; esa decisión pertenece al contrato, no al lenguaje.

### 1.15 Bucles anidados y costo

```python
visitas = 0
for fila in range(1, 3):
    for columna in range(1, 4):
        visitas += 1
        print(fila, columna)
print(f"Visitas: {visitas}")
```

**Salida esperada:**

```text
1 1
1 2
1 3
2 1
2 2
2 3
Visitas: 6
```

Cada nueva fila inicia el recorrido completo de columnas. Para f filas y c columnas con límites fijos, visitar f × c parejas. Si el límite interno depende de la fila, no multiplicar por una constante inexistente: contar las vueltas de cada recorrido.

Inicializar un total global antes de ambos bucles y un total por fila dentro del externo, antes del interno. Usar variables distintas. Un `break` interno no termina el bucle externo.

### 1.16 Pruebas y errores frecuentes

| Prueba | Error que permite detectar |
|---|---|
| Cero vueltas | Usar una variable nunca inicializada |
| Una vuelta | Desfase de límites |
| Último valor incluido y siguiente excluido | Error en range o comparación |
| Todos los datos rechazados | Promedio con cantidad cero |
| Centinela como primera entrada | Procesar la señal como dato |
| Error seguido de dato válido | No renovar lectura después del error |
| Todos los valores negativos | Máximo inicializado indebidamente en cero |
| Límite de intentos y objetivo simultáneos | Prioridad de estado final incorrecta |

Construir trazas con columnas para dato, condición, contador y acumulador. Registrar valores después de cada actualización. No confundir una salida esperada con una ejecución efectivamente realizada.

### Síntesis visual

![Infografía técnica de repetición, contadores y acumuladores](../assets/infografia.svg)

<a id="demostracion"></a>

## 2. Demostraciones guiadas

### 2.1 `for`: contar y sumar coincidencias

**Problema.** Contar y sumar los enteros pares del intervalo [1,10]. Recorrer los diez valores una vez y actualizar únicamente ante paridad. No almacenar una lista.

**Fuente:** [ejemplos/demo.py](ejemplos/demo.py).

<!-- example: demo.py -->
```python
total = 0
cantidad = 0
for numero in range(1, 11):
    if numero % 2 == 0:
        total += numero
        cantidad += 1
print(f"Cantidad: {cantidad}")
print(f"Suma: {total}")
```

**Salida esperada:**

```text
Cantidad: 5
Suma: 30
```

| Dato par procesado | Cantidad después | Total después |
|---|---|---|
| 2 | 1 | 2 |
| 4 | 2 | 6 |
| 6 | 3 | 12 |
| 8 | 4 | 20 |
| 10 | 5 | 30 |

Los impares también se visitan, pero no cambian el resumen. Interpretar `cantidad` como coincidencias, no como vueltas.

### 2.2 `while`: alcanzar un objetivo con máximo de lecturas

**Problema.** Leer como máximo cuatro enteros para reunir dos valores no negativos. Garantizar formato entero. Rechazar negativos con `Dato inválido`; contar cada lectura como intento. Mostrar lecturas, aceptados y suma; después `Objetivo` si se reunieron dos, o `Límite` en caso contrario. No leer más datos al terminar.

**Fuente:** [ejemplos/demo_while.py](ejemplos/demo_while.py).

<!-- example: demo_while.py -->
```python
lecturas = 0
aceptados = 0
total = 0
while lecturas < 4 and aceptados < 2:
    valor = int(input())
    lecturas += 1
    if valor < 0:
        print("Dato inválido")
    else:
        aceptados += 1
        total += valor
print(f"Lecturas: {lecturas}")
print(f"Aceptados: {aceptados}")
print(f"Suma: {total}")
if aceptados == 2:
    print("Objetivo")
else:
    print("Límite")
```

Para `-3`, `4`, `7`, esperar:

```text
Dato inválido
Lecturas: 3
Aceptados: 2
Suma: 11
Objetivo
```

| Lectura | Dato | Aceptados después | Suma después | ¿Continuar? |
|---|---|---|---|---|
| 1 | -3 | 0 | 0 | Sí |
| 2 | 4 | 1 | 4 | Sí |
| 3 | 7 | 2 | 11 | No |

Probar también cuatro negativos y comprobar cuatro rechazos, aceptados cero, suma cero y estado `Límite`. Probar `-1`, `-2`, `5`, `6`: alcanzar el objetivo en la última lectura y mostrar `Objetivo`.

### Ejecutar y contrastar

Abrir terminal dentro de `03/3.04-iteracion/python/ejemplos/` y ejecutar:

```bash
python3 demo.py
python3 demo_while.py
```

En Windows, usar `py` si ese es el comando de la instalación. Para la segunda demostración, ingresar un entero por línea. Guardar entradas en un archivo y ejecutar `python3 demo_while.py < entrada.txt` para repetir una prueba. Predecir primero la traza y contrastarla con la salida real.

<a id="ejercicios"></a>

## 3. Ejercicios prácticos y PC

Resolver en orden: cuatro ejercicios fáciles, cuatro guiados, dos autónomos y la PC. Cada actividad es independiente. Leer un dato por línea y no agregar mensajes a input(), para conservar las salidas de referencia. En las tablas, `/` separa líneas; no escribirlo como parte del dato. Garantizar formato y dominio únicamente cuando el enunciado lo indique. Resolver en Python sin funciones propias ni listas. Registrar al menos un caso adicional por actividad.

En los ejercicios autónomos, elegir y justificar la estructura antes de programar.

### 3.01 · Fácil · for · Turnos numerados

Leer un entero n entre 0 y 20, garantizado válido. Mostrar los turnos de 1 a n, uno por línea. Mostrar siempre Fin después del recorrido.

**Orientación:** usar un rango que incluya n y ubicar el cierre fuera del bucle.

| Entrada | Salida esperada |
|---|---|
| 3 | 1 / 2 / 3 / Fin |
| 1 | 1 / Fin |
| 0 | Fin |

### 3.02 · Fácil · for · Suma de cuatro lecturas

Leer exactamente cuatro enteros, uno por línea. Admitir valores positivos, negativos y cero. Mostrar únicamente la suma final. No usar listas ni sum().

**Orientación:** inicializar el acumulador antes del ciclo y realizar una lectura en cada vuelta.

| Entradas | Salida esperada |
|---|---|
| 2 / 3 / 4 / 5 | 14 |
| -2 / 0 / 2 / 0 | 0 |
| -1 / -2 / -3 / -4 | -10 |

### 3.03 · Fácil · while · Cuenta regresiva

Leer un entero n entre 0 y 20, garantizado válido. Mostrar desde n hasta 1, uno por línea, y después Inicio. Usar while.

**Orientación:** comprobar el estado antes de imprimir y disminuirlo una vez por vuelta.

| Entrada | Salida esperada |
|---|---|
| 3 | 3 / 2 / 1 / Inicio |
| 1 | 1 / Inicio |
| 0 | Inicio |

### 3.04 · Fácil · while · Esperar un positivo

Leer enteros hasta obtener uno estrictamente positivo. Garantizar formato correcto y que finalmente se ingresará un positivo. Por cada valor menor o igual a cero, mostrar No positivo. Al aceptar, mostrar Aceptado: seguido de un espacio y el número. Usar while; no usar break.

**Orientación:** realizar una lectura inicial y renovarla dentro del ciclo mientras el dato sea inválido.

| Entradas | Salida esperada |
|---|---|
| 0 / -2 / 4 | No positivo / No positivo / Aceptado: 4 |
| 3 | Aceptado: 3 |
| -1 / 1 | No positivo / Aceptado: 1 |

### 3.05 · Guiado · for · Resumen de latencias

Leer primero n entero entre 0 y 10. Leer luego exactamente n latencias enteras. Garantizar el formato de todos los datos. Admitir latencias entre 0 y 1000 inclusive; mostrar Dato inválido por cada valor fuera del dominio. No repetir una lectura inválida: consumir uno de los n lugares.

Al finalizar, mostrar Aceptados: cantidad, Lentas: cantidad de aceptados mayores que 200 y Promedio: con dos decimales. Si no existen aceptados, mostrar Sin datos en lugar de la línea del promedio. Mantener las dos líneas de cantidades incluso en ese caso.

**Guía de construcción:**

1. Separar cantidad de lecturas, cantidad de aceptados y cantidad de lentas.
2. Inicializar suma y contadores antes del for.
3. Validar el dato antes de modificar el resumen.
4. Acumular únicamente aceptados y contar lentas dentro de esa rama.
5. Dividir por aceptados, no por n; proteger el caso cero.

| Entradas | Salida esperada |
|---|---|
| 4 / 100 / 300 / -1 / 200 | Dato inválido / Aceptados: 3 / Lentas: 1 / Promedio: 200.00 |
| 2 / -1 / 1001 | Dato inválido / Dato inválido / Aceptados: 0 / Lentas: 0 / Sin datos |
| 0 | Aceptados: 0 / Lentas: 0 / Sin datos |
| 2 / 0 / 1000 | Aceptados: 2 / Lentas: 1 / Promedio: 500.00 |

**Traza por completar:** número de lectura, dato, validez, aceptados, lentas y suma.

### 3.06 · Guiado · for · Inspección por zonas

Leer f zonas y c equipos por zona, ambos enteros de 1 a 4. Para cada zona, leer c estados enteros, garantizados 0 o 1: 1 significa operativo y 0 requiere revisión. Leer primero todos los estados de la zona 1, después los de la zona 2 y así sucesivamente.

Mostrar después de cada zona: Zona X: Y operativos. Al terminar, mostrar Revisar: Z, con el número total de estados 0. Usar dos for anidados; no almacenar los estados en listas.

**Guía de construcción:**

1. Usar el bucle externo para las zonas y el interno para sus equipos.
2. Reiniciar operativos al comenzar cada zona.
3. Inicializar el total de revisiones antes de ambos bucles.
4. Actualizar un contador según cada estado.
5. Mostrar el resumen de zona después del interno y el global después del externo.

| Entradas | Salida esperada |
|---|---|
| 2 / 3 / 1 / 0 / 1 / 0 / 0 / 1 | Zona 1: 2 operativos / Zona 2: 1 operativos / Revisar: 3 |
| 1 / 1 / 0 | Zona 1: 0 operativos / Revisar: 1 |
| 1 / 2 / 1 / 1 | Zona 1: 2 operativos / Revisar: 0 |

**Traza por completar:** zona, equipo, estado, operativos de la zona y revisiones globales.

### 3.07 · Guiado · while · Confirmación con intentos limitados

Simular una confirmación local con la palabra exacta listo. Permitir como máximo tres lecturas de texto. Cada respuesta distinta debe mostrar Reintentar, incluso la tercera incorrecta. Detener inmediatamente al recibir listo. Al terminar, mostrar Intentos: N y después Confirmado o Límite alcanzado. No leer después de confirmar ni superar tres lecturas. No normalizar texto. No representar esta simulación como autenticación real.

**Guía de construcción:**

1. Inicializar intentos en cero y una bandera confirmado en falso.
2. Continuar mientras queden intentos y no exista confirmación.
3. Leer y aumentar intentos antes de clasificar la respuesta.
4. Actualizar la bandera al coincidir; imprimir Reintentar en otro caso.
5. Determinar el estado final por la bandera, incluyendo éxito en el tercer intento.

| Entradas disponibles | Salida esperada |
|---|---|
| listo | Intentos: 1 / Confirmado |
| no / listo | Reintentar / Intentos: 2 / Confirmado |
| a / b / listo | Reintentar / Reintentar / Intentos: 3 / Confirmado |
| a / b / c | Reintentar / Reintentar / Reintentar / Intentos: 3 / Límite alcanzado |

**Traza por completar:** respuesta, intentos, confirmado y decisión de continuar.

### 3.08 · Guiado · while · Total hasta cierre

Leer enteros hasta recibir -1. Garantizar formato y presencia eventual del centinela. Aceptar importes de 0 a 100 inclusive. Para otros valores, mostrar Fuera de rango y continuar. No procesar -1 como importe ni como error. Al terminar, mostrar Cantidad: N y Total: S. Usar while.

**Guía de construcción:**

1. Reservar el centinela fuera del dominio aceptado.
2. Comprobar cierre antes de clasificar por rango.
3. Mantener cantidad y total únicamente con datos válidos.
4. Renovar la lectura también después de un rechazo.
5. Probar el cierre inmediato y no confundir cero con salida.

| Entradas | Salida esperada |
|---|---|
| 20 / 150 / 0 / -1 | Fuera de rango / Cantidad: 2 / Total: 20 |
| -1 | Cantidad: 0 / Total: 0 |
| -2 / 100 / -1 | Fuera de rango / Cantidad: 1 / Total: 100 |

**Traza por completar:** dato, cierre, aceptación, cantidad y total.

### 3.09 · Autónomo · Informe de un lote

Un sistema entrega un lote de n eventos, con n entero entre 0 y 20. Leer n y después sus n códigos, uno por línea. Los códigos son enteros garantizados entre 100 y 599. Clasificar de 100 a 299 como Informativos, de 300 a 399 como Advertencias y de 400 a 599 como Errores. Mostrar esas tres cantidades, en ese orden, con el formato Etiqueta: cantidad. Procesar cada evento una sola vez y sin guardar una colección.

| Entradas | Salida esperada |
|---|---|
| 5 / 200 / 301 / 404 / 500 / 299 | Informativos: 2 / Advertencias: 1 / Errores: 2 |
| 0 | Informativos: 0 / Advertencias: 0 / Errores: 0 |
| 3 / 299 / 300 / 400 | Informativos: 1 / Advertencias: 1 / Errores: 1 |

**Justificación personal — completar antes de programar:**

- Estructura elegida y motivo: ____________________
- Información conocida antes de comenzar: ____________________
- Condición de terminación y caso de cero datos: ____________________
- Por qué la otra estructura sería menos directa en este problema: ____________________

### 3.10 · Autónomo · Registro de ocupación

Un laboratorio registra cambios de ocupación. Comenzar con cero personas y capacidad de seis. Leer órdenes exactas entrar, salir o fin hasta recibir fin. Garantizar que finalmente llegará fin. Aceptar entrar si hay espacio y salir si hay alguien. Mostrar Completo al intentar entrar con seis personas, Vacío al intentar salir con cero y Orden inválida para cualquier otro texto. Las operaciones aceptadas no producen mensajes intermedios. Al terminar, mostrar Ocupación: N y Entradas aceptadas: E. Contar todas las entradas aceptadas, aunque después algunas personas salgan. No leer después de fin.

| Entradas | Salida esperada |
|---|---|
| entrar / entrar / salir / fin | Ocupación: 1 / Entradas aceptadas: 2 |
| salir / otra / fin | Vacío / Orden inválida / Ocupación: 0 / Entradas aceptadas: 0 |
| fin | Ocupación: 0 / Entradas aceptadas: 0 |

Agregar una prueba con siete órdenes entrar consecutivas y cierre.

**Justificación personal — completar antes de programar:**

- Estructura elegida y motivo: ____________________
- Por qué no conocer de antemano la cantidad de órdenes: ____________________
- Estado que cambia y condición de terminación: ____________________
- Cómo impedir ocupación negativa o superior a la capacidad: ____________________

<a id="pc"></a>

### 3.11 · PC3.04 · Resumen de temperaturas

Leer temperaturas hasta recibir el entero 999. Convertir cada línea directamente con int. Aceptar valores de -20 a 50 inclusive. Mostrar Formato inválido si la conversión falla y Fuera de rango si el entero no pertenece al dominio. Ambos errores deben permitir una nueva lectura y no modificar el resumen. Comprobar 999 antes del rango; no contarlo, sumarlo ni tratarlo como error.

Al terminar, mostrar Cantidad: N, Mínimo: m, Máximo: M y Promedio: p con dos decimales, una línea por resultado. Si no existen temperaturas válidas, mostrar únicamente Sin datos como resumen final, después de los mensajes de error que hayan ocurrido. Garantizar que la secuencia de entradas incluye finalmente 999. No usar listas, sum(), min() ni max(); calcular el resumen incrementalmente.

| Entradas | Salida esperada |
|---|---|
| 10 / 20 / 999 | Cantidad: 2 / Mínimo: 10 / Máximo: 20 / Promedio: 15.00 |
| 999 | Sin datos |
| -30 / -10 / 999 | Fuera de rango / Cantidad: 1 / Mínimo: -10 / Máximo: -10 / Promedio: -10.00 |
| abc / 0 / 999 | Formato inválido / Cantidad: 1 / Mínimo: 0 / Máximo: 0 / Promedio: 0.00 |
| -20 / 50 / 999 | Cantidad: 2 / Mínimo: -20 / Máximo: 50 / Promedio: 15.00 |
| 3.5 / 51 / 999 | Formato inválido / Fuera de rango / Sin datos |
| -15 / -5 / 999 | Cantidad: 2 / Mínimo: -15 / Máximo: -5 / Promedio: -10.00 |

**Entregables:** justificar la estructura elegida, definir el estado, construir una traza con errores y datos válidos, implementar la solución y registrar resultados esperados y reales. Explicar cómo inicializar extremos con el primer aceptado y cómo garantizar una nueva lectura tras cada rechazo. Agregar una prueba propia de frontera.

**Evidencia:** guardar la solución personal en una carpeta PC3.04. Ejecutar `python3 solucion.py < casos/entrada-01.txt` o usar `py` en Windows. Registrar versión, comandos y salidas en `evidencias/PC3.04.md`. Crear un commit `feat(pc3.04): resumir-temperaturas`; obtener el hash real con `git rev-parse HEAD` y revisar cambios con `git show HASH_REAL`. No inventar hashes. No requerir proyecto acumulativo ni rúbrica individual.

<a id="esencial"></a>

## Lo esencial

- Definir qué cambia en cada vuelta y por qué termina el proceso.
- Distinguir recorrido, conteo de coincidencias y acumulación de magnitudes.
- Recordar que range excluye el límite, incluso al descender.
- Validar antes de actualizar el resumen y excluir el centinela.
- Comprobar cero vueltas, cero aceptados y todos los datos negativos.
- Predecir el flujo por condiciones y sangría, no por el texto de los mensajes.

## Referencias técnicas

- [Python: for, range, break y continue](https://docs.python.org/3/tutorial/controlflow.html).
- [Python: sentencia while](https://docs.python.org/3/reference/compound_stmts.html#the-while-statement).
- [Python: tipo range](https://docs.python.org/3/library/stdtypes.html#ranges).
- [Python: manejo de excepciones](https://docs.python.org/3/tutorial/errors.html#handling-exceptions).
