# Programación

![UPS · Carrera de Computación](../../../assets/logos/ups-computacion.png)

## 3.08 · Recorridos, búsqueda y transformación · Python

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

Una lista permite almacenar varias observaciones, pero su utilidad depende de los algoritmos que permiten consultarlas y procesarlas. Un sistema de consumos puede localizar una lectura, seleccionar valores válidos, convertir unidades y calcular un resumen. Aunque todas estas operaciones utilizan ciclos, sus resultados y estados son diferentes.

Este tema estudia los patrones de recorrido, búsqueda, filtrado, transformación y reducción como operaciones reutilizables. También incorpora acumulados parciales, comparación de vecinos, eliminación estable de duplicados y mezcla de listas ordenadas. El objetivo es seleccionar un patrón según el contrato y justificar su comportamiento mediante trazas e invariantes.

**Prerrequisitos:** condiciones, ciclos, funciones, parámetros obligatorios y opcionales, cadenas, listas, índices, slicing, mutabilidad y copias. Presuponer tipos correctos y valores numéricos finitos. Validar dominios mediante condiciones y retornos anticipados. No utilizar lanzamiento ni manejo de excepciones, matrices, diccionarios, conjuntos, clases, recursividad ni bibliotecas externas. Introducir comprensiones simples después de los ciclos explícitos.

### Objetivos de aprendizaje

- Diferenciar recorridos por valor, posición y enumeración.
- Implementar búsquedas lineales con terminación temprana o recorrido completo.
- Construir filtros y transformaciones que preserven las entradas.
- Aplicar reducciones, acumulados y predicados globales.
- Diseñar algoritmos de selección estable y mezcla ordenada.
- Interpretar invariantes, costos y casos de frontera.
- Componer funciones con contratos verificables.

## Índice

