# Programación

![UPS · Carrera de Computación](../../../assets/logos/ups-computacion.png)

## 3.07 · Vectores y listas · Python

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

Una aplicación que registra cinco calificaciones podría utilizar cinco variables independientes. Sin embargo, cuando la cantidad de calificaciones cambia, esa representación obliga a modificar la estructura del programa. Una colección permite reunir valores relacionados bajo un mismo nombre y acceder a ellos mediante posiciones.

Los vectores y las listas permiten representar secuencias de mediciones, calificaciones, productos o identificadores. En Python, el tipo incorporado `list` proporciona una secuencia ordenada, mutable y de longitud variable. A diferencia de una cadena, una lista permite reemplazar elementos, insertar nuevos valores y eliminar los existentes sin construir necesariamente otro contenedor.

La mutabilidad introduce una responsabilidad adicional: determinar si una operación debe modificar la colección recibida o producir una nueva. Dos variables pueden referirse a la misma lista; una modificación realizada desde una de ellas puede observarse desde la otra. Comprender este comportamiento resulta indispensable para diseñar funciones que preserven sus entradas cuando el contrato lo requiera.

**Prerrequisitos:** variables, tipos de datos, operadores, condiciones, ciclos `for` y `while`, funciones, parámetros obligatorios y opcionales, retornos, contratos, cadenas, indexación y slicing. No se requieren matrices, diccionarios, conjuntos, clases, recursividad ni bibliotecas externas. Implementar validaciones mediante condiciones y retornos anticipados, sin lanzamiento ni manejo de excepciones. El procesamiento sistemático mediante recorridos, búsquedas y acumuladores se profundiza en 3.08.

### Objetivos de aprendizaje

- Diferenciar el concepto de vector unidimensional y el tipo `list` de Python.
- Crear listas y acceder a sus elementos mediante índices y cortes.
- Aplicar operaciones de inserción, reemplazo, consulta y eliminación.
- Distinguir operaciones mutadoras de operaciones que retornan nuevas listas.
- Interpretar referencias, identidad, igualdad y copias superficiales.
- Establecer contratos que definan la conservación o modificación de una colección.
- Comprobar índices, colecciones vacías, duplicados y casos de frontera.

## Índice

- [Descripción general](#descripcion)
- [1. Conceptos y ejemplos](#conceptos)
  - [1.1 Vectores, listas y modelo de secuencia](#concepto-1)
  - [1.2 Creación, longitud y tipos de elementos](#creacion)
  - [1.3 Indexación y acceso seguro](#indices)
  - [1.4 Segmentación mediante slicing](#cortes)
  - [1.5 Mutabilidad y reemplazo](#mutabilidad)
  - [1.6 Agregar, insertar y extender](#concepto-2)
  - [1.7 Eliminar elementos](#eliminar)
  - [1.8 Consultar, buscar y comparar](#consulta)
  - [1.9 Concatenación, repetición y recorridos básicos](#operaciones)
  - [1.10 Referencias, alias, identidad y copia](#concepto-3)
  - [1.11 Ordenamiento, inversión y operaciones sobre listas vacías](#concepto-4)
  - [1.12 Funciones, contratos y parámetros opcionales](#contratos)
  - [1.13 Errores frecuentes y buenas prácticas](#errores)
- [2. Demostraciones guiadas](#demostracion)
  - [2.1 Copiar y ampliar mediciones](#demo-1)
  - [2.2 Gestionar una lista de productos](#demo-2)
- [3. Ejercicios prácticos](#ejercicios)
- [4. PC3.07 · Práctica de clase](#pc)
- [Lo esencial](#esencial)
- [Referencias técnicas](#referencias)

<a id="conceptos"></a>
<a id="concepto-1"></a>

## 1. Conceptos y ejemplos

### 1.1 Vectores, listas y modelo de secuencia

#### Definición y propósito

En programación introductoria, un vector representa una colección unidimensional cuyos elementos se organizan mediante posiciones. En otros lenguajes suele implementarse mediante arreglos de tamaño fijo y elementos de un mismo tipo. Una lista de Python permite representar esa organización, pero no equivale exactamente a un arreglo estático: admite cambios de longitud y contiene referencias a objetos.

Una secuencia conserva el orden, admite posiciones y puede contener valores repetidos. El valor de un elemento no determina su posición. Por ejemplo, en `[20, 8, 20]` el valor 20 aparece en las posiciones 0 y 2.

**Analogía.** Una fila de casilleros numerados permite guardar y consultar objetos. El número del casillero corresponde al índice y el objeto almacenado al valor. En una lista dinámica, insertar un casillero entre otros desplaza las posiciones posteriores; el índice no constituye un identificador permanente del objeto.

| Característica | Arreglo fijo típico | Lista de Python |
|---|---|---|
| Dimensión estudiada | Una | Una |
| Tamaño | Fijo tras su creación | Variable |
| Tipos | Habitualmente homogéneos | Pueden ser diferentes |
| Acceso por índice | Sí | Sí |
| Reemplazo de elementos | Sí | Sí |
| Inserción y eliminación | Requieren gestión adicional | Métodos incorporados |

La comparación describe un arreglo fijo típico, no todas las implementaciones de vectores. Python también dispone de otras estructuras especializadas, cuyo estudio no se requiere en este tema.

```python
notas = [7, 9, 8]
print(notas)
print(notas[0], len(notas))
```

**Salida esperada:**

```text
[7, 9, 8]
7 3
```

La lista contiene tres elementos. El índice cero identifica el primero, cuyo valor es 7. La longitud es 3, no el último índice.

<a id="creacion"></a>

### 1.2 Creación, longitud y tipos de elementos

#### Literales y constructor

Los corchetes delimitan un literal de lista. Las comas separan sus elementos. El constructor `list()` crea una lista vacía o construye una lista a partir de un objeto iterable, como una cadena o un rango.

```python
vacia = []
notas = [8, 9, 10]
nombres = ["Ana", "Luis", "Eva"]
letras = list("UPS")
numeros = list(range(1, 5))
print(vacia)
print(notas)
print(nombres)
print(letras)
print(numeros)
```

**Salida esperada:**

```text
[]
[8, 9, 10]
['Ana', 'Luis', 'Eva']
['U', 'P', 'S']
[1, 2, 3, 4]
```

| Expresión | Resultado | Longitud |
|---|---|---:|
| `[]` | Lista vacía | 0 |
| `[0]` | Lista con un entero | 1 |
| `[""]` | Lista con una cadena vacía | 1 |
| `["UPS"]` | Lista con una cadena | 1 |
| `list("UPS")` | Lista de tres cadenas de longitud uno | 3 |
| `[1, 1, 1]` | Lista con duplicados | 3 |

Una lista vacía no equivale a una lista que contiene cero o una cadena vacía. `len()` cuenta elementos, independientemente del contenido de cada uno.

#### Homogeneidad y contrato

```python
mixta = ["Ana", 20, True]
calificaciones = [8.5, 9.0, 7.5]
print(type(mixta).__name__)
print(type(mixta[1]).__name__)
print(len(calificaciones))
```

**Salida esperada:**

```text
list
int
3
```

Python permite mezclar tipos, pero una colección homogénea simplifica operaciones como comparar, ordenar o calcular. En los ejercicios, utilizar el tipo de elemento indicado en el contrato. Una lista de productos puede contener nombres; una lista de calificaciones puede contener números. No confundir el tipo de la colección con el tipo de sus elementos.

#### Crear una lista desde texto

```python
texto = "Ana,Luis,Eva"
nombres = texto.split(",")
print(nombres)
print(" - ".join(nombres))
```

**Salida esperada:**

```text
['Ana', 'Luis', 'Eva']
Ana - Luis - Eva
```

`split()` retorna una lista de cadenas. No convierte automáticamente fragmentos numéricos en enteros. `join()` exige elementos de tipo cadena. Para mostrar números separados por espacios, utilizar `print(*datos)`; el asterisco en esta llamada distribuye los elementos como argumentos de `print()`. No es necesario utilizar comprensiones ni expresiones generadoras.

<a id="indices"></a>

### 1.3 Indexación y acceso seguro

#### Índices positivos y negativos

Para una lista de longitud `n`, los índices positivos o cero válidos pertenecen a `[0, n-1]`. Los índices negativos válidos pertenecen a `[-n, -1]`. Una lista vacía no posee índices válidos.

| Valor | 10 | 20 | 30 | 40 | 50 |
|---|---:|---:|---:|---:|---:|
| Índice no negativo | 0 | 1 | 2 | 3 | 4 |
| Índice negativo | -5 | -4 | -3 | -2 | -1 |

```python
datos = [10, 20, 30, 40, 50]
print(datos[0])
print(datos[2])
print(datos[-1])
print(datos[-len(datos)])
```

**Salida esperada:**

```text
10
30
50
10
```

La expresión `datos[len(datos)]` está fuera de rango. La última posición no negativa es `len(datos) - 1`. El valor 20 se encuentra en la posición 1; consultar `datos[20]` no busca ese valor.

#### Acceso con contrato de índices no negativos

```python
def consultar(datos, posicion):
    if not 0 <= posicion < len(datos):
        return None
    return datos[posicion]

print(consultar([4, 7, 9], 1))
print(consultar([4, 7, 9], 3))
print(consultar([], 0))
```

**Salida esperada:**

```text
7
None
None
```

El contrato admite listas de enteros y posiciones enteras no negativas. Aunque Python admite índices negativos, esta función los rechaza deliberadamente. `None` no se confunde con un elemento válido porque la lista solo contiene enteros.

#### Acceso configurable

```python
def consultar_extremo(datos, ultimo=False):
    if len(datos) == 0:
        return None
    if ultimo:
        return datos[-1]
    return datos[0]

print(consultar_extremo([5, 8, 2]))
print(consultar_extremo([5, 8, 2], ultimo=True))
print(consultar_extremo([]))
```

**Salida esperada:**

```text
5
2
None
```

El parámetro obligatorio `datos` identifica la colección. El parámetro opcional `ultimo` determina qué extremo consultar. La validación precede a cualquier acceso.

<a id="cortes"></a>

### 1.4 Segmentación mediante slicing

La expresión `datos[inicio:fin:paso]` selecciona elementos de una secuencia y retorna una nueva lista. El extremo final es exclusivo. El paso predeterminado es 1; un paso negativo permite recorrer posiciones en sentido inverso. El paso no puede ser cero.

```python
datos = [10, 20, 30, 40, 50, 60]
print(datos[1:4])
print(datos[:3])
print(datos[3:])
print(datos[::2])
print(datos[::-1])
print(datos[4:100])
print(datos[4:2])
```

**Salida esperada:**

```text
[20, 30, 40]
[10, 20, 30]
[40, 50, 60]
[10, 30, 50]
[60, 50, 40, 30, 20, 10]
[50, 60]
[]
```

| Corte | Posiciones seleccionadas |
|---|---|
| `[1:4]` | 1, 2, 3 |
| `[:3]` | 0, 1, 2 |
| `[3:]` | 3, 4, 5 |
| `[::2]` | 0, 2, 4 |
| `[::-1]` | 5, 4, 3, 2, 1, 0 |

A diferencia del acceso individual, los límites de un corte se ajustan al rango disponible. Un corte puede retornar una lista vacía sin indicar un error. Cuando el contrato exige límites estrictos, comprobarlos antes de aplicar el corte.

```python
def seleccionar(datos, inicio=0, fin=None):
    if fin is None:
        fin = len(datos)
    if not 0 <= inicio <= fin <= len(datos):
        return None
    return datos[inicio:fin]

print(seleccionar([10, 20, 30, 40], 1, 3))
print(seleccionar([10, 20, 30, 40], inicio=2))
print(seleccionar([], 0, 0))
print(seleccionar([10], 0, 2))
```

**Salida esperada:**

```text
[20, 30]
[30, 40]
[]
None
```

Aquí `[]` representa una selección válida sin elementos y `None` un intervalo inválido. El valor predeterminado `None` permite calcular el extremo final a partir de la longitud real en cada llamada.

<a id="mutabilidad"></a>

### 1.5 Mutabilidad y reemplazo

Una lista es mutable: puede cambiar su contenido conservando su identidad. Una cadena es inmutable: no admite asignar directamente un carácter mediante su índice. Reemplazar un elemento de una lista no cambia su longitud.

```python
datos = [5, 6, 7]
datos[1] = 20
print(datos)
print(len(datos))
```

**Salida esperada:**

```text
[5, 20, 7]
3
```

| Estado | Índice 0 | Índice 1 | Índice 2 | Longitud |
|---|---:|---:|---:|---:|
| Inicial | 5 | 6 | 7 | 3 |
| Después de reemplazar | 5 | 20 | 7 | 3 |

La asignación reemplaza la referencia almacenada en la posición 1. No modifica el objeto entero 6; los enteros son inmutables.

#### Reemplazo de un segmento

```python
datos = [1, 2, 3, 4]
datos[1:3] = [8, 9, 10]
print(datos)
```

**Salida esperada:** `[1, 8, 9, 10, 4]`.

La asignación a un corte modifica la lista y puede cambiar su longitud si la cantidad de elementos de reemplazo difiere de la cantidad seleccionada. Distinguir `parte = datos[1:3]`, que crea otra lista, de `datos[1:3] = ...`, que modifica el contenedor original.

<a id="concepto-2"></a>

### 1.6 Agregar, insertar y extender

| Método | Operación | Retorno |
|---|---|---|
| `append(valor)` | Agregar un elemento al final | `None` |
| `insert(indice, valor)` | Insertar antes de una posición | `None` |
| `extend(iterable)` | Agregar individualmente los elementos de otra secuencia | `None` |

```python
datos = [2, 4]
datos.append(6)
print(datos)
datos.insert(1, 3)
print(datos)
datos.extend([8, 10])
print(datos)
```

**Salida esperada:**

```text
[2, 4, 6]
[2, 3, 4, 6]
[2, 3, 4, 6, 8, 10]
```

| Operación | Longitud anterior | Longitud posterior |
|---|---:|---:|
| `append(6)` | 2 | 3 |
| `insert(1, 3)` | 3 | 4 |
| `extend([8, 10])` | 4 | 6 |

`append()` agrega un único objeto. `extend()` agrega cada elemento del iterable recibido. Si se proporciona una cadena, `extend()` agrega sus caracteres individualmente.

```python
a = ["A"]
b = ["A"]
a.append("BC")
b.extend("BC")
print(a)
print(b)
```

**Salida esperada:**

```text
['A', 'BC']
['A', 'B', 'C']
```

Agregar una lista mediante `append()` produciría un elemento que a su vez es una lista. Este tema trabaja con colecciones unidimensionales; utilizar `extend()` cuando se necesite incorporar los elementos por separado.

#### Inserción validada

Python ajusta automáticamente índices extremos en `insert()`: un índice muy grande inserta al final y uno suficientemente negativo al inicio. Un contrato puede exigir una regla más estricta.

```python
def insertar_copia(datos, posicion, valor):
    if not 0 <= posicion <= len(datos):
        return None
    copia = datos.copy()
    copia.insert(posicion, valor)
    return copia

print(insertar_copia([1, 2, 3], 2, 9))
print(insertar_copia([1, 2, 3], 3, 9))
print(insertar_copia([], 0, 9))
print(insertar_copia([1], 2, 9))
```

**Salida esperada:**

```text
[1, 2, 9, 3]
[1, 2, 3, 9]
[9]
None
```

Para insertar, admitir la posición igual a la longitud. Para consultar, reemplazar o eliminar por índice, exigir una posición estrictamente menor que la longitud.

<a id="eliminar"></a>

### 1.7 Eliminar elementos

| Operación | Criterio | Retorno |
|---|---|---|
| `pop()` | Último elemento | Elemento eliminado |
| `pop(indice)` | Posición | Elemento eliminado |
| `remove(valor)` | Primera coincidencia por valor | `None` |
| `del datos[indice]` | Posición | No es una expresión con retorno |
| `del datos[inicio:fin]` | Segmento | No es una expresión con retorno |
| `clear()` | Todos los elementos | `None` |

```python
datos = [5, 6, 7, 6]
eliminado = datos.pop(1)
print(eliminado, datos)
datos.remove(6)
print(datos)
del datos[0]
print(datos)
datos.clear()
print(datos)
```

**Salida esperada:**

```text
6 [5, 7, 6]
[5, 7]
[7]
[]
```

Después de eliminar un elemento, las posiciones posteriores se desplazan una unidad hacia el inicio. `remove()` elimina únicamente la primera coincidencia, incluso si existen duplicados. `pop()` es un método mutador que, a diferencia de `append()`, retorna un dato útil.

#### Eliminar por valor de forma segura

```python
def quitar_primero(datos, valor):
    if valor not in datos:
        return False
    datos.remove(valor)
    return True

numeros = [2, 4, 2, 8]
print(quitar_primero(numeros, 2), numeros)
print(quitar_primero(numeros, 9), numeros)
```

**Salida esperada:**

```text
True [4, 2, 8]
False [4, 2, 8]
```

La función modifica intencionalmente la lista recibida cuando encuentra el valor. El retorno booleano indica si realizó la eliminación. Comprobar pertenencia antes de invocar `remove()` y comprobar longitud e índice antes de invocar `pop()`.

#### Eliminar por posición y conservar el original

```python
def eliminar_copia(datos, posicion):
    if not 0 <= posicion < len(datos):
        return None
    copia = datos.copy()
    copia.pop(posicion)
    return copia

print(eliminar_copia([5, 6, 7], 1))
print(eliminar_copia([5], 0))
print(eliminar_copia([], 0))
```

**Salida esperada:**

```text
[5, 7]
[]
None
```

La lista vacía es un resultado válido cuando se elimina el único elemento. No utilizar `if not resultado` para distinguirla de `None`.

<a id="consulta"></a>

### 1.8 Consultar, buscar y comparar

#### Pertenencia, frecuencia y posición

```python
datos = [4, 8, 4, 2]
print(4 in datos)
print(9 not in datos)
print(datos.count(4))
print(datos.index(4))
print(datos.index(4, 1))
```

**Salida esperada:**

```text
True
True
2
0
2
```

| Operación | Resultado | Si el valor no existe |
|---|---|---|
| `valor in datos` | Booleano | `False` |
| `datos.count(valor)` | Cantidad de coincidencias | 0 |
| `datos.index(valor)` | Índice de la primera coincidencia | Produce un error de ejecución |

`index(valor, inicio, fin)` permite limitar la búsqueda a un intervalo con extremo final exclusivo. A diferencia de `str.find()`, las listas no poseen un método `find()` que retorne -1 cuando el valor está ausente.

```python
def buscar_posicion(datos, valor):
    if valor not in datos:
        return None
    return datos.index(valor)

print(buscar_posicion([4, 8, 4], 4))
print(buscar_posicion([4, 8, 4], 9))
```

**Salida esperada:**

```text
0
None
```

El índice 0 es válido. Comprobar `is None` para detectar ausencia. Esta implementación puede recorrer la colección dos veces; el tema 3.08 profundiza en búsquedas mediante un solo recorrido.

#### Igualdad y orden

```python
print([1, 2, 3] == [1, 2, 3])
print([1, 2, 3] == [3, 2, 1])
print([1, 2] == [1, 2, 2])
print([1, 5] < [2, 0])
print([1, 2] < [1, 2, 0])
```

**Salida esperada:**

```text
True
False
False
True
True
```

La igualdad compara elementos correspondientes y longitud. El orden lexicográfico compara los primeros elementos diferentes; si una lista es prefijo de otra, la más corta precede a la más larga. Presuponer elementos comparables para las operaciones de orden. Comparar listas no equivale a comparar sus sumas ni sus conjuntos de valores.

<a id="operaciones"></a>

### 1.9 Concatenación, repetición y recorridos básicos

```python
a = [1, 2]
b = [3, 4]
c = a + b
print(c)
print(a)
print([0] * 4)
print([1, 2] * 2)
```

**Salida esperada:**

```text
[1, 2, 3, 4]
[1, 2]
[0, 0, 0, 0]
[1, 2, 1, 2]
```

La concatenación `+` crea una nueva lista y conserva las entradas. La repetición `*` repite las referencias a los elementos; no multiplica cada valor. Con enteros y cadenas inmutables, resulta apropiada para inicializar una colección de valores repetidos. No interpretar la repetición como una copia profunda de objetos mutables.

```python
a = [1, 2]
alias = a
a = a + [3]
print(a, alias)
a = alias
a += [4]
print(a, alias)
```

**Salida esperada:**

```text
[1, 2, 3] [1, 2]
[1, 2, 4] [1, 2, 4]
```

Para listas, `+=` extiende el objeto existente, mientras que `a = a + ...` crea otro contenedor y reasigna el nombre. Esta diferencia es observable cuando existen alias.

#### Recorrido por valores y por posiciones

```python
datos = [18, 21, 19]
for valor in datos:
    print(valor)
for i in range(len(datos)):
    print(f"Posición {i}: {datos[i]}")
```

**Salida esperada:**

```text
18
21
19
Posición 0: 18
Posición 1: 21
Posición 2: 19
```

Utilizar el recorrido directo cuando solo se necesite el valor. Utilizar índices cuando la posición forme parte de la operación. No insertar ni eliminar elementos de la misma lista durante estos recorridos: los desplazamientos pueden omitir elementos o invalidar posiciones. El diseño de algoritmos de recorrido se desarrolla en el tema siguiente.

<a id="concepto-3"></a>

### 1.10 Referencias, alias, identidad y copia

#### Asignación y alias

Una variable de Python es un nombre enlazado a un objeto. Asignar una lista a otro nombre no crea una copia automática. Ambos nombres pueden identificar el mismo contenedor.

```python
original = [2, 4]
alias = original
alias.append(6)
print(original)
print(alias)
print(original is alias)
```

**Salida esperada:**

```text
[2, 4, 6]
[2, 4, 6]
True
```

Representación conceptual:

```text
original ──┐
           ├──► [2, 4, 6]
alias ─────┘
```

La operación `append()` modifica el objeto compartido. Reasignar `alias = [9]` separaría el nombre del objeto anterior, sin modificar la lista identificada por `original`.

#### Copia superficial

```python
original = [2, 4]
copia = original.copy()
copia[0] = 9
print(original, copia)
print(original is copia)
print(original == copia)
```

**Salida esperada:**

```text
[2, 4] [9, 4]
False
False
```

```text
original ──► [2, 4]
copia ─────► [9, 4]
```

| Expresión | ¿Crea otro contenedor? | ¿Conserva inicialmente los valores? |
|---|---|---|
| `b = a` | No | Sí |
| `b = a.copy()` | Sí | Sí |
| `b = a[:]` | Sí | Sí |
| `b = list(a)` | Sí | Sí |

Las tres formas de copia son superficiales: crean un contenedor nuevo, pero conservan referencias a los elementos originales. Para listas de enteros, reales, booleanos o cadenas, esto permite reemplazar, agregar o eliminar elementos sin alterar el contenedor original. Si los elementos fueran listas u otros objetos mutables, podrían seguir compartidos. El tratamiento de estructuras anidadas corresponde a temas posteriores.

#### Igualdad frente a identidad

```python
a = [1, 2]
b = a.copy()
c = a
print(a == b, a is b)
print(a == c, a is c)
b.append(3)
print(a == b, a is b)
```

**Salida esperada:**

```text
True False
True True
False False
```

`==` compara valores; `is` comprueba identidad. Dos listas diferentes pueden contener los mismos elementos. No utilizar `is` para comprobar igualdad de contenido.

#### Vaciar frente a reasignar

```python
a = [1, 2]
b = a
a.clear()
print(a, b)
a = [3, 4]
print(a, b)
```

**Salida esperada:**

```text
[] []
[3, 4] []
```

`clear()` modifica el objeto compartido. Una asignación posterior enlaza únicamente el nombre `a` a otra lista.

<a id="concepto-4"></a>

### 1.11 Ordenamiento, inversión y operaciones sobre listas vacías

#### Ordenar conservando o modificando la entrada

```python
datos = [9, 2, 5]
ordenados = sorted(datos)
print(ordenados)
print(datos)
retorno = datos.sort(reverse=True)
print(datos)
print(retorno)
```

**Salida esperada:**

```text
[2, 5, 9]
[9, 2, 5]
[9, 5, 2]
None
```

| Operación | ¿Modifica la lista? | Retorno |
|---|---|---|
| `sorted(datos)` | No | Lista nueva ordenada |
| `datos.sort()` | Sí | `None` |
| `datos.reverse()` | Sí | `None` |
| `datos[::-1]` | No | Lista nueva invertida |

El parámetro opcional `reverse=True` solicita orden descendente en `sorted()` y `sort()`. Invertir no equivale a ordenar de forma descendente: la inversión cambia el sentido del orden existente sin comparar valores.

```python
datos = [3, 1, 2]
print(datos[::-1])
print(sorted(datos, reverse=True))
datos.reverse()
print(datos)
```

**Salida esperada:**

```text
[2, 1, 3]
[3, 2, 1]
[2, 1, 3]
```

Ordenar puede destruir la correspondencia entre posiciones y orden de llegada. Definir si esa correspondencia debe conservarse. No mezclar tipos que carezcan de una relación de orden compatible.

#### Operaciones incorporadas y casos vacíos

```python
datos = [8, 2, 5]
print(len(datos), sum(datos), min(datos), max(datos))
print(len([]), sum([]))
print(min([], default=None), max([], default=None))
print(sorted([]))
```

**Salida esperada:**

```text
3 15 2 8
0 0
None None
[]
```

| Operación | Resultado para lista vacía |
|---|---|
| `len(datos)` | 0 |
| `sum(datos)` | 0 |
| `min(datos, default=None)` | `None` |
| `max(datos, default=None)` | `None` |
| `sorted(datos)` | `[]` |
| `datos[0]` o `datos.pop()` | Acceso inválido |

`sum()` presupone elementos numéricos compatibles. `min()` y `max()` sin valor predeterminado requieren al menos un elemento. No confundir suma cero con ausencia de datos. El promedio de una colección vacía no está definido en este material.

```python
def promedio(datos):
    if len(datos) == 0:
        return None
    return sum(datos) / len(datos)

print(promedio([0, 0]))
print(promedio([]))
```

**Salida esperada:**

```text
0.0
None
```

Las funciones incorporadas ilustran operaciones disponibles; su implementación mediante acumuladores se profundiza en 3.08.

<a id="contratos"></a>

### 1.12 Funciones, contratos y parámetros opcionales

Recibir una lista como argumento no crea automáticamente otra lista. El parámetro local se enlaza al objeto suministrado. Una función puede modificarlo, consultarlo o crear una copia según su contrato.

```python
def agregar_en_sitio(datos, valor):
    datos.append(valor)


def agregar_copia(datos, valor):
    copia = datos.copy()
    copia.append(valor)
    return copia

original = [1, 2]
nueva = agregar_copia(original, 3)
print(original, nueva)
retorno = agregar_en_sitio(original, 4)
print(original, retorno)
```

**Salida esperada:**

```text
[1, 2] [1, 2, 3]
[1, 2, 4] None
```

| Elemento del contrato | `agregar_en_sitio` | `agregar_copia` |
|---|---|---|
| Entrada | Lista y valor | Lista y valor |
| Efecto | Modificar la entrada | Conservar la entrada |
| Retorno | `None` | Lista nueva |
| Longitud resultante | Longitud inicial + 1 | Longitud inicial + 1 |

#### Parámetros obligatorios y opcionales

```python
def preparar(datos, ordenar=False, descendente=False, invertir=False):
    resultado = datos.copy()
    if ordenar:
        resultado.sort(reverse=descendente)
    if invertir:
        resultado.reverse()
    return resultado

numeros = [8, 2, 5]
print(preparar(numeros))
print(preparar(numeros, ordenar=True))
print(preparar(numeros, ordenar=True, descendente=True))
print(preparar(numeros, invertir=True))
print(numeros)
```

**Salida esperada:**

```text
[8, 2, 5]
[2, 5, 8]
[8, 5, 2]
[5, 2, 8]
[8, 2, 5]
```

El parámetro `datos` es obligatorio. Los demás configuran el procesamiento. `descendente` solo tiene efecto cuando `ordenar` es verdadero. Si ambas operaciones se activan, primero se ordena y luego se invierte. Cada llamada retorna una lista nueva, incluso si no se activa ninguna transformación.

#### Evitar listas mutables como valores predeterminados

Los valores predeterminados se evalúan cuando se ejecuta la definición de la función. Utilizar una lista mutable como valor predeterminado puede compartir el mismo objeto entre llamadas.

```python
def registrar_incorrecto(valor, datos=[]):
    datos.append(valor)
    return datos

print(registrar_incorrecto(10))
print(registrar_incorrecto(20))
```

**Salida observada:**

```text
[10]
[10, 20]
```

Si se esperaba una lista independiente por llamada, el comportamiento es incorrecto. Utilizar `None` como valor predeterminado y crear una lista dentro de la función.

```python
def registrar(valor, datos=None):
    if datos is None:
        datos = []
    datos.append(valor)
    return datos

print(registrar(10))
print(registrar(20))
existente = [5]
print(registrar(30, existente))
print(existente)
```

**Salida esperada:**

```text
[10]
[20]
[5, 30]
[5, 30]
```

El contrato establece que una lista proporcionada explícitamente se modifica. Si no se proporciona, se crea otra. No utilizar `if not datos` en lugar de `if datos is None`: una lista vacía proporcionada explícitamente también es una entrada válida.

#### Validación y separación de responsabilidades

```python
def incrementar_copia(datos, posicion, incremento=1):
    if not 0 <= posicion < len(datos):
        return None
    resultado = datos.copy()
    resultado[posicion] += incremento
    return resultado


def mostrar_incremento(datos, posicion, incremento):
    resultado = incrementar_copia(datos, posicion, incremento)
    if resultado is None:
        print("Índice inválido")
        return
    print("Original:", datos)
    print("Resultado:", resultado)

mostrar_incremento([3, 6, 9], 1, 6)
mostrar_incremento([], 0, 6)
```

**Salida esperada:**

```text
Original: [3, 6, 9]
Resultado: [3, 12, 9]
Índice inválido
```

La función de cálculo retorna una lista o `None`; la función de presentación interpreta el resultado. El ejemplo ilustra el patrón de validación y copia. En la práctica de clase, diseñar y comprobar el contrato completo de forma independiente.

#### Comprobación de contratos

| Caso | Qué comprobar |
|---|---|
| Lista con varios elementos | Valores, orden y longitud resultante |
| Lista vacía | Ausencia de accesos inválidos |
| Lista unitaria | Coincidencia entre primer y último índice |
| Índice igual a la longitud | Rechazo en reemplazo; aceptación en inserción |
| Valores duplicados | Criterio de primera coincidencia o conservación |
| Resultado idéntico en contenido | Independencia del contenedor mediante `is` |
| Llamadas repetidas | Ausencia de modificaciones no previstas |

<a id="errores"></a>

### 1.13 Errores frecuentes y buenas prácticas

| Error | Causa | Corrección |
|---|---|---|
| Consultar `datos[len(datos)]` | Índice fuera de rango | Validar y utilizar `len(datos)-1` para el último índice no negativo |
| Consultar `datos[0]` sin validar | La lista puede estar vacía | Comprobar longitud antes de acceder |
| `datos = datos.append(5)` | `append()` retorna `None` | Invocar el método sin reasignar |
| `datos = datos.sort()` | `sort()` retorna `None` | Ordenar en sitio o utilizar `sorted()` |
| Confundir `remove(2)` y `pop(2)` | Valor frente a posición | Seleccionar el método según el contrato |
| Eliminar un valor ausente | `remove()` requiere coincidencia | Comprobar `valor in datos` |
| Buscar con `index()` sin comprobar | El valor puede no existir | Validar pertenencia |
| `copia = original` | Se crea un alias | Utilizar `copy()` o slicing |
| Comparar contenido mediante `is` | Identidad frente a igualdad | Utilizar `==` |
| `if not resultado` para detectar fallo | `[]` también se evalúa como falso | Comprobar `resultado is None` |
| Confundir `append()` y `extend()` | Un objeto frente a sus elementos | Seleccionar según el resultado requerido |
| Modificar longitud durante un recorrido | Desplazamiento de índices | Separar el recorrido de las modificaciones |
| Usar `datos=[]` como parámetro opcional mutable | Se comparte el valor predeterminado | Utilizar `None` y crear la lista en cada llamada |
| Ordenar cuando importa la posición original | Se altera el orden de llegada | Utilizar una copia ordenada |

#### Resumen de costos operativos

En CPython, una lista se implementa como un arreglo dinámico de referencias. Consultar un índice o reemplazar un elemento requiere tiempo constante respecto a la longitud. Agregar al final tiene costo constante amortizado: algunas ampliaciones requieren reservar más espacio y copiar referencias. Insertar o eliminar cerca del inicio puede desplazar muchos elementos. Buscar por valor, copiar una lista completa o contar coincidencias requiere examinar o copiar una cantidad de elementos proporcional a la longitud. Esta descripción orienta la elección de operaciones; el análisis formal de complejidad corresponde a contenidos posteriores.

Utilizar nombres descriptivos, mantener listas homogéneas según el problema, especificar efectos secundarios y comprobar fronteras antes de aplicar operaciones. No introducir estructuras adicionales cuando una lista unidimensional sea suficiente.


<a id="demostracion"></a>

## 2. Demostraciones guiadas

<a id="demo-1"></a>

### 2.1 Copiar y ampliar mediciones

#### Problema y contrato

Copiar las mediciones `[18, 21, 19]`, agregar 22 únicamente a la copia y mostrar ambas colecciones. Conservar el orden, los duplicados y el contenido original. Retornar un contenedor nuevo incluso cuando la lista de entrada esté vacía. Presuponer mediciones enteras.

#### Análisis y descomposición

| Función | Entrada | Resultado o efecto |
|---|---|---|
| `ampliar_mediciones` | Lista y medición | Lista nueva con un elemento adicional |
| `mostrar_mediciones` | Etiqueta y lista | Mostrar los elementos separados por espacios |

#### Implementación

**Fuente:** [ejemplos/demo.py](ejemplos/demo.py).

<!-- example: demo.py -->
```python
def ampliar_mediciones(mediciones, nueva):
    copia = mediciones.copy()
    copia.append(nueva)
    return copia


def mostrar_mediciones(etiqueta, datos):
    print(etiqueta + ":", *datos)


mediciones = [18, 21, 19]
copia = ampliar_mediciones(mediciones, 22)
mostrar_mediciones("Original", mediciones)
mostrar_mediciones("Copia", copia)
```

#### Salida esperada

```text
Original: 18 21 19
Copia: 18 21 19 22
```

#### Traza de ejecución

| Paso | Original | Copia | Identidad |
|---|---|---|---|
| Crear lista | `[18, 21, 19]` | — | Un contenedor |
| Ejecutar `copy()` | `[18, 21, 19]` | `[18, 21, 19]` | Dos contenedores |
| Ejecutar `append(22)` | `[18, 21, 19]` | `[18, 21, 19, 22]` | Dos contenedores |
| Retornar y mostrar | `[18, 21, 19]` | `[18, 21, 19, 22]` | Sin modificaciones adicionales |

La función de cálculo no imprime. La copia se crea antes de agregar el nuevo valor; invertir ese orden modificaría el original. La presentación utiliza el desempaquetado de argumentos de `print()` para separar los valores mediante espacios, sin convertirlos manualmente a cadenas.

#### Casos de comprobación

| Entrada | Nueva medición | Retorno | Original después de llamar |
|---|---:|---|---|
| `[18, 21, 19]` | 22 | `[18, 21, 19, 22]` | `[18, 21, 19]` |
| `[]` | 10 | `[10]` | `[]` |
| `[5]` | 5 | `[5, 5]` | `[5]` |
| `[0, -1]` | 0 | `[0, -1, 0]` | `[0, -1]` |

Comprobar además que `copia is mediciones` sea `False`.

#### Ejecución

Abrir una terminal dentro de `03/3.07-listas/python/ejemplos/` y ejecutar:

```bash
python3 --version
python3 demo.py
```

En Windows, utilizar `py --version` y `py demo.py` cuando corresponda a la instalación disponible.

<a id="demo-2"></a>

### 2.2 Gestionar una lista de productos

#### Contexto y problema

Una aplicación mantiene una lista ordenada por llegada de nombres de productos. Permitir agregar productos al final o en una posición específica, retirar la primera coincidencia de un producto y generar una vista de consulta ordenada sin modificar la lista de trabajo. Mantener una copia inicial para comparar el estado anterior con el actual.

#### Requisitos y contratos

- Recibir una lista de cadenas no vacías como estado inicial.
- Normalizar los nuevos nombres eliminando espacios externos y convirtiendo a minúsculas. Presuponer que los nombres iniciales ya están normalizados.
- Admitir duplicados. Retirar únicamente la primera coincidencia.
- Admitir posiciones enteras entre cero y la longitud inclusive para insertar. Utilizar `None` como posición opcional para agregar al final.
- Retornar `False` sin modificar la lista cuando un nombre esté vacío, la posición sea inválida o el producto que se desea retirar no exista.
- Retornar una lista nueva para la vista de consulta, con ordenamiento opcional y posibilidad de orden descendente.
- Separar normalización, operaciones mutadoras, consulta y presentación.

| Función | Entrada | Retorno y efecto |
|---|---|---|
| `normalizar_nombre` | Cadena | Cadena normalizada |
| `agregar_producto` | Lista, nombre, posición opcional | Booleano; modificar solo si es válido |
| `retirar_producto` | Lista, nombre | Booleano; eliminar primera coincidencia si existe |
| `generar_vista` | Lista y dos booleanos opcionales | Lista nueva; conservar entrada |
| `mostrar_lista` | Etiqueta y lista | Mostrar estado; retornar `None` |

#### Implementación completa

```python
def normalizar_nombre(nombre):
    return nombre.strip().lower()


def agregar_producto(productos, nombre, posicion=None):
    nombre = normalizar_nombre(nombre)
    if nombre == "":
        return False
    if posicion is None:
        productos.append(nombre)
        return True
    if not 0 <= posicion <= len(productos):
        return False
    productos.insert(posicion, nombre)
    return True


def retirar_producto(productos, nombre):
    nombre = normalizar_nombre(nombre)
    if nombre not in productos:
        return False
    productos.remove(nombre)
    return True


def generar_vista(productos, ordenar=False, descendente=False):
    vista = productos.copy()
    if ordenar:
        vista.sort(reverse=descendente)
    return vista


def mostrar_lista(etiqueta, productos):
    print(f"{etiqueta}: {len(productos)} productos")
    if len(productos) == 0:
        print("Sin productos")
        return
    print(" | ".join(productos))


productos = ["teclado", "mouse", "mouse"]
inicial = productos.copy()

if not agregar_producto(productos, " Monitor "):
    print("No se pudo agregar")
if not agregar_producto(productos, "Cable", posicion=1):
    print("No se pudo agregar")
if not retirar_producto(productos, "MOUSE"):
    print("Producto no encontrado")
if not agregar_producto(productos, "adaptador", posicion=10):
    print("No se pudo agregar")
if not retirar_producto(productos, "impresora"):
    print("Producto no encontrado")

vista = generar_vista(productos, ordenar=True)
mostrar_lista("Inicial", inicial)
mostrar_lista("Actual", productos)
mostrar_lista("Vista ordenada", vista)
```

#### Salida esperada

```text
No se pudo agregar
Producto no encontrado
Inicial: 3 productos
teclado | mouse | mouse
Actual: 4 productos
teclado | cable | mouse | monitor
Vista ordenada: 4 productos
cable | monitor | mouse | teclado
```

#### Traza de las modificaciones

| Operación | Retorno | Estado de productos |
|---|---|---|
| Inicialización | — | `["teclado", "mouse", "mouse"]` |
| Agregar monitor | `True` | `["teclado", "mouse", "mouse", "monitor"]` |
| Insertar cable en 1 | `True` | `["teclado", "cable", "mouse", "mouse", "monitor"]` |
| Retirar mouse | `True` | `["teclado", "cable", "mouse", "monitor"]` |
| Insertar adaptador en 10 | `False` | Sin cambios |
| Retirar impresora | `False` | Sin cambios |
| Generar vista ordenada | Lista nueva | Sin cambios |

#### Interpretación

**Normalización.** La función retorna una nueva cadena; no altera el argumento original. Aplicar la misma regla al agregar y retirar evita diferencias por espacios externos o mayúsculas.

**Mutación controlada.** `agregar_producto` y `retirar_producto` modifican el objeto recibido de manera intencional. El retorno booleano comunica el éxito, no la lista. Las validaciones se realizan antes de modificar el contenedor.

**Posición opcional.** `None` indica que no se proporcionó una posición concreta. El índice 0 no equivale a omitir el argumento. La condición de inserción admite `len(productos)` como posición final.

**Conservación.** `inicial` y `vista` son contenedores independientes. La primera conserva el estado inicial; la segunda permite consultar los productos en otro orden sin modificar el orden de llegada.

**Presentación.** `join()` reúne cadenas con un separador. La lista vacía se trata como estado válido y se muestra un mensaje específico.

#### Casos de comprobación

Ejecutar cada fila con una lista nueva, sin acumular cambios entre casos.

| Operación | Entrada inicial | Retorno esperado | Estado final de entrada |
|---|---|---|---|
| Agregar `" A "` | `[]` | `True` | `["a"]` |
| Insertar `"b"` en 0 | `["a"]` | `True` | `["b", "a"]` |
| Insertar `"b"` en 1 | `["a"]` | `True` | `["a", "b"]` |
| Insertar `"b"` en -1 | `["a"]` | `False` | `["a"]` |
| Agregar `"  "` | `["a"]` | `False` | `["a"]` |
| Retirar `"A"` | `["a", "a"]` | `True` | `["a"]` |
| Retirar `"a"` | `[]` | `False` | `[]` |
| Vista descendente ordenada | `["a", "c", "b"]` | `["c", "b", "a"]` | `["a", "c", "b"]` |
| Vista sin ordenar | `[]` | `[]` | `[]` |

#### Ejecución

Guardar el bloque completo en `gestion_productos.py` y ejecutar `python3 gestion_productos.py` o `py gestion_productos.py` en Windows. El nombre del archivo es una propuesta para esta demostración, no una referencia a un archivo externo existente.

<a id="ejercicios"></a>

## 3. Ejercicios prácticos

Resolver los ejercicios en orden. Implementar las funciones indicadas y comprobarlas mediante llamadas directas. Presuponer los tipos especificados y listas unidimensionales de elementos inmutables. Cuando una función de cálculo rechace un índice, intervalo o dominio, retornar `None`, salvo que se establezca otro indicador. Mostrar los mensajes desde el código llamador. No utilizar manejo de excepciones, matrices, diccionarios, conjuntos ni comprensiones de listas. Conservar el original cuando el enunciado lo exija y comprobar tanto la igualdad de contenido como la independencia del contenedor. Registrar al menos una comprobación adicional por ejercicio.

### 3.01 · Consulta inicial

**Enunciado.** Definir `mostrar_consulta(datos)` para mostrar la longitud y el primer elemento de una lista de enteros, separados por un espacio. Si está vacía, mostrar `Sin datos`. No modificar la entrada.

| Entrada | Salida esperada |
|---|---|
| `[4, 7, 9]` | `3 4` |
| `[0]` | `1 0` |
| `[]` | Sin datos |

### 3.02 · Agregar al final

**Enunciado.** Definir `agregar(datos, valor)` para agregar un entero al final de la lista recibida. Modificar el original y retornar `None`. Mostrar el estado final desde el código llamador.

| Lista inicial | Valor | Estado final |
|---|---:|---|
| `[2, 4]` | 8 | `[2, 4, 8]` |
| `[]` | 0 | `[0]` |
| `[3]` | 3 | `[3, 3]` |

### 3.03 · Reemplazo por posición

**Enunciado.** Definir `reemplazar(datos, posicion, valor)` para modificar un elemento de la lista original. Admitir únicamente índices no negativos menores que la longitud. Retornar `True` si se realizó el reemplazo y `False` si el índice es inválido. Conservar la longitud.

| Lista inicial | Posición | Valor | Retorno | Estado final |
|---|---:|---:|---|---|
| `[5, 6, 7]` | 1 | 20 | `True` | `[5, 20, 7]` |
| `[5]` | 0 | 5 | `True` | `[5]` |
| `[5]` | -1 | 2 | `False` | `[5]` |
| `[]` | 0 | 2 | `False` | `[]` |

### 3.04 · Eliminar por posición

**Enunciado.** Definir `extraer(datos, posicion)` para eliminar y retornar el entero ubicado en un índice no negativo válido. Retornar `None` si el índice es inválido, sin modificar la lista. Mostrar el elemento eliminado y la lista final desde el código llamador.

| Lista inicial | Posición | Retorno | Estado final |
|---|---:|---|---|
| `[5, 6, 7]` | 1 | 6 | `[5, 7]` |
| `[0]` | 0 | 0 | `[]` |
| `[1, 2]` | 2 | `None` | `[1, 2]` |
| `[]` | 0 | `None` | `[]` |

### 3.05 · Copia independiente

**Enunciado.** Definir `ampliar(datos, valor)` para retornar una lista nueva con el valor agregado al final. Conservar la entrada, incluidos orden y duplicados. Comprobar que el resultado no sea el mismo objeto que la entrada.

| Entrada | Valor | Retorno |
|---|---:|---|
| `[1, 2]` | 3 | `[1, 2, 3]` |
| `[]` | 4 | `[4]` |
| `[2, 2]` | 2 | `[2, 2, 2]` |

### 3.06 · Selección de rango

**Enunciado.** Definir `segmento(datos, inicio, fin)` para retornar un corte con extremo final inclusivo. Exigir `0 <= inicio <= fin < len(datos)`. Retornar `None` para intervalos inválidos. No modificar la entrada.

| Entrada | Inicio | Fin | Retorno |
|---|---:|---:|---|
| `[10, 20, 30, 40, 50]` | 1 | 3 | `[20, 30, 40]` |
| `[10, 20]` | 1 | 1 | `[20]` |
| `[10, 20]` | 0 | 2 | `None` |
| `[]` | 0 | 0 | `None` |

### 3.07 · Orden conservado

**Enunciado.** Definir `ordenar_copia(datos, descendente=False)` para retornar una lista nueva ordenada en sentido ascendente por defecto o descendente cuando se solicite. Conservar el orden original y los duplicados.

| Llamada | Retorno |
|---|---|
| `ordenar_copia([8, 2, 5])` | `[2, 5, 8]` |
| `ordenar_copia([8, 2, 5], True)` | `[8, 5, 2]` |
| `ordenar_copia([2, 1, 2])` | `[1, 2, 2]` |
| `ordenar_copia([])` | `[]` |

### 3.08 · Rotación simple

**Enunciado.** Definir `rotar_derecha(datos)` para mover el último elemento al inicio y retornar una lista nueva. Admitir listas vacías y unitarias sin modificar su contenido. No modificar la entrada.

| Entrada | Retorno |
|---|---|
| `[1, 2, 3, 4]` | `[4, 1, 2, 3]` |
| `[7]` | `[7]` |
| `[]` | `[]` |
| `[2, 2, 3]` | `[3, 2, 2]` |

### 3.09 · Inserción validada

**Enunciado.** Definir `insertar(datos, valor, posicion=None)` para modificar la lista original. Agregar al final cuando se omita la posición; admitir explícitamente índices de cero a la longitud inclusive. Retornar `True` si se insertó y `False` en caso contrario. No depender del ajuste automático de `insert()`.

| Lista inicial | Valor | Posición | Retorno | Estado final |
|---|---:|---|---|---|
| `[1, 2, 3]` | 9 | 2 | `True` | `[1, 2, 9, 3]` |
| `[1, 2]` | 9 | Omitida | `True` | `[1, 2, 9]` |
| `[]` | 9 | 0 | `True` | `[9]` |
| `[1]` | 9 | 2 | `False` | `[1]` |
| `[1]` | 9 | -1 | `False` | `[1]` |

### 3.10 · Intercambio de extremos

**Enunciado.** Definir `intercambiar_extremos(datos)` para retornar una copia con el primer y último elemento intercambiados. Mantener vacías y unitarias sin cambios de contenido, pero retornar siempre un contenedor nuevo. No ordenar la lista.

| Entrada | Retorno |
|---|---|
| `[8, 2, 3, 4]` | `[4, 2, 3, 8]` |
| `[1, 2]` | `[2, 1]` |
| `[7]` | `[7]` |
| `[]` | `[]` |

### 3.11 · Frecuencia de un valor

**Enunciado.** Definir `frecuencia(datos, valor)` para retornar la cantidad de apariciones de un entero. Utilizar el método incorporado correspondiente. Definir `mostrar_frecuencia(datos, valor)` para mostrar `No encontrado` cuando la frecuencia sea cero y `Coincidencias: N` en otro caso. No modificar la entrada.

| Entrada | Valor | Retorno | Presentación |
|---|---:|---:|---|
| `[4, 8, 4, 2]` | 4 | 2 | Coincidencias: 2 |
| `[4, 8]` | 0 | 0 | No encontrado |
| `[]` | 4 | 0 | No encontrado |

### 3.12 · Eliminar la primera coincidencia

**Enunciado.** Definir `sin_primero(datos, valor)` para retornar una copia sin la primera aparición del valor. Si no existe, retornar una copia sin cambios. Conservar el original y las apariciones posteriores.

| Entrada | Valor | Retorno |
|---|---:|---|
| `[2, 4, 2, 8]` | 2 | `[4, 2, 8]` |
| `[2]` | 2 | `[]` |
| `[1, 3]` | 2 | `[1, 3]` |
| `[]` | 2 | `[]` |

### 3.13 · Combinar registros

**Enunciado.** Definir `combinar(primera, segunda, invertir=False)` para retornar una lista nueva con los elementos de la primera seguidos por los de la segunda. Si `invertir` es verdadero, invertir el resultado completo. Conservar ambas entradas y todos los duplicados.

| Primera | Segunda | Invertir | Retorno |
|---|---|---|---|
| `[1, 2]` | `[3, 4]` | `False` | `[1, 2, 3, 4]` |
| `[1, 2]` | `[3, 4]` | `True` | `[4, 3, 2, 1]` |
| `[]` | `[5, 5]` | Omitido | `[5, 5]` |
| `[]` | `[]` | Omitido | `[]` |

### 3.14 · Inicialización configurable

**Enunciado.** Definir `crear_vector(cantidad, valor=0)` para retornar una lista de enteros con la cantidad indicada de elementos iguales al valor. Admitir cantidad cero y rechazar cantidades negativas. No utilizar una lista mutable como valor predeterminado.

| Llamada | Retorno |
|---|---|
| `crear_vector(4)` | `[0, 0, 0, 0]` |
| `crear_vector(3, 7)` | `[7, 7, 7]` |
| `crear_vector(0)` | `[]` |
| `crear_vector(-1)` | `None` |

### 3.15 · Selección de elementos alternos

**Enunciado.** Definir `seleccionar_alternos(datos, inicio=0)` para retornar los elementos ubicados en posiciones `inicio`, `inicio+2` y siguientes. Admitir únicamente inicio 0 o 1. Si no hay posiciones disponibles, retornar una lista vacía. No modificar la entrada ni utilizar ciclos.

| Entrada | Inicio | Retorno |
|---|---:|---|
| `[10, 20, 30, 40, 50]` | 0 | `[10, 30, 50]` |
| `[10, 20, 30, 40, 50]` | 1 | `[20, 40]` |
| `[10]` | 1 | `[]` |
| `[]` | 0 | `[]` |
| `[10, 20]` | 2 | `None` |

### 3.16 · Sustituir un segmento

**Enunciado.** Definir `sustituir_segmento(datos, inicio, fin, nuevos)` para retornar una copia en la que se sustituya el corte de extremo final exclusivo por los elementos de `nuevos`. Exigir `0 <= inicio <= fin <= len(datos)`. Admitir que el tamaño cambie y que el segmento o la lista de reemplazo estén vacíos. Conservar ambas entradas.

| Datos | Inicio | Fin | Nuevos | Retorno |
|---|---:|---:|---|---|
| `[1, 2, 3, 4]` | 1 | 3 | `[8, 9, 10]` | `[1, 8, 9, 10, 4]` |
| `[1, 2, 3]` | 1 | 2 | `[]` | `[1, 3]` |
| `[1, 2]` | 1 | 1 | `[9]` | `[1, 9, 2]` |
| `[]` | 0 | 0 | `[5]` | `[5]` |
| `[1]` | 0 | 2 | `[5]` | `None` |

### 3.17 · Rotación configurable

**Enunciado.** Definir `rotar(datos, pasos=1, derecha=True)` para retornar una lista nueva rotada circularmente. Admitir pasos enteros no negativos, incluso mayores que la longitud; rechazar negativos. Para una lista vacía y pasos válidos, retornar `[]`. Conservar la entrada. Utilizar cortes y el residuo para reducir la cantidad de pasos, sin repetir desplazamientos uno a uno.

| Llamada | Retorno |
|---|---|
| `rotar([1, 2, 3, 4])` | `[4, 1, 2, 3]` |
| `rotar([1, 2, 3, 4], 2)` | `[3, 4, 1, 2]` |
| `rotar([1, 2, 3, 4], 5, False)` | `[2, 3, 4, 1]` |
| `rotar([1, 2], 0)` | `[1, 2]` |
| `rotar([], 3)` | `[]` |
| `rotar([1], -1)` | `None` |

### 3.18 · Registrar nombres únicos

**Enunciado.** Definir `registrar_nombre(nombres, nombre, posicion=None)` para agregar un nombre normalizado mediante `strip()` y `lower()`. Presuponer que la lista inicial contiene nombres normalizados, no vacíos y únicos. Rechazar nombres vacíos, duplicados e índices inválidos sin modificar la entrada. Retornar `True` si se agregó y `False` en caso contrario. Admitir posición final y utilizarla por defecto.

| Lista inicial | Nombre | Posición | Retorno | Estado final |
|---|---|---|---|---|
| `["ana"]` | `" Luis "` | Omitida | `True` | `["ana", "luis"]` |
| `["ana"]` | `"ANA"` | 0 | `False` | `["ana"]` |
| `["ana"]` | `"  "` | 0 | `False` | `["ana"]` |
| `["ana"]` | `"eva"` | 2 | `False` | `["ana"]` |
| `[]` | `"Eva"` | 0 | `True` | `["eva"]` |

### 3.19 · Trasladar un elemento

**Enunciado.** Definir `trasladar(datos, origen, destino)` para retornar una lista nueva con el elemento de la posición origen trasladado a la posición destino. Interpretar destino como el índice final del elemento en la lista resultante. Exigir que ambos índices sean no negativos y menores que la longitud original. Retornar `None` si alguno es inválido. Conservar la longitud, los duplicados y el orden relativo de los demás elementos. No modificar el original.

| Entrada | Origen | Destino | Retorno |
|---|---:|---:|---|
| `[10, 20, 30, 40]` | 0 | 2 | `[20, 30, 10, 40]` |
| `[10, 20, 30, 40]` | 3 | 0 | `[40, 10, 20, 30]` |
| `[10, 20]` | 1 | 1 | `[10, 20]` |
| `[7]` | 0 | 0 | `[7]` |
| `[]` | 0 | 0 | `None` |
| `[10, 20]` | 0 | 2 | `None` |

### 3.20 · Preparar una vista de consulta

**Enunciado.** Diseñar una función `generar_vista(datos, limite=None, ordenar=False, descendente=False)` para retornar una lista nueva de enteros. Cuando se active `ordenar`, ordenar en sentido ascendente o descendente según el parámetro correspondiente. Aplicar el límite después del ordenamiento. Si se omite el límite, incluir todos los elementos; admitir cero y límites superiores a la longitud, y rechazar límites negativos. Si `ordenar` es falso, ignorar `descendente`. Definir una función de presentación que muestre `Vista inválida` si el resultado es `None`, `Sin datos` si es una lista vacía o los elementos separados por espacios en otro caso. Conservar el original en todas las llamadas.

| Llamada | Retorno |
|---|---|
| `generar_vista([8, 2, 5])` | `[8, 2, 5]` |
| `generar_vista([8, 2, 5], limite=2)` | `[8, 2]` |
| `generar_vista([8, 2, 5], limite=2, ordenar=True)` | `[2, 5]` |
| `generar_vista([8, 2, 5], limite=2, ordenar=True, descendente=True)` | `[8, 5]` |
| `generar_vista([8, 2, 5], limite=0)` | `[]` |
| `generar_vista([8, 2, 5], limite=10)` | `[8, 2, 5]` |
| `generar_vista([8, 2, 5], limite=-1)` | `None` |
| `generar_vista([])` | `[]` |

<a id="pc"></a>

## 4. PC3.07 · Práctica de clase: actualización de una copia independiente

### Contexto y enunciado

Una aplicación conserva una lista de mediciones enteras en el orden en que fueron registradas. Antes de confirmar una corrección, necesita generar una versión preliminar que reemplace una medición en una posición determinada, sin modificar el registro original. La corrección puede coincidir con el valor existente; aun en ese caso, el resultado debe ser un contenedor independiente.

Implementar `actualizar_copia(datos, posicion, valor)` para retornar una lista nueva con exactamente un elemento reemplazado. Exigir un índice entero no negativo estrictamente menor que la longitud. Rechazar una lista vacía o una posición inválida retornando `None`. Separar la validación, la actualización y la presentación. No ordenar, eliminar ni agregar elementos.

### Requisitos funcionales y contratos

| Función | Entradas | Resultado y comportamiento |
|---|---|---|
| `es_posicion_valida(datos, posicion)` | Lista de enteros y posición entera | Retornar `True` si `0 <= posicion < len(datos)`; `False` en otro caso. No modificar la lista. |
| `actualizar_copia(datos, posicion, valor)` | Lista de enteros, posición y nuevo entero | Retornar una lista nueva con el reemplazo o `None` si la posición es inválida. Reutilizar la validación. |
| `mostrar_resultado(datos, resultado)` | Lista original y lista resultante o `None` | Mostrar las dos listas con etiquetas `Original:` y `Copia:` cuando exista resultado; mostrar únicamente `Índice inválido` en otro caso. Retornar `None`. |

Presuponer tipos correctos. Admitir cualquier entero como elemento, incluido cero y valores negativos. Comprobar las funciones con llamadas directas; no exigir lectura por teclado. El código principal debe coordinar la actualización y la presentación.

### Restricciones de implementación

- Resolver en Python para esta versión del material.
- Mantener los nombres y responsabilidades indicados.
- No modificar la lista original, incluso si la posición es inválida.
- Conservar longitud, orden y valores de las posiciones no seleccionadas.
- Retornar una lista nueva en cada llamada válida, incluso cuando el nuevo valor coincida con el anterior.
- Rechazar índices negativos aunque Python los admita de forma nativa.
- Utilizar condiciones, funciones y operaciones de listas estudiadas; no utilizar matrices, diccionarios, conjuntos, bibliotecas externas ni manejo de excepciones.
- No realizar lecturas ni impresiones dentro de las funciones de validación y actualización.

### Casos de aceptación

Ejecutar cada caso de manera independiente. En todos los casos, el original después de la llamada debe conservar exactamente el contenido de la entrada.

| Datos | Posición | Valor | Retorno de `actualizar_copia` |
|---|---:|---:|---|
| `[4, 8, 2]` | 1 | 9 | `[4, 9, 2]` |
| `[4]` | 0 | 0 | `[0]` |
| `[]` | 0 | 1 | `None` |
| `[4]` | -1 | 3 | `None` |
| `[4, 8, 2]` | 0 | -5 | `[-5, 8, 2]` |
| `[4, 8, 2]` | 2 | 0 | `[4, 8, 0]` |
| `[4, 8, 2]` | 3 | 9 | `None` |
| `[4, 8, 2]` | 10 | 9 | `None` |
| `[4, 4, 4]` | 1 | 9 | `[4, 9, 4]` |
| `[4, 8, 2]` | 1 | 8 | `[4, 8, 2]` |
| `[0, -2, 0]` | 2 | -3 | `[0, -2, -3]` |

Para el primer caso, la presentación esperada es:

```text
Original: [4, 8, 2]
Copia: [4, 9, 2]
```

Para un índice inválido:

```text
Índice inválido
```

### Comprobaciones de identidad y conservación

Además de comparar los valores esperados, comprobar que:

- `resultado is datos` sea `False` para toda llamada válida.
- Modificar posteriormente un elemento de la lista resultante no altere el original.
- Dos llamadas válidas con los mismos argumentos produzcan listas iguales en contenido, pero diferentes en identidad.
- Una llamada inválida posterior a una válida no modifique la entrada ni un resultado anterior.

### Entregables y evidencias

Crear una carpeta personal `PC3.07` separada de las demostraciones. Guardar la implementación en `solucion.py`. Registrar en `evidencias/PC3.07.md` los contratos, la descomposición, la versión real de Python, los comandos, las entradas, los resultados esperados, los resultados obtenidos y las comprobaciones de identidad. Incorporar una prueba adicional de frontera y justificar qué error permitiría detectar.

Ejecutar desde la carpeta de trabajo:

```bash
python3 --version
python3 solucion.py
```

En Windows, utilizar `py --version` y `py solucion.py` cuando corresponda. Realizar las pruebas mediante llamadas directas con los argumentos de la tabla. No se requiere redirección de archivos de entrada porque el contrato no exige lectura interactiva.

### Registro en Git

- Crear un commit funcional, por ejemplo `feat(pc3.07): implementar-regla-principal`.
- Obtener el hash real mediante `git rev-parse HEAD` y anotarlo en la evidencia.
- Revisar el cambio mediante `git show HASH` y comparar avances mediante `git diff HASH_ANTERIOR HASH_ACTUAL` cuando exista un commit anterior. Sustituir los marcadores por hashes reales.
- Conservar evidencias coherentes con la versión entregada.

No se requiere proyecto acumulativo ni rúbrica individual de esta PC.

<a id="esencial"></a>

## Lo esencial

- `list` representa una secuencia ordenada, mutable y de longitud variable; admite elementos repetidos y listas vacías.
- Diferenciar índice, valor y longitud. Validar el dominio del índice según la operación y el contrato.
- El slicing retorna otra lista; la asignación a un corte modifica el contenedor existente.
- `append()`, `insert()`, `extend()`, `remove()`, `clear()`, `sort()` y `reverse()` modifican la lista y retornan `None`. `pop()` modifica y retorna el elemento eliminado.
- `in`, `count()` e `index()` responden preguntas distintas: pertenencia, frecuencia y posición.
- `+`, `sorted()` y las copias superficiales permiten producir contenedores nuevos. `+=` sobre listas modifica el objeto existente.
- Una asignación entre nombres no copia la lista. `==` compara contenido; `is` comprueba identidad.
- Una copia superficial independiza el contenedor, no necesariamente sus elementos mutables.
- Diferenciar una lista vacía válida de `None` como ausencia de resultado.
- Documentar si una función modifica la entrada. Evitar listas mutables como valores predeterminados.
- Comprobar listas vacías, unitarias, duplicados, límites de índices, conservación del original e independencia de resultados.

<a id="referencias"></a>

## Referencias técnicas

- [Tutorial oficial de Python 3.14](https://docs.python.org/3.14/tutorial/).
- [Python: introducción a las listas](https://docs.python.org/3.14/tutorial/introduction.html#lists).
- [Python: estructuras de datos y métodos de listas](https://docs.python.org/3.14/tutorial/datastructures.html#more-on-lists).
- [Python: tipos de secuencia](https://docs.python.org/3.14/library/stdtypes.html#sequence-types-list-tuple-range).
- [Python: tipos de secuencia mutables](https://docs.python.org/3.14/library/stdtypes.html#mutable-sequence-types).
- [Python: operaciones de copia superficial y profunda](https://docs.python.org/3.14/library/copy.html).
- [Python: argumentos predeterminados](https://docs.python.org/3.14/tutorial/controlflow.html#default-argument-values).
- [Python: funciones incorporadas](https://docs.python.org/3.14/library/functions.html).

[Anterior: Cadenas](../../3.06-cadenas/python/material.md) · [Siguiente: Listas y recorridos](../../3.08-listas-recorridos/python/material.md)