- [Descripción general](#descripcion)
- [1. Conceptos y ejemplos](#conceptos)
  - [1.1 Recorrido por valor y por posición](#concepto-1)
  - [1.2 Enumeración, recorridos parciales y simultáneos](#enumeracion)
  - [1.3 Estado, contadores, acumuladores e invariantes](#estado)
  - [1.4 Búsqueda lineal y terminación temprana](#concepto-2)
  - [1.5 Búsqueda de todas las coincidencias y criterios configurables](#coincidencias)
  - [1.6 Filtrado y conservación de orden y duplicados](#concepto-3)
  - [1.7 Transformación y combinación de patrones](#transformacion)
  - [1.8 Reducción, extremos y promedios](#concepto-4)
  - [1.9 Predicados globales: alguno y todos](#predicados)
  - [1.10 Acumulados parciales y procesamiento de vecinos](#acumulados)
  - [1.11 Duplicados, frecuencias y selección estable](#duplicados)
  - [1.12 Mezcla de listas ordenadas](#mezcla)
  - [1.13 Mutación durante recorridos y comprensiones de listas](#mutacion)
  - [1.14 Composición, contratos y costo de los patrones](#contratos)
  - [1.15 Errores frecuentes, pruebas y buenas prácticas](#errores)
- [2. Demostraciones guiadas](#demostracion)
  - [2.1 Seleccionar positivos y calcular su suma](#demo-1)
  - [2.2 Analizar consumos registrados](#demo-2)
- [3. Ejercicios prácticos](#ejercicios)
- [4. PC3.08 · Práctica de clase](#pc)
- [Lo esencial](#esencial)
- [Referencias técnicas](#referencias)

<a id="conceptos"></a>

## 1. Conceptos y ejemplos

<a id="concepto-1"></a>

### 1.1 Recorrido por valor y por posición

#### Definición y propósito

Recorrer una lista consiste en visitar sus elementos según un orden determinado. Un recorrido completo visita cada posición una vez; uno parcial puede detenerse cuando encuentra evidencia suficiente. El patrón de recorrido no determina por sí mismo el resultado: el cuerpo del ciclo puede consultar, contar, buscar o construir otra lista.

**Analogía.** Revisar las facturas de una carpeta permite consultar cada importe sin conocer su número de posición. Si se necesita identificar qué factura ocupa un lugar específico, también se debe conservar la posición. En una lista, estas dos necesidades corresponden al recorrido por valor y al recorrido por índice.

#### Recorrido directo

```python
datos = [4, 7, 4]
for valor in datos:
    print(valor)
```

**Salida:** `4`, `7`, `4`, en líneas independientes. El nombre `valor` recibe sucesivamente las referencias a los elementos. Los duplicados se visitan tantas veces como aparecen.

#### Recorrido por índice

```python
datos = [4, 7, 4]
for i in range(len(datos)):
    print(i, datos[i])
```

**Salida esperada:**

```text
0 4
1 7
2 4
```

#### Recorrido con while

```python
datos = [4, 7, 4]
i = 0
while i < len(datos):
    print(i, datos[i])
    i += 1
```

La condición se comprueba antes de acceder a la posición. Incrementar el índice en cada iteración evita repetir indefinidamente el mismo elemento. Para una lista vacía, el cuerpo no se ejecuta.

| Patrón | Utilizar cuando | Estado explícito |
|---|---|---|
| `for valor in datos` | Solo interesa el contenido. | Valor actual. |
| `for i in range(len(datos))` | Se necesita acceder o modificar una posición. | Índice. |
| `while` | El avance depende de condiciones adicionales. | Índice y condición de continuidad. |

No confundir el valor con el índice. En `[4, 7, 4]`, el valor 7 ocupa la posición 1; utilizar 7 como índice no consulta ese elemento.

<a id="enumeracion"></a>

### 1.2 Enumeración, recorridos parciales y simultáneos

#### Enumerar índice y valor

`enumerate(datos)` produce sucesivamente pares de índice y valor. La asignación `for indice, valor in ...` distribuye los dos componentes en nombres independientes. No es necesario construir una lista de pares ni estudiar tuplas en profundidad para utilizar esta sintaxis.

```python
for indice, valor in enumerate([4, 7]):
    print(indice, valor)
```

**Salida:** `0 4` y `1 7`.

```python
for numero, producto in enumerate(["Pan", "Leche"], start=1):
    print(f"{numero}. {producto}")
```

**Salida:** `1. Pan` y `2. Leche`. El parámetro opcional `start` modifica la numeración generada, no los índices reales de la lista.

#### Recorrer un intervalo de posiciones

```python
datos = [10, 20, 30, 40, 50]
for i in range(1, 4):
    print(i, datos[i])
```

**Salida:** `1 20`, `2 30`, `3 40`. El límite superior de `range` se excluye. Validar los extremos antes de acceder cuando procedan de parámetros.

#### Recorrer en sentido inverso

```python
datos = [10, 20, 30]
for i in range(len(datos) - 1, -1, -1):
    print(datos[i])
```

**Salida:** `30`, `20`, `10`. El recorrido no modifica el orden de la lista. `reversed(datos)` también permite recorrer en sentido inverso sin ordenar ni invertir el original.

#### Recorrer dos listas relacionadas

```python
productos = ["Pan", "Leche", "Arroz"]
precios = [1, 2, 3]
if len(productos) == len(precios):
    for i in range(len(productos)):
        print(productos[i], precios[i])
else:
    print("Longitudes incompatibles")
```

**Salida:** `Pan 1`, `Leche 2`, `Arroz 3`. La correspondencia depende de conservar el orden de ambas listas. `zip(productos, precios)` permite expresar el mismo recorrido, pero por defecto termina al agotarse la lista más corta; comprobar las longitudes si el contrato exige correspondencia completa.

```python
for producto, precio in zip(["Pan", "Leche"], [1, 2]):
    print(producto, precio)
```

No ordenar una sola de dos listas relacionadas si la posición representa una asociación.

<a id="estado"></a>

### 1.3 Estado, contadores, acumuladores e invariantes

El estado de un algoritmo reúne los valores que deben conservarse entre iteraciones. Un contador registra cuántos elementos cumplen una regla; un acumulador combina valores; una lista de resultados conserva elementos seleccionados o transformados.

Un invariante es una propiedad que se mantiene antes y después de cada iteración. Permite justificar que el resultado parcial representa correctamente los elementos ya procesados.

```python
datos = [3, -2, 5, 0]
contador = 0
suma = 0
for valor in datos:
    if valor > 0:
        contador += 1
        suma += valor
print(contador, suma)
```

**Salida:** `2 8`.

| Elemento procesado | Contador | Suma |
|---|---:|---:|
| Inicialización | 0 | 0 |
| 3 | 1 | 3 |
| -2 | 1 | 3 |
| 5 | 2 | 8 |
| 0 | 2 | 8 |

**Invariante:** después de procesar los primeros `k` elementos, `contador` representa la cantidad de positivos de ese prefijo y `suma` su suma. La inicialización satisface la propiedad para cero elementos. Cada iteración conserva la propiedad porque actualiza ambos valores únicamente si el elemento es positivo. Al finalizar, el prefijo coincide con toda la lista.

Inicializar los acumuladores antes del ciclo. Reiniciarlos dentro del cuerpo elimina el estado de las iteraciones anteriores.

```python
def contar_mayores(datos, limite=0):
    cantidad = 0
    for valor in datos:
        if valor > limite:
            cantidad += 1
    return cantidad

print(contar_mayores([1, 5, 8]))
print(contar_mayores([1, 5, 8], limite=5))
print(contar_mayores([]))
```

**Salida:** `3`, `1`, `0`. El retorno se ubica fuera del ciclo para contabilizar todas las coincidencias.

<a id="concepto-2"></a>

### 1.4 Búsqueda lineal y terminación temprana

La búsqueda lineal examina elementos en orden hasta encontrar una coincidencia o agotar la colección. No requiere datos ordenados. El contrato debe indicar si interesa existencia, posición, valor o todas las coincidencias.

#### Primera posición con break

```python
datos = [4, 7, 4]
posicion = -1
for i, valor in enumerate(datos):
    if valor == 7:
        posicion = i
        break
print(posicion)
```

**Salida:** `1`. El valor `-1` representa ausencia en este contrato, que utiliza índices no negativos. No utilizar ese resultado directamente como índice: Python interpretaría `-1` como el último elemento.

#### Primera posición con retorno anticipado

```python
def buscar_primero(datos, objetivo):
    for i, valor in enumerate(datos):
        if valor == objetivo:
            return i
    return -1

print(buscar_primero([4, 7, 7], 7))
print(buscar_primero([4, 7, 7], 9))
print(buscar_primero([], 7))
```

**Salida:** `1`, `-1`, `-1`.

| Iteración para objetivo 7 | Índice | Valor | Decisión |
|---|---:|---:|---|
| 1 | 0 | 4 | Continuar |
| 2 | 1 | 7 | Retornar 1 |
| No ejecutada | 2 | 7 | La llamada ya terminó |

Retornar ausencia únicamente después de agotar las alternativas. Una comparación falsa no demuestra que el objetivo esté ausente.

#### Existencia y métodos incorporados

```python
datos = [4, 7, 7]
objetivo = 9
print(objetivo in datos)
if objetivo in datos:
    print(datos.index(objetivo))
else:
    print("No encontrado")
```

**Salida:** `False` y `No encontrado`. `index()` retorna la primera posición, pero produce `ValueError` si no existe coincidencia. Comprobar pertenencia antes de invocarlo evita ese error; la búsqueda explícita permite resolverlo en un solo recorrido. No implementar manejo de excepciones.

Para una lista de longitud `n`, una búsqueda exitosa puede realizar una comparación en el mejor caso y hasta `n` en el peor. Una búsqueda sin coincidencias examina los `n` elementos. Esta relación describe el costo del algoritmo, no un tiempo fijo en segundos.

<a id="coincidencias"></a>

### 1.5 Búsqueda de todas las coincidencias y criterios configurables

Buscar todas las coincidencias requiere recorrer la lista completa. El resultado puede ser una lista de índices, una lista de valores o una cantidad. No son resultados equivalentes.

```python
def buscar_posiciones(datos, objetivo):
    posiciones = []
    for i, valor in enumerate(datos):
        if valor == objetivo:
            posiciones.append(i)
    return posiciones

print(buscar_posiciones([4, 1, 4, 4], 4))
print(buscar_posiciones([4, 1], 9))
```

**Salida:** `[0, 2, 3]` y `[]`.

| Objetivo | Resultado para `[4, 1, 4, 4]` y valor 4 |
|---|---|
| Existencia | `True` |
| Primera posición | `0` |
| Última posición | `3` |
| Todas las posiciones | `[0, 2, 3]` |
| Frecuencia | `3` |

#### Búsqueda textual configurable

```python
def buscar_nombre(datos, objetivo, ignorar_mayusculas=True):
    if ignorar_mayusculas:
        objetivo = objetivo.casefold()
    for i, nombre in enumerate(datos):
        candidato = nombre
        if ignorar_mayusculas:
            candidato = nombre.casefold()
        if candidato == objetivo:
            return i
    return -1

nombres = ["Ana", "Luis", "ANA"]
print(buscar_nombre(nombres, "ana"))
print(buscar_nombre(nombres, "ana", ignorar_mayusculas=False))
print(nombres)
```

**Salida:** `0`, `-1`, `['Ana', 'Luis', 'ANA']`. Normalizar únicamente los valores utilizados en la comparación. No reemplazar los elementos originales si el contrato exige conservar su escritura.

<a id="concepto-3"></a>

### 1.6 Filtrado y conservación de orden y duplicados

Filtrar consiste en seleccionar los elementos que satisfacen un predicado. La salida contiene entre cero y tantos elementos como la entrada. Un filtro estable conserva el orden relativo de los elementos seleccionados; no elimina duplicados por sí mismo.

```python
def filtrar_pares(datos):
    resultado = []
    for valor in datos:
        if valor % 2 == 0:
            resultado.append(valor)
    return resultado

print(filtrar_pares([3, 2, 4, 2, 5]))
print(filtrar_pares([1, 3]))
```

**Salida:** `[2, 4, 2]` y `[]`.

| Valor | Cumple | Resultado parcial |
|---:|---|---|
| 3 | No | `[]` |
| 2 | Sí | `[2]` |
| 4 | Sí | `[2, 4]` |
| 2 | Sí | `[2, 4, 2]` |
| 5 | No | `[2, 4, 2]` |

El invariante establece que la salida parcial contiene exactamente los elementos aceptados del prefijo procesado, en su orden original.

#### Filtro con límites opcionales

```python
def filtrar_rango(datos, minimo=0, maximo=100):
    if minimo > maximo:
        return None
    resultado = []
    for valor in datos:
        if minimo <= valor <= maximo:
            resultado.append(valor)
    return resultado

print(filtrar_rango([-1, 0, 50, 100, 101]))
print(filtrar_rango([0, 50, 100], minimo=60))
print(filtrar_rango([1], 5, 2))
```

**Salida:** `[0, 50, 100]`, `[100]`, `None`. Una selección vacía es válida; un intervalo invertido no lo es. Comprobar `is None` en el código llamador para distinguirlos.

<a id="transformacion"></a>

### 1.7 Transformación y combinación de patrones

Transformar consiste en producir un resultado por cada elemento de entrada. A diferencia del filtrado, una transformación individual conserva la cantidad de elementos. Puede cambiar sus valores o tipos.

```python
def escalar(datos, factor=2):
    resultado = []
    for valor in datos:
        resultado.append(valor * factor)
    return resultado

print(escalar([2, -1, 3]))
print(escalar([2, -1, 3], factor=3))
```

**Salida:** `[4, -2, 6]` y `[6, -3, 9]`.

#### Transformación condicionada

```python
def corregir(datos):
    resultado = []
    for valor in datos:
        if valor < 0:
            resultado.append(0)
        else:
            resultado.append(valor * 2)
    return resultado

print(corregir([-2, 0, 3]))
```

**Salida:** `[0, 0, 6]`. Cada rama agrega exactamente un elemento.

#### Filtrar y transformar

```python
resultado = []
for valor in [2, -1, 3]:
    if valor >= 0:
        resultado.append(valor * 2)
print(resultado)
```

**Salida:** `[4, 6]`. La condición determina qué elementos sobreviven y la expresión determina el valor de cada resultado.

| Patrón | Entrada | Salida | Longitud |
|---|---|---|---|
| Filtrar positivos | `[2, -1, 3]` | `[2, 3]` | Puede disminuir |
| Duplicar valores | `[2, -1, 3]` | `[4, -2, 6]` | Se conserva |
| Filtrar y duplicar | `[2, -1, 3]` | `[4, 6]` | Puede disminuir |

Separar los patrones en funciones cuando se necesite reutilizarlos o comprobarlos independientemente. Integrarlos en un solo ciclo cuando las responsabilidades sean simples y el contrato lo permita.

<a id="concepto-4"></a>

### 1.8 Reducción, extremos y promedios

Reducir consiste en combinar los elementos de una secuencia para obtener un resumen, normalmente un número o un booleano. La suma, el conteo, el mínimo y el máximo son reducciones frecuentes.

```python
def sumar(datos):
    total = 0
    for valor in datos:
        total += valor
    return total

print(sumar([2, 3, 4]))
print(sumar([]))
```

**Salida:** `9`, `0`. Cero es el elemento neutro de la suma.

#### Máximo sin valor artificial

```python
def mayor(datos):
    if len(datos) == 0:
        return None
    maximo = datos[0]
    for valor in datos[1:]:
        if valor > maximo:
            maximo = valor
    return maximo

print(mayor([-8, -2, -5]))
print(mayor([]))
```

**Salida:** `-2`, `None`. Inicializar con cero produciría un resultado incorrecto para listas exclusivamente negativas. El invariante indica que `maximo` es el mayor valor del prefijo visitado. El corte crea una lista adicional; también se puede recorrer por índice desde 1 para evitar esa copia.

#### Promedio

```python
def promedio(datos):
    if not datos:
        return None
    total = 0
    for valor in datos:
        total += valor
    return total / len(datos)

print(promedio([0, 0]))
print(promedio([2, 4, 6]))
print(promedio([]))
```

**Salida:** `0.0`, `4.0`, `None`.

| Operación | Lista vacía | Justificación |
|---|---|---|
| Suma | 0 | Elemento neutro |
| Conteo | 0 | No existen elementos |
| Producto | 1 | Elemento neutro |
| Máximo o mínimo | `None` según contrato | No existe un elemento candidato |
| Promedio | `None` según contrato | No existe denominador positivo |

`sum`, `min` y `max` son alternativas incorporadas. `min(datos, default=None)` y `max(datos, default=None)` permiten expresar un resultado para una colección vacía. Implementar primero el algoritmo explícito cuando el objetivo sea comprender la reducción.

<a id="predicados"></a>

### 1.9 Predicados globales: alguno y todos

Un predicado es una operación que retorna un booleano. Aplicar un predicado a una lista permite determinar si algún elemento satisface una regla o si todos la satisfacen.

```python
def alguno_negativo(datos):
    for valor in datos:
        if valor < 0:
            return True
    return False


def todos_validos(datos, minimo=0, maximo=100):
    for valor in datos:
        if not minimo <= valor <= maximo:
            return False
    return True

print(alguno_negativo([0, -1, 5]))
print(alguno_negativo([]))
print(todos_validos([0, 100]))
print(todos_validos([0, 101]))
print(todos_validos([]))
```

**Salida:** `True`, `False`, `True`, `False`, `True`. Presuponer límites ordenados en este ejemplo.

La existencia se confirma con una coincidencia; la universalidad se refuta con un contraejemplo. La verdad vacía explica por qué todos los elementos de una lista vacía cumplen una condición: no existe un contraejemplo. Sin embargo, una regla de negocio puede exigir al menos un elemento.

```python
def lote_aceptable(datos):
    if not datos:
        return False
    for valor in datos:
        if not 0 <= valor <= 100:
            return False
    return True

print(lote_aceptable([]))
print(lote_aceptable([0, 100]))
```

**Salida:** `False`, `True`.

`any()` y `all()` evalúan la verdad de los elementos de un iterable y pueden terminar anticipadamente. No equivalen automáticamente a aplicar una condición específica sobre números.

```python
print(any([]), all([]))
print(any([0, 2]), all([0, 2]))
print(all([True, True]))
```

**Salida:** `False True`, `True False`, `True`. El número 2 es verdadero en contexto booleano; cero es falso. Para validar un dominio numérico, evaluar explícitamente el predicado correspondiente.

<a id="acumulados"></a>

### 1.10 Acumulados parciales y procesamiento de vecinos

Una reducción entrega un resumen final. Un acumulado parcial conserva el resumen correspondiente a cada prefijo de la lista. El estado acumulado se actualiza antes de agregar el resultado de la posición actual.

```python
def acumulados(datos):
    resultado = []
    total = 0
    for valor in datos:
        total += valor
        resultado.append(total)
    return resultado

print(acumulados([2, 5, 1]))
print(acumulados([3, -5, 2]))
```

**Salida:** `[2, 7, 8]` y `[3, -2, 0]`.

| Posición | Valor | Total | Resultado parcial |
|---:|---:|---:|---|
| 0 | 2 | 2 | `[2]` |
| 1 | 5 | 7 | `[2, 7]` |
| 2 | 1 | 8 | `[2, 7, 8]` |

#### Diferencias consecutivas

```python
def diferencias(datos):
    resultado = []
    for i in range(1, len(datos)):
        resultado.append(datos[i] - datos[i - 1])
    return resultado

print(diferencias([10, 14, 11, 20]))
print(diferencias([10]))
```

**Salida:** `[4, -3, 9]`, `[]`. Para `n` elementos existen `max(0, n-1)` pares consecutivos. Iniciar en 1 evita interpretar el índice -1 como el último elemento al calcular la primera diferencia.

#### Detectar orden no decreciente

```python
def esta_ordenada(datos):
    for i in range(1, len(datos)):
        if datos[i] < datos[i - 1]:
            return False
    return True

print(esta_ordenada([1, 2, 2, 5]))
print(esta_ordenada([1, 5, 2]))
print(esta_ordenada([]))
```

**Salida:** `True`, `False`, `True`. Admitir igualdad entre vecinos conserva la posibilidad de duplicados.

<a id="duplicados"></a>

### 1.11 Duplicados, frecuencias y selección estable

Eliminar duplicados estables consiste en conservar únicamente la primera aparición de cada valor sin alterar su orden relativo. No equivale a ordenar ni a eliminar solo repeticiones consecutivas.

```python
def unicos(datos):
    resultado = []
    for valor in datos:
        if valor not in resultado:
            resultado.append(valor)
    return resultado

print(unicos([3, 1, 3, 2, 1]))
print(unicos([]))
```

**Salida:** `[3, 1, 2]`, `[]`.

| Valor | Ya existe en resultado | Resultado |
|---:|---|---|
| 3 | No | `[3]` |
| 1 | No | `[3, 1]` |
| 3 | Sí | `[3, 1]` |
| 2 | No | `[3, 1, 2]` |
| 1 | Sí | `[3, 1, 2]` |

La búsqueda mediante `in` se realiza sobre el resultado parcial. Si todos los elementos son distintos, el número de comparaciones puede crecer cuadráticamente con la longitud. No se requieren conjuntos ni diccionarios para este algoritmo.

#### Frecuencia de un valor

```python
def frecuencia(datos, objetivo):
    cantidad = 0
    for valor in datos:
        if valor == objetivo:
            cantidad += 1
    return cantidad

print(frecuencia([3, 1, 3, 2, 1], 3))
```

**Salida:** `2`. `datos.count(objetivo)` ofrece el mismo resultado para listas ordinarias de enteros.

#### Valor más frecuente con desempate estable

```python
def mas_frecuente(datos):
    if not datos:
        return None
    mejor = datos[0]
    mayor_frecuencia = 0
    for candidato in datos:
        cantidad = datos.count(candidato)
        if cantidad > mayor_frecuencia:
            mejor = candidato
            mayor_frecuencia = cantidad
    return mejor

print(mas_frecuente([3, 1, 3, 2, 1]))
print(mas_frecuente([]))
```

**Salida:** `3`, `None`. La comparación estricta conserva el primer candidato en caso de empate. El conteo se repite para cada candidato; esta implementación prioriza la claridad y puede requerir un número cuadrático de comparaciones.

<a id="mezcla"></a>

### 1.12 Mezcla de listas ordenadas

Mezclar dos listas ordenadas consiste en producir una lista ordenada que contenga todos sus elementos, incluidos los duplicados. No concatenar y ordenar posteriormente cuando el objetivo sea implementar el algoritmo de mezcla.

**Analogía.** Combinar dos filas de documentos ordenados por fecha permite elegir en cada paso el documento más antiguo de las dos cabeceras. Cuando una fila se agota, copiar los documentos pendientes de la otra.

```python
def mezclar(a, b):
    resultado = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            resultado.append(a[i])
            i += 1
        else:
            resultado.append(b[j])
            j += 1
    while i < len(a):
        resultado.append(a[i])
        i += 1
    while j < len(b):
        resultado.append(b[j])
        j += 1
    return resultado

print(mezclar([1, 4, 7], [2, 4, 8]))
print(mezclar([], [2, 4]))
```

**Salida:** `[1, 2, 4, 4, 7, 8]`, `[2, 4]`. Presuponer listas ordenadas de enteros.

| Paso | i después | j después | Resultado |
|---|---:|---:|---|
| Inicial | 0 | 0 | `[]` |
| Elegir 1 de a | 1 | 0 | `[1]` |
| Elegir 2 de b | 1 | 1 | `[1, 2]` |
| Elegir 4 de a | 2 | 1 | `[1, 2, 4]` |
| Elegir 4 de b | 2 | 2 | `[1, 2, 4, 4]` |
| Elegir 7 de a | 3 | 2 | `[1, 2, 4, 4, 7]` |
| Copiar 8 pendiente | 3 | 3 | `[1, 2, 4, 4, 7, 8]` |

**Invariante:** el resultado contiene exactamente los prefijos consumidos de ambas listas, en orden no decreciente. Cada paso selecciona el menor elemento pendiente. El operador `<=` prioriza la primera lista en caso de igualdad sin descartar la coincidencia de la segunda.

Para longitudes `n` y `m`, se agregan exactamente `n + m` elementos. El algoritmo realiza un trabajo lineal respecto de esa suma y no modifica las entradas. No confundir esta operación con un algoritmo completo de ordenamiento.

<a id="mutacion"></a>

### 1.13 Mutación durante recorridos y comprensiones de listas

Modificar valores en posiciones existentes puede ser correcto cuando el contrato exige actualizar la lista. Cambiar su longitud durante el recorrido puede desplazar elementos y alterar qué posiciones se visitan.

```python
datos = [2, 4, 5]
for valor in datos:
    if valor % 2 == 0:
        datos.remove(valor)
print(datos)
```

**Salida observada:** `[4, 5]`. Este ejemplo es deliberadamente incorrecto como filtro: al eliminar 2, el 4 se desplaza a la posición 0 y el iterador continúa en la posición siguiente.

#### Construir una lista nueva

```python
datos = [2, 4, 5]
resultado = []
for valor in datos:
    if valor % 2 != 0:
        resultado.append(valor)
print(datos, resultado)
```

**Salida:** `[2, 4, 5] [5]`.

#### Actualizar sin cambiar longitud

```python
datos = [-2, 4, -1]
for i in range(len(datos)):
    if datos[i] < 0:
        datos[i] = 0
print(datos)
```

**Salida:** `[0, 4, 0]`. La longitud permanece estable. Los alias observan la modificación; documentar este efecto.

#### Comprensiones de listas

Una comprensión construye una lista nueva mediante una expresión, un recorrido y, opcionalmente, una condición. Utilizar primero ciclos explícitos y comparar posteriormente con esta sintaxis.

```python
datos = [2, -1, 3]
dobles = [valor * 2 for valor in datos]
positivos = [valor for valor in datos if valor > 0]
resultado = [valor * 2 for valor in datos if valor > 0]
print(dobles)
print(positivos)
print(resultado)
```

**Salida:** `[4, -2, 6]`, `[2, 3]`, `[4, 6]`.

| Componente | Significado |
|---|---|
| `valor * 2` | Expresión que genera cada elemento |
| `for valor in datos` | Recorrido de entrada |
| `if valor > 0` | Condición de selección |

Una condición final filtra; una expresión condicional antes del `for` transforma sin eliminar elementos.

```python
print([0 if x < 0 else x * 2 for x in [-2, 0, 3]])
```

**Salida:** `[0, 0, 6]`. Preferir ciclos explícitos cuando existan varias fases, estados acumulados o efectos secundarios. No utilizar comprensiones anidadas en este tema.

<a id="contratos"></a>

### 1.14 Composición, contratos y costo de los patrones

Un contrato de procesamiento especifica el tipo de entrada, la regla aplicada, el tipo de resultado, el comportamiento ante una lista vacía y si la entrada se conserva. Los parámetros opcionales permiten configurar una regla sin duplicar funciones.

```python
def seleccionar(datos, minimo=0):
    resultado = []
    for valor in datos:
        if valor >= minimo:
            resultado.append(valor)
    return resultado


def convertir(datos, factor=1):
    resultado = []
    for valor in datos:
        resultado.append(valor * factor)
    return resultado


def preparar(datos, minimo=0, factor=1):
    seleccion = seleccionar(datos, minimo)
    return convertir(seleccion, factor)

print(preparar([-2, 0, 3, 5], factor=2))
print(preparar([-2, 0, 3, 5], minimo=4))
```

**Salida:** `[0, 6, 10]`, `[5]`. Presuponer valores numéricos compatibles. Cada fase puede comprobarse de manera aislada. La composición crea una lista intermedia; fusionar ambas fases puede reducir almacenamiento, pero no siempre mejora la claridad.

| Patrón | Resultado típico | Trabajo respecto de n | Espacio adicional típico |
|---|---|---|---|
| Búsqueda primera | Índice | Hasta n | Constante |
| Todas las posiciones | Lista | n | Hasta n |
| Filtro | Lista | n | Hasta n |
| Transformación | Lista | n | n |
| Reducción simple | Escalar | n | Constante |
| Duplicados estables con `in` | Lista | Hasta orden cuadrático | Hasta n |
| Mezcla ordenada | Lista | n + m | n + m |

La tabla supone comparaciones y operaciones elementales de costo constante, como ocurre con enteros de tamaño acotado. El costo de comparar cadenas puede depender también de su longitud. No medir complejidad contando únicamente líneas de código.

#### Validación y presentación

```python
def seleccionar_intervalo(datos, minimo, maximo=100):
    if minimo > maximo:
        return None
    resultado = []
    for valor in datos:
        if minimo <= valor <= maximo:
            resultado.append(valor)
    return resultado


def mostrar(datos, minimo, maximo=100):
    resultado = seleccionar_intervalo(datos, minimo, maximo)
    if resultado is None:
        print("Intervalo inválido")
        return
    print(resultado)

mostrar([1, 2], 5)
mostrar([1, 2], 5, 2)
```

**Salida:** `[]` y `Intervalo inválido`. No confundir ausencia de coincidencias con un incumplimiento del contrato. No imprimir dentro de las funciones de cálculo cuando se necesita reutilizar su retorno.

<a id="errores"></a>

### 1.15 Errores frecuentes, pruebas y buenas prácticas

| Error | Causa | Corrección |
|---|---|---|
| Retornar -1 dentro de la primera comparación falsa | La búsqueda no examina las demás posiciones. | Retornar ausencia después del ciclo. |
| Usar -1 directamente como índice | Python accede al último elemento. | Comprobar el indicador de ausencia. |
| Inicializar máximo con 0 | Falla con todos los valores negativos. | Validar vacío e inicializar con un elemento real. |
| Reiniciar contador dentro del ciclo | Se pierde el estado anterior. | Inicializar antes del recorrido. |
| Usar `break` para buscar todas las coincidencias | Se interrumpe el recorrido. | Completar el ciclo. |
| Eliminar elementos durante un for | Cambian las posiciones pendientes. | Construir otra lista. |
| Asignar `resultado = resultado.append(x)` | append retorna None. | Invocar append sin reasignar. |
| Utilizar `if not resultado` como único diagnóstico | Confunde [] con None. | Comprobar `is None` para el error. |
| Ordenar para eliminar duplicados | Cambia el orden original. | Aplicar selección estable. |
| Usar all sin revisar vacío | La verdad vacía puede contradecir la regla de negocio. | Comprobar longitud si se exige al menos un dato. |
| Olvidar los pendientes de una mezcla | Se pierden elementos al agotarse una entrada. | Procesar ambos sufijos restantes. |

#### Comprobaciones funcionales

```python
def positivos(datos):
    resultado = []
    for valor in datos:
        if valor > 0:
            resultado.append(valor)
    return resultado

original = [-1, 2, 2, 0]
resultado = positivos(original)
if resultado == [2, 2] and original == [-1, 2, 2, 0]:
    print("Contenido correcto")
if resultado is not original and positivos([]) == []:
    print("Independencia y vacío correctos")
```

**Salida:** `Contenido correcto` y `Independencia y vacío correctos`.

Comprobar listas vacías, unitarias, coincidencias al inicio y al final, ausencia, duplicados, valores negativos y límites exactos. Para funciones que retornan listas nuevas, comprobar identidad además de igualdad. Modificar el resultado posteriormente para confirmar que la entrada de elementos inmutables permanece intacta. Registrar al menos un caso que permita detectar un error específico de implementación.

<a id="demostracion"></a>

## 2. Demostraciones guiadas

<a id="demo-1"></a>

### 2.1 Seleccionar positivos y calcular su suma

#### Problema y contrato

Seleccionar los enteros estrictamente positivos de una lista, conservar su orden y duplicados, y calcular su suma. Retornar una lista nueva incluso cuando la selección esté vacía. No modificar la entrada. Mostrar los elementos separados por espacios y la suma en otra línea.

| Función | Entrada | Resultado |
|---|---|---|
| `filtrar_positivos` | Lista de enteros | Lista nueva de positivos |
| `sumar` | Lista de enteros | Suma, cero para vacío |
| `mostrar_resultado` | Selección y suma | Presentación en consola |

#### Implementación

**Fuente:** [ejemplos/demo.py](ejemplos/demo.py).

<!-- example: demo.py -->
```python
def filtrar_positivos(datos):
    resultado = []
    for valor in datos:
        if valor > 0:
            resultado.append(valor)
    return resultado


def sumar(datos):
    total = 0
    for valor in datos:
        total += valor
    return total


def mostrar_resultado(datos, total):
    print(*datos)
    print(f"Suma: {total}")


datos = [-2, 5, 0, 8, 5]
resultado = filtrar_positivos(datos)
mostrar_resultado(resultado, sumar(resultado))
```

#### Interpretación

El filtro inicializa una lista independiente y agrega únicamente valores mayores que cero. La reducción recibe la selección, no el original. El acumulador empieza en cero y se actualiza por cada elemento. La función de presentación utiliza `print(*datos)` para mostrar los elementos como argumentos separados; para una lista vacía imprime una línea vacía. Ninguna de las funciones modifica la entrada.

#### Traza del filtro

| Valor | Condición | Selección |
|---:|---|---|
| -2 | Falsa | `[]` |
| 5 | Verdadera | `[5]` |
| 0 | Falsa | `[5]` |
| 8 | Verdadera | `[5, 8]` |
| 5 | Verdadera | `[5, 8, 5]` |

#### Traza de la reducción

| Valor | Total anterior | Total nuevo |
|---:|---:|---:|
| 5 | 0 | 5 |
| 8 | 5 | 13 |
| 5 | 13 | 18 |

#### Salida esperada

```text
5 8 5
Suma: 18
```

#### Casos de comprobación

| Entrada | Selección | Suma |
|---|---|---:|
| `[-2, 5, 0, 8, 5]` | `[5, 8, 5]` | 18 |
| `[]` | `[]` | 0 |
| `[-2, 0]` | `[]` | 0 |
| `[1]` | `[1]` | 1 |
| `[2, 2]` | `[2, 2]` | 4 |

#### Ejecución

Abrir una terminal dentro de `03/3.08-listas-recorridos/python/ejemplos/` y ejecutar `python3 demo.py`. En Windows, utilizar `py demo.py` cuando corresponda. Comprobar la versión instalada antes de ejecutar.

<a id="demo-2"></a>

### 2.2 Analizar consumos registrados

#### Contexto y problema

Un sistema registra consumos enteros diarios en kWh. Los valores negativos y los superiores a un máximo configurable se consideran inválidos. Seleccionar los válidos, identificar los consumos que alcanzan un umbral de alerta, convertir los válidos a Wh y calcular su promedio. Identificar además la primera posición original que contiene un consumo válido en alerta.

#### Requisitos y contratos

- Recibir una lista de enteros y conservarla sin cambios.
- Utilizar un máximo predeterminado de 100 kWh y un umbral de alerta de 80 kWh, ambos inclusivos.
- Rechazar configuraciones que no satisfagan `0 <= umbral <= maximo` mediante un mensaje y retorno anticipado.
- Conservar orden y duplicados en las selecciones.
- Retornar `None` para el promedio sin válidos y `-1` para una búsqueda sin coincidencias.
- Mostrar el detalle de consumos convertidos únicamente cuando se active el parámetro correspondiente.

| Función | Responsabilidad |
|---|---|
| `es_valido(valor, maximo=100)` | Comprobar el dominio |
| `filtrar_validos(datos, maximo=100)` | Construir la selección válida |
| `filtrar_alertas(datos, umbral=80)` | Seleccionar alertas de una lista ya validada |
| `primera_alerta(datos, umbral=80, maximo=100)` | Buscar índice original |
| `convertir_wh(datos)` | Transformar unidades |
| `promedio(datos)` | Reducir a un promedio o None |
| `analizar_consumos(...)` | Validar configuración, coordinar y presentar |

#### Implementación completa

```python
def es_valido(valor, maximo=100):
    return 0 <= valor <= maximo


def filtrar_validos(datos, maximo=100):
    resultado = []
    for valor in datos:
        if es_valido(valor, maximo):
            resultado.append(valor)
    return resultado


def filtrar_alertas(datos, umbral=80):
    resultado = []
    for valor in datos:
        if valor >= umbral:
            resultado.append(valor)
    return resultado


def primera_alerta(datos, umbral=80, maximo=100):
    for i, valor in enumerate(datos):
        if es_valido(valor, maximo) and valor >= umbral:
            return i
    return -1


def convertir_wh(datos):
    resultado = []
    for valor in datos:
        resultado.append(valor * 1000)
    return resultado


def promedio(datos):
    if not datos:
        return None
    total = 0
    for valor in datos:
        total += valor
    return total / len(datos)


def analizar_consumos(datos, umbral=80, maximo=100, detalle=True):
    if not 0 <= umbral <= maximo:
        print("Configuración inválida")
        return

    validos = filtrar_validos(datos, maximo)
    alertas = filtrar_alertas(validos, umbral)
    posicion = primera_alerta(datos, umbral, maximo)
    media = promedio(validos)

    print(f"Válidos: {validos}")
    print(f"Inválidos: {len(datos) - len(validos)}")
    print(f"Alertas: {alertas}")
    if posicion == -1:
        print("Primera alerta: no encontrada")
    else:
        print(f"Primera alerta: posición {posicion}")
    if media is None:
        print("Sin consumos válidos")
    else:
        print(f"Promedio: {media:.2f} kWh")
    if detalle:
        print(f"Consumos en Wh: {convertir_wh(validos)}")


consumos = [20, -5, 80, 101, 100, 80, 0]
analizar_consumos(consumos)
```

#### Explicación de la implementación

**Validación.** La función coordinadora comprueba la configuración antes de realizar cualquier procesamiento. Las funciones auxiliares presuponen límites válidos cuando se invocan directamente. `es_valido` centraliza el criterio de aceptación y se reutiliza en el filtro y la búsqueda.

**Filtrado.** `filtrar_validos` construye una lista nueva. `filtrar_alertas` recibe únicamente los valores ya aceptados; por eso no necesita comprobar de nuevo el máximo. La diferencia entre las longitudes de entrada y selección representa la cantidad de inválidos.

**Búsqueda.** `primera_alerta` recorre la lista original, porque filtrar primero desplazaría las posiciones. La condición compuesta excluye valores inválidos aunque superen el umbral. El retorno anticipado conserva la primera coincidencia.

**Transformación y reducción.** Multiplicar cada consumo por 1000 convierte kWh a Wh. El promedio utiliza la suma de válidos y su cantidad; comprobar vacío evita dividir entre cero. Un promedio de cero es válido y no debe confundirse con `None`.

**Coordinación.** Los parámetros opcionales permiten modificar umbral, máximo y presentación de forma independiente. No se calcula la conversión si `detalle` es falso. Las listas originales permanecen disponibles para otras consultas.

#### Traza de selección

| Índice original | Valor | Válidos acumulados | Alertas acumuladas |
|---:|---:|---|---|
| 0 | 20 | `[20]` | `[]` |
| 1 | -5 | `[20]` | `[]` |
| 2 | 80 | `[20, 80]` | `[80]` |
| 3 | 101 | `[20, 80]` | `[80]` |
| 4 | 100 | `[20, 80, 100]` | `[80, 100]` |
| 5 | 80 | `[20, 80, 100, 80]` | `[80, 100, 80]` |
| 6 | 0 | `[20, 80, 100, 80, 0]` | `[80, 100, 80]` |

La tabla representa el estado lógico de ambos filtros sobre cada prefijo; la implementación ejecuta las dos fases por separado. La búsqueda termina en el índice 2. La suma de válidos es 280 y su cantidad es 5.

#### Salida esperada

```text
Válidos: [20, 80, 100, 80, 0]
Inválidos: 2
Alertas: [80, 100, 80]
Primera alerta: posición 2
Promedio: 56.00 kWh
Consumos en Wh: [20000, 80000, 100000, 80000, 0]
```

#### Invocaciones alternativas

```python
# Ejecutar después de las definiciones de la demostración.
analizar_consumos([20, 80, 100], detalle=False)
analizar_consumos([20, 80, 100], umbral=90)
analizar_consumos([20, 80, 100], umbral=50, maximo=80)
analizar_consumos([], detalle=False)
analizar_consumos([20], umbral=120)
```

| Datos y configuración | Válidos | Alertas | Índice original | Promedio |
|---|---|---|---:|---|
| `[20, 80, 100]`, predeterminada | `[20, 80, 100]` | `[80, 100]` | 1 | 66.67 |
| `[20, 80, 100]`, umbral 90 | `[20, 80, 100]` | `[100]` | 2 | 66.67 |
| `[20, 80, 100]`, umbral 50, máximo 80 | `[20, 80]` | `[80]` | 1 | 50.00 |
| `[]`, predeterminada | `[]` | `[]` | -1 | Sin consumos válidos |
| `[-1, 101]`, predeterminada | `[]` | `[]` | -1 | Sin consumos válidos |
| `[0]`, predeterminada | `[0]` | `[]` | -1 | 0.00 |
| `[101, 80]`, predeterminada | `[80]` | `[80]` | 1 | 80.00 |
| `[20]`, umbral 120 | — | — | — | Configuración inválida |

Guardar el bloque completo como `analisis_consumos.py` y ejecutar `python3 analisis_consumos.py` o `py analisis_consumos.py`. El nombre es una propuesta de archivo local, no una referencia a un archivo existente.

<a id="ejercicios"></a>

## 3. Ejercicios prácticos

Resolver en orden. Implementar las funciones indicadas y comprobar mediante llamadas directas. Presuponer listas de enteros o cadenas según el contrato. No modificar las entradas, salvo indicación explícita. Utilizar ciclos explícitos; no sustituir el patrón solicitado por métodos incorporados que resuelvan directamente el problema. Utilizar `None` para dominios inválidos cuando se indique y mostrar el mensaje desde el código llamador. Registrar una prueba adicional de frontera por ejercicio. Las tablas muestran retornos, no necesariamente el formato de consola.

### 3.01 · Suma explícita

**Enunciado.** Definir `sumar(datos)` para retornar la suma de una lista de enteros. No utilizar `sum()`. Inicializar el acumulador antes del recorrido. Admitir listas vacías y números negativos.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[3, 5, 2]` | 10 |
| `[]` | 0 |
| `[-4, 4]` | 0 |

### 3.02 · Cantidad de negativos

**Enunciado.** Definir `contar_negativos(datos)` para contar valores estrictamente menores que cero. No considerar cero negativo. Retornar un entero no negativo.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[-2, 0, 4, -1]` | 2 |
| `[0, 1]` | 0 |
| `[]` | 0 |

### 3.03 · Máximo sin cero artificial

**Enunciado.** Definir `mayor(datos)` para retornar el mayor entero o `None` si la lista está vacía. No utilizar `max()` ni ordenar. Mostrar `Sin datos` desde el llamador cuando corresponda.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[-8, -2, -5]` | -2 |
| `[7]` | 7 |
| `[]` | `None` |
| `[2, 2]` | 2 |

### 3.04 · Primera posición

**Enunciado.** Definir `buscar_primero(datos, objetivo)` para retornar la primera posición o -1. No utilizar `index()` ni `in` para resolver la búsqueda. Terminar al encontrar la primera coincidencia.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[4, 7, 7], 7` | 1 |
| `[7, 4], 7` | 0 |
| `[4], 7` | -1 |
| `[], 7` | -1 |

### 3.05 · Todas las posiciones

**Enunciado.** Definir `buscar_posiciones(datos, objetivo)` para retornar una lista nueva de índices de coincidencia en orden ascendente. No terminar tras la primera coincidencia.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[4, 1, 4, 4], 4` | `[0, 2, 3]` |
| `[1, 2], 4` | `[]` |
| `[], 4` | `[]` |

### 3.06 · Filtrado de pares

**Enunciado.** Definir `filtrar_pares(datos)` para retornar una lista nueva de enteros pares, incluidos cero y negativos pares. Conservar orden y duplicados.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[3, 2, 4, 2, 5]` | `[2, 4, 2]` |
| `[-2, 0, 3]` | `[-2, 0]` |
| `[1, 3]` | `[]` |

### 3.07 · Transformar por signo

**Enunciado.** Definir `transformar(datos, factor=2)` para sustituir negativos por cero y multiplicar los demás por el factor. Presuponer factor entero no negativo. Conservar longitud y entrada.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[-2, 0, 3]` | `[0, 0, 6]` |
| `[-2, 0, 3], 3` | `[0, 0, 9]` |
| `[2], 0` | `[0]` |

### 3.08 · Filtrado por intervalo

**Enunciado.** Definir `filtrar_intervalo(datos, minimo=0, maximo=100)` para conservar valores dentro del intervalo inclusivo. Retornar `None` si los límites están invertidos.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[-1, 0, 100, 101]` | `[0, 100]` |
| `[1, 2, 3], 2, 2` | `[2]` |
| `[1], 5, 2` | `None` |
| `[], 0, 0` | `[]` |

### 3.09 · Última posición

**Enunciado.** Definir `buscar_ultimo(datos, objetivo)` para buscar desde el final y retornar el índice original de la última coincidencia o -1. No invertir ni copiar la lista.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[4, 7, 4], 4` | 2 |
| `[4, 7], 4` | 0 |
| `[], 4` | -1 |

### 3.10 · Promedio de aceptados

**Enunciado.** Definir `promedio_aceptados(datos, minimo=0)` para calcular el promedio de los valores mayores o iguales al mínimo. Retornar `None` si no existen aceptados. No utilizar una lista auxiliar ni `sum()`.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[-2, 0, 4]` | 2.0 |
| `[0, 0]` | 0.0 |
| `[1, 2], 3` | `None` |
| `[]` | `None` |

### 3.11 · Eliminar duplicados estables

**Enunciado.** Definir `unicos(datos)` para conservar la primera aparición de cada entero. No utilizar conjuntos, diccionarios ni ordenar.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[3, 1, 3, 2, 1]` | `[3, 1, 2]` |
| `[5, 5]` | `[5]` |
| `[]` | `[]` |

### 3.12 · Acumulados parciales

**Enunciado.** Definir `acumulados(datos)` para retornar una lista donde cada posición contenga la suma desde el inicio hasta esa posición inclusive. No recalcular cada prefijo mediante un segundo ciclo.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[2, 5, 1]` | `[2, 7, 8]` |
| `[3, -5, 2]` | `[3, -2, 0]` |
| `[]` | `[]` |

### 3.13 · Diferencias consecutivas

**Enunciado.** Definir `diferencias(datos)` para retornar la diferencia entre cada valor y su anterior. No calcular una diferencia para la primera posición. Admitir vacío y lista unitaria.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[10, 14, 11]` | `[4, -3]` |
| `[4]` | `[]` |
| `[]` | `[]` |

### 3.14 · Validación global de un lote

**Enunciado.** Definir `lote_valido(datos, permitir_vacio=False)` para comprobar que todos los valores estén entre 0 y 100 inclusive. Terminar ante el primer contraejemplo. Aplicar el parámetro opcional únicamente al caso vacío.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[0, 100]` | `True` |
| `[0, 101]` | `False` |
| `[]` | `False` |
| `[], True` | `True` |

### 3.15 · Frecuencia y desempate

**Enunciado.** Definir `frecuencia(datos, objetivo)` mediante un ciclo y `mas_frecuente(datos)` reutilizando la primera. Retornar el valor de mayor frecuencia y conservar la primera aparición en empate. Retornar `None` para vacío. No utilizar `count()`.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[3, 1, 3, 2, 1]` | 3 |
| `[2, 1, 1]` | 1 |
| `[0]` | 0 |
| `[]` | `None` |

### 3.16 · Selección textual configurable

**Enunciado.** Definir `seleccionar_prefijo(datos, prefijo, ignorar_mayusculas=True)` para seleccionar cadenas que comiencen con el prefijo. Preservar escritura original, orden y duplicados. Admitir prefijo vacío como coincidencia universal.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `["Ana", "Luis", "ANA"], "an"` | `["Ana", "ANA"]` |
| `["Ana", "ANA"], "an", False` | `[]` |
| `["a", ""], ""` | `["a", ""]` |

### 3.17 · Importes de listas relacionadas

**Enunciado.** Definir `calcular_importes(cantidades, precios)` para multiplicar valores de posiciones correspondientes. Presuponer enteros no negativos. Retornar `None` si las longitudes difieren; retornar una lista nueva en otro caso.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[2, 3], [5, 4]` | `[10, 12]` |
| `[0], [7]` | `[0]` |
| `[1], []` | `None` |
| `[], []` | `[]` |

### 3.18 · Racha de valores aceptados

**Enunciado.** Definir `racha_maxima(datos, minimo=0)` para retornar la mayor cantidad de elementos consecutivos mayores o iguales al mínimo. Reiniciar la racha actual al encontrar un valor no aceptado. No confundir cantidad total con longitud de racha.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[1, 2, -1, 3, 4, 5]` | 3 |
| `[1, 2, 3], 2` | 2 |
| `[-1, -2]` | 0 |
| `[]` | 0 |

### 3.19 · Mezcla ordenada

**Enunciado.** Definir `mezclar(a, b)` para combinar listas de enteros ordenadas de forma no decreciente. Presuponer el orden como precondición. Conservar duplicados y entradas. No utilizar `sort()` ni `sorted()`; avanzar mediante dos índices y copiar los pendientes.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[1, 4, 7], [2, 4, 8]` | `[1, 2, 4, 4, 7, 8]` |
| `[], [2, 4]` | `[2, 4]` |
| `[1, 2], []` | `[1, 2]` |
| `[4, 4], [4]` | `[4, 4, 4]` |

### 3.20 · Informe de calificaciones

**Enunciado.** Definir `filtrar_validas(datos)`, `seleccionar_aprobadas(datos, minimo=70)` y `promedio(datos)`. Admitir calificaciones enteras entre 0 y 100. La segunda función recibe solo válidas y el promedio retorna `None` para vacío. Implementar `mostrar_informe(datos, minimo=70)` para validar el umbral entre 0 y 100, mostrar válidas, aprobadas y promedio de válidas con dos decimales. Mostrar `Sin calificaciones válidas` si corresponde y `Umbral inválido` para configuración incorrecta. Conservar entradas y duplicados.

**Casos de comprobación**

| Argumentos | Resultado esperado |
|---|---|
| `[60, 70, 101, 90, -1, 70]` | Válidas `[60, 70, 90, 70]`; aprobadas `[70, 90, 70]`; promedio 72.50 |
| `[0]` | Válidas `[0]`; aprobadas `[]`; promedio 0.00 |
| `[-1, 101]` | Válidas `[]`; aprobadas `[]`; Sin calificaciones válidas |
| `[70], 101` | Umbral inválido |

<a id="pc"></a>

## 4. PC3.08 · Práctica de clase: selección y análisis de palabras

### Contexto y enunciado

Un sistema necesita seleccionar cadenas de una lista según su longitud y la presencia de al menos una vocal ASCII. Construir un programa que conserve las palabras seleccionadas exactamente como fueron recibidas, mantenga su orden y duplicados, y calcule la suma de sus longitudes.

Considerar vocal ASCII exclusivamente a `a`, `e`, `i`, `o`, `u` y sus equivalentes ASCII en mayúscula. No considerar vocales acentuadas ni otros caracteres Unicode como equivalentes. Medir la longitud mediante `len()` sin eliminar espacios ni normalizar el texto original. Presuponer que todos los elementos son cadenas; no exigir que contengan únicamente letras.

### Requisitos funcionales y contratos

| Función | Entradas | Resultado y comportamiento |
|---|---|---|
| `contiene_vocal_ascii(palabra)` | Cadena | Retornar `True` si contiene alguna vocal ASCII; `False` en otro caso. |
| `seleccionar_palabras(datos, minimo)` | Lista de cadenas y entero | Retornar lista nueva de palabras de longitud mayor o igual a mínimo y con vocal ASCII. Retornar `None` si mínimo es negativo. |
| `sumar_longitudes(datos)` | Lista de cadenas | Retornar suma de longitudes; cero para lista vacía. |
| `mostrar_resultado(datos, minimo)` | Lista de cadenas y entero | Coordinar selección y suma; mostrar el resultado o mensaje de error. |

### Restricciones de implementación

- Resolver en Python, de acuerdo con el lenguaje de este material.
- Mantener nombres y responsabilidades de las funciones indicadas.
- Implementar la detección de vocales mediante recorrido de caracteres y terminación temprana. Comparar con las diez vocales ASCII explícitas para evitar equivalencias Unicode no previstas.
- Reutilizar el predicado desde la selección. Comprobar la longitud mínima antes de buscar vocales.
- Construir una lista nueva, conservar orden y duplicados y no modificar la entrada.
- Calcular la suma mediante un acumulador explícito, sin `sum()`.
- No utilizar conjuntos, diccionarios, matrices, expresiones regulares ni comprensiones para sustituir los recorridos solicitados.
- Rechazar un mínimo negativo antes de recorrer la lista. Si la selección retorna `None`, mostrar únicamente `Mínimo inválido` y finalizar la función de presentación mediante `return`.
- No confundir una selección vacía con un mínimo inválido. No realizar lecturas ni impresiones dentro de las funciones de cálculo.

### Casos de aceptación

| Datos | Mínimo | Selección | Suma |
|---|---:|---|---:|
| `["SOL", "rhythm", "luz", "a"]` | 3 | `["SOL", "luz"]` | 6 |
| `[]` | 2 | `[]` | 0 |
| `["sol", "sol"]` | 3 | `["sol", "sol"]` | 6 |
| `["sol"]` | -1 | `None` | — |
| `[]` | -1 | `None` | — |
| `["", "a", "b"]` | 0 | `["a"]` | 1 |
| `["Á", "É", "A", "éa"]` | 1 | `["A", "éa"]` | 3 |
| `["rhythm", "123", " "]` | 0 | `[]` | 0 |
| `["sol", "luna"]` | 4 | `["luna"]` | 4 |
| `["sol", "luna"]` | 5 | `[]` | 0 |
| `[" a ", "B2", "E2"]` | 2 | `[" a ", "E2"]` | 5 |
| `["aeiou", "AEIOU", "x"]` | 5 | `["aeiou", "AEIOU"]` | 10 |

Para el primer caso, mostrar:

```text
Seleccionadas: ['SOL', 'luz']
Suma de longitudes: 6
```

Para una selección vacía:

```text
Seleccionadas: []
Suma de longitudes: 0
```

Para un mínimo inválido:

```text
Mínimo inválido
```

### Comprobaciones adicionales

Comprobar el predicado de manera independiente con `""`, `"SOL"`, `"rhythm"`, `"Á"`, `"éa"` y `"U"`. Los resultados esperados son `False`, `True`, `False`, `False`, `True` y `True`, respectivamente. Comprobar `sumar_longitudes([])` y `sumar_longitudes(["a", "sol"])`, cuyos retornos deben ser 0 y 4.

Verificar que la entrada conserve su contenido después de cada llamada, que la selección válida sea un objeto distinto de la entrada y que modificar la selección no altere el original. Repetir llamadas con diferentes mínimos sobre la misma lista y comprobar que no exista estado acumulado entre llamadas.

### Entregables y evidencias

Crear una carpeta personal `PC3.08` separada de las demostraciones. Guardar la implementación en `solucion.py`. Registrar en `evidencias/PC3.08.md` los contratos, la descomposición, una traza de selección, la versión real de Python, los comandos utilizados, las entradas, los resultados esperados y obtenidos y las comprobaciones de conservación e identidad. Incorporar una prueba adicional de frontera y justificar qué error permitiría detectar.

Ejecutar desde la carpeta de trabajo:

```bash
python3 --version
python3 solucion.py
```

En Windows, utilizar `py --version` y `py solucion.py` cuando corresponda. Realizar pruebas mediante llamadas directas con los argumentos de la tabla. No se requiere redirección de archivos porque la práctica no exige lectura interactiva.

### Registro en Git

- Crear un commit funcional, por ejemplo `feat(pc3.08): implementar-regla-principal`.
- Obtener el hash real mediante `git rev-parse HEAD` y anotarlo en la evidencia.
- Revisar el cambio mediante `git show HASH` y comparar avances mediante `git diff HASH_ANTERIOR HASH_ACTUAL` cuando exista un commit anterior. Sustituir los marcadores por hashes reales.
- Conservar evidencias coherentes con la versión entregada.

No se requiere proyecto acumulativo ni rúbrica individual de esta PC.

<a id="esencial"></a>

## Lo esencial

- Elegir el recorrido según se necesite valor, índice o ambos.
- Inicializar el estado antes del ciclo y utilizar invariantes para interpretar los resultados parciales.
- Terminar una búsqueda de primera coincidencia cuando exista evidencia suficiente; recorrer toda la lista para obtener todas las coincidencias.
- Diferenciar filtrado, transformación, reducción y acumulados parciales según su resultado.
- Conservar orden y duplicados cuando el contrato lo exija.
- Diferenciar `[]`, `None`, `-1`, cero y `False` según el significado de cada contrato.
- Evitar modificar la longitud de una lista durante un recorrido de lectura.
- Comprender la verdad vacía de `all()` y el resultado falso de `any()` sobre una colección vacía.
- Utilizar dos índices para mezclar listas ordenadas y procesar los elementos pendientes.
- Preferir ciclos explícitos para aprender los patrones; utilizar comprensiones simples cuando expresen claramente una transformación o selección.
- Comprobar vacío, ausencia, duplicados, fronteras, identidad y conservación de entradas.

<a id="referencias"></a>

## Referencias técnicas

- [Tutorial oficial de Python 3.14](https://docs.python.org/3.14/tutorial/).
- [Python: estructuras de datos](https://docs.python.org/3.14/tutorial/datastructures.html).
- [Python: comprensiones de listas](https://docs.python.org/3.14/tutorial/datastructures.html#list-comprehensions).
- [Python: técnicas de recorrido](https://docs.python.org/3.14/tutorial/datastructures.html#looping-techniques).
- [Python: estructuras de control](https://docs.python.org/3.14/tutorial/controlflow.html).
- [Python: funciones incorporadas](https://docs.python.org/3.14/library/functions.html).
- [Python: tipos de secuencia](https://docs.python.org/3.14/library/stdtypes.html#sequence-types-list-tuple-range).

[Anterior: Vectores y listas](../../3.07-listas/python/material.md) · [Siguiente: Matrices](../../3.09-matrices/python/material.md)
