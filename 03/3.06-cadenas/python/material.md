# Programación

![UPS · Carrera de Computación](../../../assets/logos/ups-computacion.png)

## 3.06 · Cadenas y procesamiento de texto · Python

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

Los programas no procesan únicamente cantidades numéricas. Los nombres, mensajes, identificadores, direcciones y códigos ingresados mediante el teclado también contienen información que necesita ser examinada, transformada y validada. Una cadena permite representar estos datos como una secuencia ordenada de elementos de texto.

Por ejemplo, un sistema de registro puede recibir `"  ab123  "` como código. Antes de aceptar el dato, necesita eliminar los espacios externos, comprobar la longitud, distinguir letras de dígitos y generar una representación uniforme. Cada operación responde a una regla diferente: normalizar no equivale a validar, y localizar un fragmento no demuestra que todo el texto tenga un formato correcto.

Este tema integra las decisiones, los ciclos y las funciones estudiados anteriormente para construir algoritmos de procesamiento de texto. La finalidad es comprender cómo recorrer una secuencia, acceder a sus posiciones, reconocer patrones sencillos y producir nuevos valores sin modificar el original. Estas capacidades constituyen una base para el procesamiento de registros, listas y archivos.

**Prerrequisitos:** variables, tipos de datos, operadores, conversiones, entrada y salida, f-strings, condiciones, operadores lógicos, ciclos `for` y `while`, contadores, acumuladores, funciones, parámetros, retorno y contratos. No se requieren listas como estructura de trabajo, diccionarios, matrices, expresiones regulares ni archivos. `split()` introduce de manera limitada una colección de fragmentos, cuyo estudio formal corresponde al tema siguiente. Implementar las validaciones mediante condiciones, indicadores booleanos, mensajes y retornos anticipados, sin lanzamiento ni manejo de excepciones.

### Objetivos de aprendizaje

- Representar cadenas y distinguir texto de valores numéricos.
- Interpretar longitud, índices positivos y negativos, cortes e inmutabilidad.
- Recorrer cadenas y construir resultados mediante contadores y acumuladores.
- Seleccionar métodos de búsqueda, clasificación, sustitución y normalización.
- Diferenciar caracteres ASCII, puntos de código Unicode y unidades visuales.
- Diseñar funciones de transformación y validación con contratos explícitos.
- Comprobar entradas vacías, límites de longitud y formatos inválidos.

## Índice

- [Descripción general](#descripcion)
- [1. Conceptos y ejemplos](#conceptos)
  - [1.1 Representación de cadenas y secuencias](#concepto-1)
  - [1.2 Longitud e indexación](#indices)
  - [1.3 Segmentación mediante slicing](#cortes)
  - [1.4 Inmutabilidad, concatenación y repetición](#inmutabilidad)
  - [1.5 Comparación y búsqueda](#busqueda)
  - [1.6 Normalización y sustitución](#concepto-2)
  - [1.7 ASCII, Unicode y clasificación](#unicode)
  - [1.8 Recorrido y conteo](#concepto-3)
  - [1.9 Construcción de cadenas y procesamiento por estados](#construccion)
  - [1.10 Separación y unión](#concepto-4)
  - [1.11 Contratos de formato y validación](#contratos)
  - [1.12 Conversiones y validación de entradas numéricas](#conversiones)
  - [1.13 Errores frecuentes y buenas prácticas](#errores)
  - [Síntesis visual](#sintesis)
- [2. Demostraciones guiadas](#demostracion)
  - [2.1 Normalizar un nombre y contar vocales](#demo-1)
  - [2.2 Procesar un mensaje de registro](#demo-2)
- [3. Ejercicios prácticos](#ejercicios)
- [4. PC3.06 · Práctica de clase](#pc)
- [Lo esencial](#esencial)
- [Referencias técnicas](#referencias)

<a id="conceptos"></a>
<a id="concepto-1"></a>

## 1. Conceptos y ejemplos

### 1.1 Representación de cadenas y secuencias

#### Definición y propósito

Una cadena de caracteres es una secuencia ordenada de texto. En Python se representa mediante el tipo `str`. Cada elemento ocupa una posición y puede examinarse individualmente, independientemente de que forme parte de una palabra, un número escrito o un signo de puntuación.

Una secuencia se caracteriza por conservar el orden de sus elementos. Por ello, `"abc"` y `"cba"` son cadenas diferentes, aunque contienen los mismos caracteres. También admite elementos repetidos y puede estar vacía.

Una analogía útil es una fila de casillas numeradas: cada casilla contiene un elemento de texto y su posición permite localizarlo. A diferencia de una fila de casillas editables, una cadena de Python no permite reemplazar directamente el contenido de una posición.

#### Literales y creación

| Expresión | Significado |
|---|---|
| `"Cuenca"` | Literal delimitado por comillas dobles |
| `'Cuenca'` | Literal delimitado por comillas simples |
| `""` | Cadena vacía |
| `" "` | Cadena con un espacio |
| `str(123)` | Conversión del entero a texto |
| `input()` | Lectura de una línea como texto |

```python
ciudad = "Cuenca"
codigo = "00123"
numero = 123
print(type(codigo).__name__)
print(codigo, numero)
print(codigo == str(numero))
```

**Salida esperada:**

```text
str
00123 123
False
```

El código conserva sus ceros iniciales porque representa un identificador, no una cantidad. Convertirlo a entero eliminaría esa información. Python no tiene un tipo independiente `char`: un elemento obtenido mediante indexación es también una cadena de longitud uno.

#### Secuencias de escape y texto multilínea

| Secuencia | Representación |
|---|---|
| `\n` | Salto de línea |
| `\t` | Tabulación |
| `\\` | Barra invertida |
| `\"` | Comilla doble dentro de un literal |

```python
mensaje = "Nombre: Ana\nCódigo: A12"
print(mensaje)
print(len("A\nB"))
```

**Salida esperada:**

```text
Nombre: Ana
Código: A12
3
```

La secuencia escrita `\n` representa un solo punto de código de salto de línea. Las comillas triples permiten escribir literales distribuidos en varias líneas; los saltos y espacios incluidos forman parte del valor.

<a id="indices"></a>

### 1.2 Longitud e indexación

La función `len()` obtiene la cantidad de puntos de código de una cadena. Los índices positivos comienzan en cero y los negativos permiten contar desde el extremo derecho.

| Carácter | C | u | e | n | c | a |
|---|---|---|---|---|---|---|
| Índice positivo | 0 | 1 | 2 | 3 | 4 | 5 |
| Índice negativo | -6 | -5 | -4 | -3 | -2 | -1 |

Para una cadena no vacía de longitud `n`, los índices válidos abarcan desde `0` hasta `n - 1`, o desde `-n` hasta `-1`. El índice `n` no existe.

```python
texto = "Cuenca"
print(len(texto))
print(texto[0], texto[2], texto[-1])
print(texto[len(texto) - 1])
```

**Salida esperada:**

```text
6
C e a
a
```

Acceder a una posición inexistente produce `IndexError`. Esto incluye acceder a la primera o última posición de una cadena vacía.

```python
def mostrar_extremos(texto):
    if len(texto) == 0:
        print("Cadena vacía")
        return
    print(texto[0], texto[-1])

mostrar_extremos("")
mostrar_extremos("A")
```

**Salida esperada:**

```text
Cadena vacía
A A
```

Una cadena de longitud uno tiene el mismo carácter en ambos extremos. Comprobar la longitud antes de indexar permite tratar ambas fronteras correctamente.

<a id="cortes"></a>

### 1.3 Segmentación mediante slicing

#### Definición y sintaxis

Un corte permite extraer una subsecuencia sin recorrer explícitamente cada posición. La sintaxis conceptual es `texto[inicio:fin:paso]`. El límite inicial se incluye y el final se excluye. El paso determina la separación y dirección de los índices seleccionados.

```python
texto = "ABCDEFG"
print(texto[1:4])
print(texto[:3])
print(texto[4:])
print(texto[::2])
print(texto[::-1])
```

**Salida esperada:**

```text
BCD
ABC
EFG
ACEG
GFEDCBA
```

| Expresión | Interpretación |
|---|---|
| `texto[:3]` | Desde el inicio hasta antes del índice 3 |
| `texto[-3:]` | Últimos tres elementos, o todos si hay menos |
| `texto[:]` | Valor completo |
| `texto[2:2]` | Cadena vacía |
| `texto[100:]` | Cadena vacía si la longitud no alcanza ese índice |
| `texto[::-1]` | Recorrido inverso |

A diferencia de la indexación directa, los cortes ajustan los límites que exceden la longitud. Un paso igual a cero produce `ValueError`. Con un paso negativo, los valores predeterminados de inicio y fin corresponden al recorrido desde la derecha hacia la izquierda.

#### Ejemplo aplicado: extraer componentes de un código

```python
def mostrar_componentes(codigo):
    if len(codigo) != 7:
        print("Longitud inválida")
        return
    print(f"Prefijo: {codigo[:3]}")
    print(f"Número: {codigo[3:]}")

mostrar_componentes("EST0042")
```

**Salida esperada:**

```text
Prefijo: EST
Número: 0042
```

La comprobación de longitud protege el contrato estructural, pero no garantiza que el prefijo contenga letras o el sufijo dígitos. Esa validación requiere reglas adicionales.

<a id="inmutabilidad"></a>

### 1.4 Inmutabilidad, concatenación y repetición

Una cadena es inmutable: después de crear su valor, no es posible modificar sus elementos directamente. Las transformaciones producen valores de texto; una asignación puede enlazar un nombre al resultado, sin alterar el valor anterior.

```python
original = "casa"
texto = original
texto = "C" + texto[1:]
print(original)
print(texto)
```

**Salida esperada:**

```text
casa
Casa
```

La expresión `original[0] = "C"` produciría `TypeError`. La solución consiste en construir otro valor utilizando el prefijo deseado y el resto de la cadena.

#### Operadores de construcción

| Operador | Operación | Ejemplo |
|---|---|---|
| `+` | Concatenación | `"A" + "12"` → `"A12"` |
| `*` | Repetición | `"-" * 5` → `"-----"` |
| `+=` | Concatenar y reasignar | `texto += "!"` |

```python
codigo = "EST-" + str(42).zfill(4)
print(codigo)
print("-" * len(codigo))
```

**Salida esperada:**

```text
EST-0042
--------
```

`zfill(4)` completa una cadena numérica con ceros a la izquierda hasta alcanzar al menos cuatro posiciones. La concatenación exige operandos compatibles: `"Edad: " + 18` genera un error de tipo. Utilizar `str(18)` o una f-string.

La concatenación sucesiva resulta adecuada para ejercicios pequeños. En textos extensos puede ocasionar múltiples construcciones y copias; la unión de fragmentos mediante `join()` constituye una alternativa cuando se dispone de una colección.

<a id="busqueda"></a>

### 1.5 Comparación y búsqueda

Las cadenas se comparan por su contenido. `==` exige igualdad completa; `in` determina si una subcadena aparece dentro de otra. Las comparaciones de orden son lexicográficas según los puntos de código Unicode, no según reglas de ordenamiento lingüístico o valor numérico.

```python
print("Aula" == "aula")
print("aula" in "aula virtual")
print("20" < "3")
print("" in "abc")
```

**Salida esperada:**

```text
False
True
True
True
```

La cadena vacía es subcadena de cualquier cadena. Cuando un criterio de búsqueda debe ser no vacío, validarlo antes de utilizar `in`.

#### Métodos de búsqueda

Un método es una operación asociada a un objeto. La notación `texto.metodo(argumentos)` invoca dicha operación sobre el valor referenciado por `texto`.

| Operación | Resultado |
|---|---|
| `fragmento in texto` | Booleano de pertenencia |
| `texto.find(fragmento)` | Primera posición o `-1` si no existe |
| `texto.rfind(fragmento)` | Última posición o `-1` |
| `texto.index(fragmento)` | Primera posición; `ValueError` si no existe |
| `texto.count(fragmento)` | Cantidad de apariciones no superpuestas |
| `texto.startswith(prefijo)` | Booleano de coincidencia inicial |
| `texto.endswith(sufijo)` | Booleano de coincidencia final |

```python
texto = "A12-A12"
print(texto.find("A12"), texto.rfind("A12"))        # 0 4  
print(texto.find("B"))      # -1  
print(texto.count("A12"))       # 2  
print(texto.startswith("A"), texto.endswith("12"))      # True True  
print("aaaa".count("aa"))       # 2  
```

**Salida esperada:**

```text
0 4
-1
2
True True
2
```

No utilizar `if texto.find(fragmento):` para comprobar presencia. Una coincidencia en la posición cero se interpreta como falsa y el resultado `-1` se interpreta como verdadero. Comparar explícitamente con `-1` o utilizar `in`.

#### Ejemplo aplicado: identificar una extensión

```python
archivo = "Informe.PDF"
print(archivo.lower().endswith(".pdf"))
print(".pdf" in "informe.pdf.exe")
```

**Salida esperada:**

```text
True
True
```

La segunda operación localiza una subcadena, pero no comprueba el sufijo. Comprobar una extensión tampoco demuestra que el contenido real de un archivo corresponda a ese formato.

<a id="concepto-2"></a>

### 1.6 Normalización y sustitución

Normalizar consiste en transformar una entrada a una representación acordada. Su finalidad puede ser comparar nombres, unificar códigos o reducir diferencias de escritura que el problema considera irrelevantes. No implica que toda transformación sea apropiada: eliminar espacios internos de un identificador inválido podría aceptar silenciosamente un dato que debía rechazarse.

| Método | Comportamiento |
|---|---|
| `strip()` | Eliminar caracteres de espacio en ambos extremos |
| `lstrip()` / `rstrip()` | Eliminar espacios de un extremo |
| `lower()` / `upper()` | Transformar mayúsculas y minúsculas según Unicode |
| `casefold()` | Normalización de caja más agresiva para comparación |
| `capitalize()` | Capitalizar el primer carácter y pasar el resto a minúsculas |
| `title()` | Aplicar capitalización según reglas de texto de Python |
| `replace(viejo, nuevo)` | Sustituir apariciones de una subcadena |

```python
original = "  Aula A  "
limpio = original.strip().lower()
print(repr(original))
print(repr(limpio))
print(limpio.replace(" ", "-"))
```

**Salida esperada:**

```text
'  Aula A  '
'aula a'
aula-a
```

`repr()` permite observar una representación del texto con delimitadores y caracteres escapados; resulta útil para identificar espacios o saltos de línea durante las pruebas. No forma parte del dato original.

#### Ejemplo comparativo de métodos de formato

```python
texto = "pYTHON y programación"
print(texto.lower())
print(texto.upper())
print(texto.capitalize())
print(texto.title())
print(texto.replace("y", "con", 1))
```

**Salida esperada:**

```text
python y programación
PYTHON Y PROGRAMACIÓN
Python y programación
Python Y Programación
pYTHON con programación
```

`replace()` distingue mayúsculas de minúsculas; el tercer argumento limita la cantidad de sustituciones. `title()` aplica reglas generales de capitalización, no reglas lingüísticas específicas para nombres propios.

#### Recortar no equivale a reemplazar

```python
texto = "  A  B  "
print(repr(texto.strip()))
print(repr(texto.replace(" ", "")))
print(repr("ABBA".strip("AB")))
```

**Salida esperada:**

```text
'A  B'
'AB'
''
```

Cuando `strip()` recibe un argumento, lo interpreta como un conjunto de caracteres individuales que se eliminan repetidamente de los extremos, no como un prefijo o sufijo exacto. Para eliminar un prefijo exacto existe `removeprefix()`; para un sufijo, `removesuffix()`.

#### Comparación sin distinguir mayúsculas

```python
print("Straße".lower() == "STRASSE".lower())
print("Straße".casefold() == "STRASSE".casefold())
```

**Salida esperada:**

```text
False
True
```

`casefold()` resulta apropiado para algunas comparaciones Unicode sin distinción de caja. No elimina tildes ni garantiza por sí solo equivalencia entre todas las representaciones Unicode. Transformaciones como `upper()` pueden cambiar la longitud: `"ß".upper()` produce `"SS"`. Para códigos estrictamente ASCII, validar los caracteres antes de transformar la caja.

<a id="unicode"></a>

### 1.7 ASCII, Unicode y clasificación de caracteres

ASCII define un repertorio de 128 valores, incluyendo letras inglesas, dígitos, signos y caracteres de control. Unicode permite representar texto de numerosos sistemas de escritura. Python utiliza cadenas Unicode; un punto de código identifica una unidad de ese repertorio, no necesariamente un carácter visual completo.

```python
print(ord("A"), ord("a"), ord("0"))
print(chr(65))
print(len("á"), len("a\u0301"))
print("á" == "a\u0301")
```

**Salida esperada:**

```text
65 97 48
A
1 2
False
```

`ord()` obtiene el valor numérico de un punto de código y exige una cadena de longitud uno. `chr()` realiza la conversión inversa para un valor Unicode válido. La vocal precompuesta `á` y la secuencia de una `a` seguida por un acento combinante pueden verse iguales, pero tienen representaciones diferentes. Un grafema es una unidad visual percibida; `len()` no cuenta grafemas ni bytes.

#### Métodos de clasificación

| Método | Criterio | Ejemplo verdadero |
|---|---|---|
| `isalpha()` | Todos los elementos son letras según Unicode; cadena no vacía | `"ñ"` |
| `isdecimal()` | Todos son dígitos decimales Unicode; no vacía | `"٣"` |
| `isdigit()` | Dígitos Unicode, incluyendo algunos superíndices; no vacía | `"²"` |
| `isalnum()` | Letras o caracteres numéricos Unicode; no vacía | `"á12"` |
| `isspace()` | Todos son caracteres de espacio; no vacía | `"\t"` |
| `isascii()` | Todos pertenecen a ASCII; también admite vacío | `"A1"` |
| `isupper()` / `islower()` | Al menos un carácter con caja y todos los que tienen caja en la forma indicada | `"A12"` / `"a12"` |

```python
for caracter in "Aá3٣² ":
    print(repr(caracter), caracter.isalpha(), caracter.isdigit(), caracter.isascii())
```

**Salida esperada:**

```text
'A' True False True
'á' True False False
'3' False True True
'٣' False True False
'²' False True False
' ' False False True
```

`isdigit()` no significa exclusivamente `0` a `9`, ni garantiza que `int()` acepte todos los caracteres reconocidos. Asimismo, `isalnum()` no restringe la entrada a ASCII.

#### Predicados explícitos para códigos ASCII

```python
def es_letra_ascii(caracter):
    return len(caracter) == 1 and (
        "A" <= caracter <= "Z" or "a" <= caracter <= "z"
    )


def es_digito_ascii(caracter):
    return len(caracter) == 1 and "0" <= caracter <= "9"


print(es_letra_ascii("ñ"), es_letra_ascii("A"))
print(es_digito_ascii("٣"), es_digito_ascii("3"))
print(es_digito_ascii(""), es_letra_ascii("AB"))
```

**Salida esperada:**

```text
False True
False True
False False
```

El contrato de cada predicado exige exactamente un punto de código. La comprobación de longitud evita aceptar accidentalmente una cadena de varios caracteres mediante una comparación lexicográfica. También es posible utilizar `caracter.isascii() and caracter.isalpha()` junto con la misma restricción de longitud.

<a id="concepto-3"></a>

### 1.8 Recorrido y conteo

Un recorrido procesa sucesivamente los elementos de una secuencia. A diferencia de un corte, permite ejecutar reglas diferentes para cada elemento: incrementar contadores, identificar posiciones o decidir qué fragmentos conservar.

#### Recorrido directo y por índices

```python
texto = "SOL"
for caracter in texto:
    print(caracter)
```

**Salida esperada:**

```text
S
O
L
```

```python
texto = "SOL"
for indice in range(len(texto)):
    print(indice, texto[indice])
```

**Salida esperada:**

```text
0 S
1 O
2 L
```

| Estrategia | Seleccionar cuando |
|---|---|
| `for caracter in texto` | Solo se necesita el valor de cada elemento |
| `for indice in range(len(texto))` | Se necesita la posición, comparar vecinos o recorrer por pasos |
| `while indice < len(texto)` | El avance o la terminación dependen de condiciones adicionales |

#### Recorrido con `while`

```python
texto = "Python"
indice = 0
while indice < len(texto):
    print(indice, texto[indice])
    indice += 1
```

**Salida esperada:**

```text
0 P
1 y
2 t
3 h
4 o
5 n
```

La condición evita acceder a la posición `len(texto)`. Actualizar el índice en cada iteración; si se utiliza `continue`, garantizar que el avance ocurra antes de omitir el resto del cuerpo. Una cadena vacía no ejecuta el ciclo.

#### Conteo condicionado

```python
def contar_vocales(texto):
    cantidad = 0
    for caracter in texto:
        if caracter in "AEIOUaeiou":
            cantidad += 1
    return cantidad

print(contar_vocales("Aula"))
print(contar_vocales(""))
print(contar_vocales("Árbol"))
```

**Salida esperada:**

```text
3
0
1
```

| Iteración | Carácter de `Aula` | ¿Vocal ASCII? | Cantidad antes | Cantidad después |
|---|---|---|---|---|
| 1 | A | Sí | 0 | 1 |
| 2 | u | Sí | 1 | 2 |
| 3 | l | No | 2 | 2 |
| 4 | a | Sí | 2 | 3 |

El acumulador representa el número de vocales encontradas en el prefijo ya procesado. La cadena vacía no ejecuta el cuerpo y conserva el valor inicial. La vocal `Á` no cumple el contrato ASCII de este ejemplo.

#### Búsqueda de una primera posición mediante ciclo

```python
def primer_digito(texto):
    for indice in range(len(texto)):
        if "0" <= texto[indice] <= "9":
            return indice
    return -1

print(primer_digito("AB3C9"))
print(primer_digito("ABC"))
print(primer_digito("7A"))
```

**Salida esperada:**

```text
2
-1
0
```

El retorno dentro de la condición finaliza la búsqueda únicamente al encontrar un dígito. Colocar `return -1` dentro del ciclo impediría examinar los elementos restantes. El valor `-1` representa ausencia según el contrato; no utilizarlo como índice sin comprobarlo, porque seleccionaría el último carácter.

<a id="construccion"></a>

### 1.9 Construcción de cadenas y procesamiento por estados

Un acumulador textual comienza normalmente con `""` y recibe fragmentos durante el recorrido. Cada actualización conserva o transforma información según la regla establecida.

#### Filtrado y transformación selectiva

```python
def enmascarar_vocales(texto):
    resultado = ""
    for caracter in texto:
        if caracter in "AEIOUaeiou":
            resultado += "*"
        else:
            resultado += caracter
    return resultado

print(enmascarar_vocales("Sol 12"))
```

**Salida esperada:**

```text
S*l 12
```

La transformación añade exactamente un carácter por iteración, por lo que conserva la longitud. Un filtro, en cambio, puede omitir elementos y reducirla. Por ejemplo, al conservar únicamente dígitos, `"A12-B3"` se convierte en `"123"`.

#### Inversión mediante acumulador

```python
def invertir(texto):
    resultado = ""
    for caracter in texto:
        resultado = caracter + resultado
    return resultado

print(invertir("sol"))
```

**Salida esperada:** `los`.

| Carácter | Resultado anterior | Resultado nuevo |
|---|---|---|
| s | `""` | `"s"` |
| o | `"s"` | `"os"` |
| l | `"os"` | `"los"` |

Anteponer el elemento invierte el orden; agregarlo al final reconstruye el texto original. Esta inversión opera sobre puntos de código, no sobre grafemas completos.

#### Reconocer transiciones entre palabras

Una palabra se define aquí como una secuencia máxima de caracteres que no son espacios según `isspace()`. La puntuación no separa palabras por sí sola. Contar espacios y sumar uno no funciona para entradas vacías ni separadores consecutivos.

```python
def contar_palabras(texto):
    cantidad = 0
    dentro_palabra = False
    for caracter in texto:
        if caracter.isspace():
            dentro_palabra = False
        elif not dentro_palabra:
            cantidad += 1
            dentro_palabra = True
    return cantidad

print(contar_palabras("  uno   dos "))
print(contar_palabras(" \t "))
print(contar_palabras("uno,dos"))
```

**Salida esperada:**

```text
2
0
1
```

| Elemento de ` a  b` | Estado anterior | Estado nuevo | Conteo |
|---|---|---|---|
| espacio | Fuera | Fuera | 0 |
| a | Fuera | Dentro | 1 |
| espacio | Dentro | Fuera | 1 |
| espacio | Fuera | Fuera | 1 |
| b | Fuera | Dentro | 2 |

La variable booleana conserva información de la iteración anterior. El contador aumenta únicamente al entrar en una palabra, no al procesar todos sus caracteres. El mismo patrón permite obtener iniciales, reconocer grupos de dígitos o comprimir separadores.

<a id="concepto-4"></a>

### 1.10 Separación y unión

`split()` divide una cadena en fragmentos y retorna una lista. En este tema se utiliza únicamente como resultado intermedio para operaciones textuales; la administración de listas se desarrolla en 3.07.

```python
print("  uno   dos\ttres ".split())
print("a,,b,".split(","))
print("".split())
print("".split(","))
```

**Salida esperada:**

```text
['uno', 'dos', 'tres']
['a', '', 'b', '']
[]
['']
```

| Operación | Separadores consecutivos | Extremos |
|---|---|---|
| `split()` | Agrupar espacios consecutivos | Omitir fragmentos vacíos |
| `split(",")` | Conservar campos vacíos | Conservar campos vacíos delimitados |

La diferencia es importante al interpretar registros: en `"Ana,,Cuenca"`, el campo intermedio vacío puede representar un dato faltante y no debe desaparecer accidentalmente. El argumento `maxsplit` permite limitar la cantidad de divisiones; un separador explícito vacío produce `ValueError`.

#### Unión mediante `join()`

```python
texto = "  uno   dos\ttres "
normalizado = " ".join(texto.split())
print(normalizado)
print(" | ".join("rojo azul".split()))
print("-".join("ABC"))
```

**Salida esperada:**

```text
uno dos tres
rojo | azul
A-B-C
```

El objeto situado antes de `.join()` determina el separador. Los elementos recibidos deben ser cadenas. Al pasar directamente una cadena, cada uno de sus caracteres se convierte en un elemento de la unión. La representación de una lista mediante `print()` no es equivalente a construir texto con `join()`.

#### Selección de alternativas

Para comprimir espacios, `" ".join(texto.split())` expresa directamente la transformación. Para practicar estados y acumuladores, construir la operación mediante un ciclo. La elección depende del propósito del algoritmo y no únicamente de la cantidad de líneas.

<a id="contratos"></a>

### 1.11 Contratos de formato y validación

Un contrato de texto especifica qué se recibe, qué normalizaciones se admiten, qué caracteres son válidos, qué estructura se exige y qué se retorna. Una entrada puede ser una cadena correctamente representada y, aun así, incumplir el formato del dominio.

Por ejemplo, un código de registro con dos letras ASCII y tres dígitos exige cinco posiciones exactas. No basta encontrar una letra y un dígito en cualquier posición, porque eso no comprueba el orden.

```python
def validar_referencia(texto):
    limpio = texto.strip()
    if len(limpio) != 5:
        return False
    for indice in range(len(limpio)):
        caracter = limpio[indice]
        if indice < 2:
            if not ("A" <= caracter <= "Z" or "a" <= caracter <= "z"):
                return False
        elif not ("0" <= caracter <= "9"):
            return False
    return True

print(validar_referencia(" ab123 "))
print(validar_referencia("a123b"))
print(validar_referencia("áB123"))
```

**Salida esperada:**

```text
True
False
False
```

La función distingue posiciones reservadas para letras y dígitos. El retorno `False` comunica que el texto no cumple la regla, sin especificar el motivo. Cuando el contrato necesita un diagnóstico concreto, separar la comprobación de reglas de la transformación. Una función de diagnóstico puede retornar un mensaje o `None` cuando no hay error; una función de transformación puede retornar el texto válido o `None` cuando no es posible producirlo. La presentación interpreta esos resultados.

#### Ejemplo aplicado: diagnóstico y retorno anticipado

Validar una etiqueta de uno a seis caracteres ASCII alfanuméricos. Permitir configurar la longitud máxima mediante un parámetro opcional entero positivo. Separar la identificación del incumplimiento, la transformación y la presentación.

```python
def diagnosticar_etiqueta(texto, maximo=6):
    limpio = texto.strip()
    if not 1 <= len(limpio) <= maximo:
        return "Longitud inválida"
    for caracter in limpio:
        if not caracter.isascii() or not caracter.isalnum():
            return "Carácter inválido"
    return None


def normalizar_etiqueta(texto, maximo=6):
    if diagnosticar_etiqueta(texto, maximo) is not None:
        return None
    return texto.strip().upper()


def mostrar_etiqueta(texto, maximo=6):
    resultado = normalizar_etiqueta(texto, maximo)
    if resultado is None:
        print(diagnosticar_etiqueta(texto, maximo))
        return
    print(resultado)


mostrar_etiqueta(" ab12 ")
mostrar_etiqueta("a-2")
mostrar_etiqueta("abcdefg")
mostrar_etiqueta("abcdefg", maximo=8)
```

**Salida esperada:**

```text
AB12
Carácter inválido
Longitud inválida
ABCDEFG
```

El retorno dentro del ciclo termina toda la función cuando se detecta un carácter prohibido. Si se utilizara `break`, sería necesario conservar el diagnóstico en una variable y comprobarla después del ciclo. El retorno final `None` del diagnóstico solo se alcanza cuando todas las comprobaciones han sido satisfactorias. En la función de presentación, `print()` seguido de `return` evita mostrar un resultado inexistente. La función de diagnóstico se vuelve a invocar únicamente en el camino inválido; no se duplican las reglas de validación.

#### Orden de operaciones

| Etapa | Responsabilidad | Ejemplo |
|---|---|---|
| Entrada | Obtener texto original | `input()` |
| Normalización permitida | Eliminar diferencias irrelevantes | `strip()` |
| Validación | Verificar longitud, repertorio y estructura | Condiciones y recorridos |
| Transformación final | Producir representación canónica | `upper()` |
| Presentación | Mostrar resultado o error | `print()` |

El orden depende del contrato. Para una restricción ASCII, validar antes de convertir a mayúsculas evita que un carácter no admitido se transforme en uno o varios caracteres ASCII aceptables.

#### Pruebas de frontera y prioridad

| Caso | Error que permite detectar |
|---|---|
| Cadena vacía o solo espacios | Acceso fuera de rango y ausencia de contenido |
| Longitud mínima y máxima | Uso incorrecto de `<`, `<=`, `>` o `>=` |
| Carácter inválido al inicio o final | Recorrido incompleto |
| Letra con tilde, dígito no ASCII | Repertorio demasiado permisivo |
| Espacio interno | Normalización que elimina información prohibida |
| Varios incumplimientos simultáneos | Prioridad de errores indefinida |

Para contratos de tipo `str`, una cadena vacía es un valor válido del tipo y puede ser inválida para el dominio. `None` es otro tipo de valor y no equivale a `""`. Las anotaciones de tipo documentan el contrato, pero no realizan validación automática.

<a id="conversiones"></a>

### 1.12 Conversiones y validación de entradas numéricas

`input()` retorna una cadena, aunque el usuario escriba únicamente dígitos. Convertir cambia el tipo del dato; no equivale a normalizarlo. Un identificador como `"0042"` debe conservarse como texto cuando los ceros iniciales formen parte de su formato.

| Operación | Resultado | Consideración |
|---|---|---|
| `str(42)` | `"42"` | Representación textual. |
| `int("0042")` | `42` | Pierde los ceros iniciales. |
| `float("12.5")` | `12.5` | Admite formato decimal con punto. |
| `"12" + "3"` | `"123"` | Concatenación, no suma. |
| `int("12") + int("3")` | `15` | Suma numérica. |

#### Ejemplo: leer una edad dentro de un intervalo configurable

Definir un formato de uno a tres dígitos ASCII después del recorte. Admitir ceros iniciales. Validar el formato antes de convertir y comprobar el dominio después de convertir. Los límites son enteros no negativos y ordenados.

```python
def convertir_edad(texto, minimo=0, maximo=120):
    limpio = texto.strip()
    if not 1 <= len(limpio) <= 3:
        return None
    if not limpio.isascii() or not limpio.isdecimal():
        return None
    edad = int(limpio)
    if not minimo <= edad <= maximo:
        return None
    return edad


def mostrar_edad(texto, minimo=0, maximo=120):
    edad = convertir_edad(texto, minimo, maximo)
    if edad is None:
        print("Edad inválida")
        return
    print(f"Edad: {edad}")


mostrar_edad(" 019 ")
mostrar_edad("0")
mostrar_edad("²")
mostrar_edad("17", minimo=18)
mostrar_edad("65", maximo=65)
```

**Salida esperada:**

```text
Edad: 19
Edad: 0
Edad inválida
Edad inválida
Edad: 65
```

El parámetro `texto` es obligatorio; `minimo` y `maximo` son opcionales. La comprobación `is None` conserva el cero como resultado válido. No utilizar solamente `isdigit()` antes de convertir: algunos caracteres reconocidos por ese método, como `²`, no son dígitos decimales convertibles. El límite de tres posiciones también evita conversiones de entradas excesivamente largas en este contrato.

El formato de este ejemplo no admite signos, puntos ni notación científica. Para otros dominios, establecer reglas específicas antes de efectuar la conversión.

<a id="errores"></a>

### 1.13 Errores frecuentes y buenas prácticas

| Error | Causa | Corrección |
|---|---|---|
| `texto[len(texto)]` | El índice final válido es longitud menos uno | Comprobar longitud y utilizar `texto[-1]` |
| `texto[0] = "A"` | `str` es inmutable | Construir otra cadena |
| `texto.strip()` sin conservar el resultado | No modifica el valor original | Asignar `texto = texto.strip()` |
| `if texto.find("A"):` | Confundir posición con booleano | Utilizar `"A" in texto` |
| `texto.isdigit()` como prueba ASCII | Acepta dígitos Unicode adicionales | Verificar el repertorio ASCII |
| `texto.count(" ") + 1` para palabras | Supone un único espacio entre palabras | Procesar transiciones o utilizar `split()` |
| `return False` dentro de un recorrido antes de examinar todos los datos | Terminar la función prematuramente | Retornar en el punto que corresponda a la regla |
| `texto.replace(" ", "")` para validar un código | Elimina espacios internos prohibidos | Recortar extremos y rechazar espacios internos |
| `"A" + 12` | Tipos incompatibles para concatenación | Convertir o utilizar f-string |
| `texto.upper()` antes de validar ASCII | Puede transformar caracteres no admitidos | Validar primero el repertorio |

Separar las funciones de cálculo, validación y presentación. Utilizar nombres que expresen el contrato, conservar el original cuando se requiera trazabilidad y evitar normalizaciones no solicitadas. Comprobar los valores retornados por las operaciones de búsqueda antes de emplearlos como índices. Elegir un método incorporado cuando resuelva exactamente el contrato; utilizar ciclos explícitos cuando el objetivo académico sea desarrollar el algoritmo.

<a id="sintesis"></a>

### Síntesis visual

![Infografía técnica del tema](../assets/infografia.svg)

```text
Texto original
     |
     v
Normalización permitida
     |
     v
Longitud y repertorio ---- inválido ---> Diagnóstico
     |
     v
Recorrido / búsqueda / transformación
     |
     v
Resultado retornado
     |
     v
Presentación
```

El esquema representa responsabilidades posibles, no una secuencia obligatoria para todo procesamiento. Por ejemplo, un contador puede operar directamente sobre el texto original si así lo requiere su contrato.

<a id="demostracion"></a>

## 2. Demostraciones guiadas

<a id="demo-1"></a>

### 2.1 Normalizar un nombre y contar vocales

#### Problema y contrato

Procesar un nombre recibido como cadena. Eliminar espacios externos mediante `strip()`, conservar su escritura interior y contar las vocales ASCII sin distinguir mayúsculas. No incluir vocales acentuadas. Retornar cero para el texto vacío. Separar el cálculo de la presentación.

#### Análisis

La normalización elimina únicamente los separadores externos. El conteo requiere examinar cada carácter, determinar si pertenece al conjunto de vocales y actualizar un acumulador. No es necesario guardar los caracteres encontrados ni convertir el nombre completo a otra caja.

**Fuente original:** [ejemplos/demo.py](ejemplos/demo.py). El bloque siguiente conserva el comportamiento de la demostración original.

<!-- example: demo.py -->
```python
def contar_vocales(texto):
    cantidad = 0
    for letra in texto.lower():
        if letra in "aeiou":
            cantidad += 1
    return cantidad

nombre = "  Cuenca  ".strip()
print(nombre)
print(f"Vocales: {contar_vocales(nombre)}")
```

#### Interpretación

`strip()` retorna `Cuenca`, sin alterar los espacios internos que pudieran existir. Dentro de `contar_vocales`, el ciclo examina `cuenca`. Las letras `u`, `e` y `a` incrementan el contador, mientras que las consonantes no lo modifican. El `return` situado fuera del ciclo entrega el resultado acumulado.

La conversión `lower()` aplica reglas Unicode. Para exigir estrictamente que cada punto de código original sea una vocal ASCII, utilizar la comparación directa con `"AEIOUaeiou"` presentada en 1.8; así se evita depender de transformaciones Unicode que pueden expandir caracteres. En esta demostración se conserva la regla original de contar después de convertir a minúsculas.

**Salida esperada:**

```text
Cuenca
Vocales: 3
```

| Entrada original | Nombre normalizado | Vocales |
|---|---|---:|
| `"  Cuenca  "` | `Cuenca` | 3 |
| `"AULA"` | `AULA` | 3 |
| `"Árbol"` | `Árbol` | 1 |
| `"  Ana María  "` | `Ana María` | 4 |
| `"   "` | `""` | 0 |
| `""` | `""` | 0 |

#### Ejecución

Abrir una terminal en `03/3.06-cadenas/python/ejemplos/` y ejecutar:

```bash
python3 demo.py
```

En Windows, utilizar `py demo.py` si corresponde a la instalación disponible. Comprobar la versión mediante `python3 --version` o `py --version`. Contrastar el contenido del archivo asociado con el bloque antes de ejecutar.

<a id="demo-2"></a>

### 2.2 Procesar un mensaje de registro

#### Problema

Un sistema recibe mensajes breves de un dispositivo. Generar una versión con espacios uniformes, contar palabras y dígitos ASCII, y determinar la posición de la primera aparición de un dígito en el mensaje normalizado. Presentar el informe sin perder el original.

#### Contrato

- Recibir una cadena `str`, posiblemente vacía.
- Considerar separador cualquier carácter reconocido por `isspace()`.
- Eliminar separadores externos y sustituir cada grupo interno por un espacio ASCII.
- Conservar todos los caracteres que no sean separadores, incluyendo tildes, puntuación y mayúsculas.
- Considerar palabra cada grupo no vacío de caracteres no separadores.
- Contar exclusivamente dígitos `0` a `9`.
- Retornar `-1` cuando no exista un dígito; presentar «Sin dígitos» para esa situación.
- No utilizar listas, `split()`, `join()` ni expresiones regulares en esta demostración.

#### Análisis y descomposición

| Función | Entrada | Resultado |
|---|---|---|
| `normalizar_espacios` | Texto original | Texto uniforme |
| `contar_palabras` | Texto normalizado | Cantidad de palabras |
| `contar_digitos` | Texto normalizado | Cantidad de dígitos ASCII |
| `primer_digito` | Texto normalizado | Índice o `-1` |
| `mostrar_informe` | Texto original | Presentación de los resultados |

La normalización utiliza un acumulador textual y un indicador de separador pendiente. No agrega un espacio inmediatamente al encontrar un separador: espera el siguiente carácter no separador. Esto evita introducir espacios al inicio o al final.

#### Implementación completa

```python
def normalizar_espacios(texto):
    resultado = ""
    separador_pendiente = False
    for caracter in texto:
        if caracter.isspace():
            if resultado != "":
                separador_pendiente = True
        else:
            if separador_pendiente:
                resultado += " "
                separador_pendiente = False
            resultado += caracter
    return resultado


def contar_palabras(texto):
    # Precondición: texto normalizado por normalizar_espacios.
    if texto == "":
        return 0
    return texto.count(" ") + 1


def contar_digitos(texto):
    cantidad = 0
    for caracter in texto:
        if "0" <= caracter <= "9":
            cantidad += 1
    return cantidad


def primer_digito(texto):
    for indice in range(len(texto)):
        if "0" <= texto[indice] <= "9":
            return indice
    return -1


def mostrar_informe(original):
    limpio = normalizar_espacios(original)
    posicion = primer_digito(limpio)
    print(f"Original: {repr(original)}")
    print(f"Normalizado: {repr(limpio)}")
    print(f"Palabras: {contar_palabras(limpio)}")
    print(f"Dígitos ASCII: {contar_digitos(limpio)}")
    if posicion == -1:
        print("Sin dígitos")
    else:
        print(f"Primer dígito en índice: {posicion}")


mostrar_informe("  Sensor   A12\tactivo  ")
```

#### Explicación de la implementación

`normalizar_espacios()` conserva el prefijo procesado sin espacios externos. Al encontrar un separador después de contenido, activa `separador_pendiente`. Los separadores consecutivos no generan nuevas inserciones. Cuando aparece otro carácter, agrega un único espacio antes de incorporarlo. Si la entrada termina con separadores, el indicador puede permanecer activo, pero no se agrega ningún espacio.

| Carácter de ` A  B ` | Resultado | Separador pendiente |
|---|---|---|
| espacio | `""` | False |
| A | `"A"` | False |
| espacio | `"A"` | True |
| espacio | `"A"` | True |
| B | `"A B"` | False |
| espacio | `"A B"` | True |

`contar_palabras()` puede utilizar `count(" ") + 1` porque recibe exclusivamente texto normalizado y trata el vacío por separado. Sin esa precondición, el cálculo sería incorrecto. `contar_digitos()` examina cada elemento y evita aceptar dígitos Unicode no ASCII. `primer_digito()` utiliza índices porque su resultado necesita representar una posición; termina al encontrar la primera coincidencia.

`mostrar_informe()` compone las funciones y realiza las operaciones de salida. No modifica el original y evita interpretar `-1` como un índice real. Las posiciones corresponden al texto normalizado, no al original.

#### Salida esperada

```text
Original: '  Sensor   A12\tactivo  '
Normalizado: 'Sensor A12 activo'
Palabras: 3
Dígitos ASCII: 2
Primer dígito en índice: 8
```

#### Casos de comprobación

| Entrada | Normalizado | Palabras | Dígitos ASCII | Primer índice |
|---|---|---:|---:|---:|
| `"  Sensor   A12\tactivo  "` | `Sensor A12 activo` | 3 | 2 | 8 |
| `""` | `""` | 0 | 0 | -1 |
| `" \t "` | `""` | 0 | 0 | -1 |
| `"7"` | `7` | 1 | 1 | 0 |
| `"A٣  B2"` | `A٣ B2` | 2 | 1 | 4 |
| `"uno,dos"` | `uno,dos` | 1 | 0 | -1 |

#### Ejecución

Guardar el bloque completo en un archivo local denominado `demo_registro.py` y ejecutar `python3 demo_registro.py` o `py demo_registro.py` en Windows. Cambiar el argumento de `mostrar_informe()` para comprobar cada fila. Las secuencias escapadas de las tablas representan los valores reales de Python.

<a id="ejercicios"></a>

## 3. Ejercicios prácticos

Resolver en orden y entregar enunciado, código fuente y resultados propios. Implementar funciones que retornen valores, salvo cuando se solicite expresamente presentación. Admitir cadenas `str`; no exigir comprobaciones de tipos adicionales. No utilizar expresiones regulares, diccionarios ni listas como estructuras de trabajo. Utilizar `split()` y `join()` únicamente donde se autoricen expresamente. En funciones de cálculo o transformación, retornar `None` cuando el contrato indique rechazo; comprobar `is None` antes de usar el resultado. Mostrar los diagnósticos desde el llamador. No confundir `None` con `""`, `0` o `False`. Cada fila representa una comprobación independiente; las comillas delimitan cadenas y no forman parte de sus valores. Registrar un caso adicional normal y uno de frontera por ejercicio.

#### 3.01 · Longitud y extremos

**Enunciado.** Definir `mostrar_extremos(texto)` para mostrar la longitud, el primer y el último carácter, separados por un espacio. Para una cadena vacía, mostrar únicamente `Cadena vacía`. Conservar los espacios originales.

**Orientación.** Comprobar la longitud antes de acceder a posiciones.

| Entrada | Salida esperada |
|---|---|
| `"Cuenca"` | `6 C a` |
| `"X"` | `1 X X` |
| `""` | `Cadena vacía` |

#### 3.02 · Normalización básica

**Enunciado.** Definir `normalizar_etiqueta(texto)` para eliminar espacios externos y convertir el resultado a mayúsculas. Conservar espacios interiores y signos. Retornar la cadena resultante.

| Entrada | Retorno esperado |
|---|---|
| `"  Aula  "` | `"AULA"` |
| `" a  b-2 "` | `"A  B-2"` |
| `"   "` | `""` |

#### 3.03 · Construir un nombre completo

**Enunciado.** Definir `nombre_completo(nombre, apellido, separador=" ")` para recortar los extremos de ambos campos y concatenarlos mediante el separador indicado. Retornar `None` si alguno de los campos queda vacío. Conservar la caja original.

| Llamada | Retorno esperado |
|---|---|
| `nombre_completo(" Ana ", "López")` | `"Ana López"` |
| `nombre_completo("Ana", "López", "-")` | `"Ana-López"` |
| `nombre_completo("", "López")` | `None` |

#### 3.04 · Sustituir y contar coincidencias

**Enunciado.** Definir `contar_coincidencias(texto, fragmento)` y `sustituir(texto, fragmento, nuevo, limite=-1)`. Utilizar `count()` y `replace()`, respectivamente. Contar coincidencias no superpuestas y distinguir mayúsculas. Retornar `None` si el fragmento es vacío. Admitir `-1` como sustitución ilimitada o un límite entero no negativo; rechazar otros límites.

| Texto, fragmento, nuevo, límite | Coincidencias | Retorno de sustitución |
|---|---:|---|
| `"sol sol", "sol", "luna", 1` | 2 | `"luna sol"` |
| `"aaaa", "aa", "X", -1` | 2 | `"XX"` |
| `"ABC", "a", "X", 0` | 0 | `"ABC"` |
| `"abc", "", "X", -1` | `None` | `None` |

#### 3.05 · Extraer segmentos

**Enunciado.** Definir `ocultar_codigo(texto)` para conservar los últimos cuatro caracteres y sustituir los anteriores por asteriscos. Si la longitud es menor o igual a cuatro, retornar el texto completo. Utilizar cortes, longitud y repetición.

| Entrada | Retorno esperado |
|---|---|
| `"AB123456"` | `"****3456"` |
| `"12345"` | `"*2345"` |
| `"A12"` | `"A12"` |
| `""` | `""` |

#### 3.06 · Conteo de vocales

**Enunciado.** Definir `contar_vocales(texto)` para contar exclusivamente `AEIOUaeiou` mediante un ciclo. No incluir vocales acentuadas ni utilizar una suma de llamadas a `count()`.

| Entrada | Retorno esperado |
|---|---:|
| `"Educacion"` | 5 |
| `"ÁÉÍóú"` | 0 |
| `"Aula"` | 3 |
| `""` | 0 |

#### 3.07 · Conteo de dígitos ASCII

**Enunciado.** Definir `contar_digitos_ascii(texto)` para contar los caracteres de `0` a `9` mediante un recorrido. No convertir el texto completo a entero ni admitir otros caracteres numéricos Unicode.

| Entrada | Retorno esperado |
|---|---:|
| `"A2B45"` | 3 |
| `"٣²5"` | 1 |
| `"abc"` | 0 |
| `""` | 0 |

#### 3.08 · Mostrar posiciones y consonantes

**Enunciado.** Definir `mostrar_posiciones(texto)` utilizando `for` con índices y `extraer_consonantes(texto)` utilizando `while`. Para la segunda función, admitir únicamente consonantes del alfabeto ASCII, conservar su caja y orden, y excluir dígitos, símbolos y letras no ASCII.

| Entrada | Posiciones mostradas, separadas por `/` | Consonantes retornadas |
|---|---|---|
| `"A2b"` | `0 A / 1 2 / 2 b` | `"b"` |
| `"Sol"` | `0 S / 1 o / 2 l` | `"Sl"` |
| `""` | Sin líneas | `""` |

#### 3.09 · Validar una cantidad textual

**Enunciado.** Definir `convertir_cantidad(texto, maximo=9999)` para admitir de uno a cuatro dígitos ASCII después de recortar extremos. Retornar el entero si pertenece a [0, maximo], o `None` en otro caso. Presuponer un máximo entero no negativo. Mostrar el diagnóstico desde el llamador.

| Llamada | Retorno esperado |
|---|---|
| `convertir_cantidad(" 0042 ")` | 42 |
| `convertir_cantidad("0")` | 0 |
| `convertir_cantidad("²")` | `None` |
| `convertir_cantidad("51", maximo=50)` | `None` |
| `convertir_cantidad("-1")` | `None` |

#### 3.10 · Cambiar el separador de un registro

**Enunciado.** Definir `cambiar_separador(texto, origen=",", destino="-")` mediante `split()` y `join()`. Admitir un separador de origen no vacío y conservar campos vacíos, espacios y orden. Retornar `None` si el separador de origen está vacío. No interpretar comillas ni escapes de CSV real.

| Llamada | Retorno esperado |
|---|---|
| `cambiar_separador("a,b,c,d")` | `"a-b-c-d"` |
| `cambiar_separador("a,,b,")` | `"a--b-"` |
| `cambiar_separador("a;b", origen=";", destino="/")` | `"a/b"` |
| `cambiar_separador("abc", origen="")` | `None` |

#### 3.11 · Inversión mediante recorrido

**Enunciado.** Definir `invertir(texto)` para retornar los puntos de código en orden inverso. Conservar mayúsculas, espacios y signos. No utilizar slicing inverso ni `reversed()`.

**Guía de construcción.** Inicializar un acumulador vacío, recorrer los caracteres, determinar en qué extremo incorporar cada uno y retornar al finalizar el recorrido.

| Entrada | Retorno esperado |
|---|---|
| `"sol"` | `"los"` |
| `"A b!"` | `"!b A"` |
| `"X"` | `"X"` |
| `""` | `""` |

#### 3.12 · Palíndromo

**Enunciado.** Definir `es_palindromo(texto)` para comprobar si el texto se lee igual en ambos sentidos después de eliminar únicamente espacios ASCII y convertir a minúsculas. Conservar tildes, puntuación y otros separadores. Considerar palíndromo el resultado vacío.

**Guía de construcción.** Separar normalización y comparación. Reutilizar una función de inversión o comparar posiciones opuestas.

| Entrada | Retorno esperado |
|---|---|
| `"Anita lava la tina"` | `True` |
| `"Aba!"` | `False` |
| `"aá"` | `False` |
| `"   "` | `True` |

#### 3.13 · Comprimir espacios

**Enunciado.** Definir `comprimir_espacios(texto)` para eliminar separadores externos y convertir cada grupo interno de espacios Unicode en un único espacio ASCII. Conservar los restantes caracteres.

**Guía de construcción.** Implementar una versión con recorrido y estado. Construir una segunda versión con `split()` y `join()` y comparar ambas salidas. Explicar por qué un único `replace("  ", " ")` no garantiza resolver grupos de cualquier longitud.

| Entrada | Retorno esperado |
|---|---|
| `"  uno   dos  tres "` | `"uno dos tres"` |
| `"A\t\nB"` | `"A B"` |
| `"   "` | `""` |

#### 3.14 · Máscara selectiva

**Enunciado.** Definir `enmascarar(texto)` para reemplazar cada vocal ASCII por `*`, conservando el resto de caracteres y su orden. No modificar tildes ni espacios.

**Guía de construcción.** Determinar qué carácter agregar al acumulador en cada iteración. Comprobar que la longitud del resultado coincida con la original.

| Entrada | Retorno esperado |
|---|---|
| `"programar"` | `"pr*gr*m*r"` |
| `"Aé 12"` | `"*é 12"` |
| `"xyz"` | `"xyz"` |
| `""` | `""` |

#### 3.15 · Iniciales de un nombre

**Enunciado.** Definir `obtener_iniciales(texto)` para retornar el primer carácter de cada grupo no vacío separado por espacios Unicode, convertido a mayúsculas. No incluir separadores en el resultado. Presuponer que los nombres contienen letras del alfabeto español y separadores.

**Guía de construcción.** Detectar el inicio de cada palabra mediante un estado booleano. Agregar la inicial únicamente cuando se produzca esa transición. No utilizar listas ni `split()`.

| Entrada | Retorno esperado |
|---|---|
| `"  ana maria torres "` | `"AMT"` |
| `"élena\tñusta"` | `"ÉÑ"` |
| `"Ana"` | `"A"` |
| `"  "` | `""` |

#### 3.16 · Validación básica de una clave

**Enunciado.** Definir `validar_clave(texto)` para retornar un booleano. Exigir al menos ocho puntos de código, una letra mayúscula ASCII, una minúscula ASCII y un dígito ASCII. Rechazar cualquier carácter reconocido por `isspace()`. Admitir otros símbolos y caracteres Unicode, pero no utilizarlos para satisfacer los tres requisitos ASCII. No recortar la entrada.

Esta regla es una simulación de validación, no una política completa de seguridad ni una recomendación para almacenar contraseñas.

| Entrada | Retorno esperado |
|---|---|
| `"Clave123"` | `True` |
| `"clave123"` | `False` |
| `"Clave12"` | `False` |
| `"Clave 123"` | `False` |
| `"Ábcdefg1"` | `False` |
| `"Abcdefg٣"` | `False` |

#### 3.17 · Grupos de caracteres consecutivos

**Enunciado.** Definir `contar_grupos_digitos(texto)` para contar grupos máximos de uno o más dígitos ASCII consecutivos. Una letra, un símbolo, un espacio o un dígito no ASCII interrumpe el grupo. Retornar cero si no existen grupos. Diseñar una estrategia que no requiera almacenar los grupos.

| Entrada | Retorno esperado |
|---|---:|
| `"AB12-C003D7"` | 3 |
| `"12345"` | 1 |
| `"1٣2"` | 2 |
| `"ABC"` | 0 |
| `""` | 0 |

#### 3.18 · Validar y normalizar una referencia

**Enunciado.** Definir `normalizar_referencia(texto)` para aceptar referencias con exactamente dos letras ASCII, un guion y cuatro dígitos ASCII. Eliminar espacios externos, validar todas las posiciones y retornar la referencia en mayúsculas. Retornar `None` ante cualquier incumplimiento y mostrar `Referencia inválida` desde el código llamador. Conservar ceros iniciales y no aceptar separadores internos adicionales.

| Entrada | Resultado esperado o diagnóstico mostrado |
|---|---|
| `" ab-0042 "` | `"AB-0042"` |
| `"AZ-0000"` | `"AZ-0000"` |
| `"A1-1234"` | `Referencia inválida` |
| `"AB-12٣4"` | `Referencia inválida` |
| `"AB-12345"` | `Referencia inválida` |

#### 3.19 · Comprimir repeticiones consecutivas

**Enunciado.** Definir `comprimir_repeticiones(texto)` para representar cada grupo máximo de caracteres iguales mediante el carácter seguido de su cantidad decimal, incluso cuando la cantidad sea uno. Admitir exclusivamente letras ASCII sin distinguirlas como equivalentes por caja: `A` y `a` son caracteres diferentes. Retornar vacío para una entrada vacía. Retornar `None` cuando exista otro carácter y mostrar `Carácter inválido` desde el código llamador.

No utilizar listas, diccionarios ni `count()` para sustituir el procesamiento de grupos consecutivos. Justificar el tratamiento del último grupo.

| Entrada | Resultado esperado o diagnóstico mostrado |
|---|---|
| `"AAAbbC"` | `"A3b2C1"` |
| `"AaA"` | `"A1a1A1"` |
| `"aaaaaaaaaaaa"` | `"a12"` |
| `""` | `""` |
| `"A2"` | `Carácter inválido` |

#### 3.20 · Analizar un registro de texto

**Enunciado.** Procesar un registro con formato `NOMBRE;CODIGO`, sin utilizar listas ni `split()`. Exigir exactamente un punto y coma. Recortar espacios externos de ambos campos. El nombre debe contener al menos una letra y admitir únicamente letras Unicode según `isalpha()` y espacios ASCII interiores. El código debe contener exactamente cuatro dígitos ASCII. Normalizar el nombre comprimiendo los espacios ASCII internos y convirtiéndolo a mayúsculas. Conservar el código como texto.

Definir funciones independientes para validar el nombre, validar el código y procesar el registro. Retornar `NOMBRE | CODIGO`. Retornar `None` si el registro es inválido. Definir una función `diagnosticar_registro(texto)` que retorne `None` para registros válidos o el mensaje correspondiente, en orden de prioridad: `Separador inválido`, `Nombre inválido`, `Código inválido`. Mostrar el diagnóstico desde el código llamador cuando el procesamiento retorne `None`. No eliminar signos para convertir entradas inválidas en válidas.

| Entrada | Resultado esperado o diagnóstico mostrado |
|---|---|
| `" ana  maría ; 0042 "` | `"ANA MARÍA \| 0042"` |
| `"Ana;1234;"` | `Separador inválido` |
| `";1234"` | `Nombre inválido` |
| `"Ana2;1234"` | `Nombre inválido` |
| `"Ana;12٣4"` | `Código inválido` |
| `"Ana;0000"` | `"ANA \| 0000"` |

<a id="pc"></a>

## 4. PC3.06 · Práctica de clase

### Contexto y enunciado

Un sistema de registro utiliza identificadores breves para reconocer recursos. Los códigos pueden ingresarse con diferencias de caja o espacios externos. Antes de almacenarlos, es necesario verificar que cumplan un formato común y producir una representación uniforme, sin aceptar caracteres no autorizados.

Implementar `analizar_codigo(texto)` para recibir una cadena, eliminar espacios externos, comprobar sus reglas y retornar el código en mayúsculas cuando sea válido. Retornar `None` cuando el código sea inválido. Obtener el mensaje exacto mediante una función de diagnóstico independiente. Separar la validación de la presentación de resultados.

### Requisitos funcionales y contrato

- Recibir una cadena `str`, incluyendo la posibilidad de que esté vacía.
- Eliminar espacios externos mediante `strip()`; conservar los internos para validarlos.
- Exigir entre tres y ocho caracteres, ambos límites incluidos, después del recorte.
- Admitir exclusivamente letras ASCII `A-Z`, `a-z` y dígitos ASCII `0-9`.
- Exigir al menos una letra y al menos un dígito, en cualquier orden.
- Rechazar símbolos, espacios internos, tildes y caracteres Unicode no ASCII.
- Validar el repertorio antes de convertir a mayúsculas.
- Retornar la versión en mayúsculas, sin imprimir dentro de la función de análisis.
- Definir `diagnosticar_codigo(texto)` para retornar el primer mensaje de incumplimiento según la prioridad establecida, o `None` cuando el código sea válido.
- Reutilizar `diagnosticar_codigo` desde `analizar_codigo` para evitar duplicar las reglas.
- Definir `mostrar_resultado(texto)` para invocar `analizar_codigo`, comprobar su retorno y mostrar el código normalizado o el diagnóstico correspondiente. Finalizar mediante `return` después de mostrar un error.
- Leer una cadena con `input()` e invocar la función de presentación una sola vez.

| Función | Entrada | Retorno o efecto |
|---|---|---|
| `diagnosticar_codigo` | Cadena original | Mensaje de error o `None` si es válida. |
| `analizar_codigo` | Cadena original | Código normalizado o `None` si es inválida. |
| `mostrar_resultado` | Cadena original | Mostrar exactamente una línea; retornar `None`. |

El significado de `None` depende del contrato de cada función: ausencia de error en el diagnóstico y ausencia de código válido en el análisis. La presentación puede volver a invocar el diagnóstico únicamente si el análisis retorna `None`; las reglas permanecen centralizadas.

### Prioridad de errores

| Prioridad | Incumplimiento | Mensaje exacto |
|---:|---|---|
| 1 | Longitud fuera de [3,8] después del recorte | `longitud inválida` |
| 2 | Existencia de un carácter no permitido | `carácter inválido` |
| 3 | Ausencia de letras ASCII | `falta letra` |
| 4 | Ausencia de dígitos ASCII | `falta dígito` |

Si una entrada incumple varias reglas, comunicar únicamente la de mayor prioridad. Por ejemplo, `"á1"` tiene longitud insuficiente y contiene un carácter inválido; comunicar `longitud inválida`.

### Restricciones de implementación

Resolver en Python para esta versión del material. Aplicar funciones, condiciones, ciclos, contadores o indicadores booleanos y métodos de cadenas estudiados. No utilizar expresiones regulares, listas, diccionarios, bibliotecas de validación ni manejo de excepciones. No convertir todo el código a entero. No eliminar caracteres internos para corregir automáticamente el formato. Mantener el nombre `analizar_codigo` y justificar la descomposición elegida.

### Casos de aceptación

| Entrada original | Resultado esperado |
|---|---|
| `"  ab3  "` | `AB3` |
| `"abc"` | `falta dígito` |
| `"123"` | `falta letra` |
| `"a 1"` | `carácter inválido` |
| `"a1"` | `longitud inválida` |
| `"á12"` | `carácter inválido` |
| `"1a2"` | `1A2` |
| `"a1234567"` | `A1234567` |
| `"a12345678"` | `longitud inválida` |
| `""` | `longitud inválida` |
| `"   "` | `longitud inválida` |
| `"a٣2"` | `carácter inválido` |
| `"ß12"` | `carácter inválido` |
| `"á1"` | `longitud inválida` |
| `"12-"` | `carácter inválido` |
| `"\tab3\n"` | `AB3` |

Las filas muestran la salida de presentación. Para las entradas inválidas, `analizar_codigo()` retorna `None` y `diagnosticar_codigo()` retorna el mensaje de la tabla. Para las válidas, el análisis retorna el código y el diagnóstico retorna `None`. Ejecutar cada caso de manera independiente.

### Entregables y evidencias

Crear una carpeta personal `PC3.06` separada de las demostraciones. Guardar la implementación en `solucion.py`. Registrar el contrato, la descomposición y los resultados de las comprobaciones. Ejecutar `python3 solucion.py` desde dicha carpeta o `py solucion.py` en Windows. Para entradas por teclado, guardar casos en `casos/entrada-01.txt` y utilizar redirección con `python3 solucion.py < casos/entrada-01.txt` en una terminal compatible, como Bash o CMD con el comando de Python correspondiente. Para funciones, crear llamadas con los datos exactos de la tabla; utilizar llamadas directas para casos que contengan saltos de línea.

- Registrar `evidencias/PC3.06.md` con comandos, versión real, entradas, resultados esperados, resultados reales y explicación.
- Crear un commit funcional como `feat(pc3.06): implementar-regla-principal`.
- Obtener el hash real con `git rev-parse HEAD` y anotarlo en la evidencia.
- Revisar el cambio mediante `git show HASH` y comparar avances mediante `git diff HASH_ANTERIOR HASH_ACTUAL`. Sustituir los marcadores por hashes reales.
- Agregar una prueba de frontera distinta de las incluidas y justificar qué error detectaría.

No se requiere proyecto acumulativo ni rúbrica individual de esta PC.

<a id="esencial"></a>

## Lo esencial

- `str` representa una secuencia Unicode inmutable; `len()` cuenta puntos de código, no necesariamente unidades visuales ni bytes.
- La indexación comienza en cero; los cortes excluyen el límite final y admiten pasos positivos o negativos.
- Las transformaciones retornan valores; conservar el resultado de los métodos cuando se necesite utilizarlo.
- Comparar igualdad, buscar una subcadena y validar un formato completo son operaciones distintas.
- `strip()` elimina separadores externos; `replace()` sustituye subcadenas; `split()` y `join()` separan y reúnen fragmentos.
- Los métodos de clasificación Unicode no equivalen a restricciones ASCII.
- Los recorridos directos permiten procesar valores; los recorridos por índices permiten trabajar con posiciones.
- Utilizar contadores, acumuladores e indicadores de estado para analizar y construir texto.
- Definir el repertorio, la normalización admitida, la longitud, las reglas estructurales y la prioridad de errores antes de implementar validaciones.
- Probar cadenas vacías, límites exactos, separadores repetidos, caracteres Unicode y combinaciones de errores.
- Separar transformación, validación y presentación mediante funciones con responsabilidades precisas.

<a id="referencias"></a>

## Referencias técnicas

- [Tutorial oficial de Python 3.14](https://docs.python.org/3.14/tutorial/).
- [Python: texto y cadenas](https://docs.python.org/3.14/tutorial/introduction.html#text).
- [Python: tipo de secuencia de texto, str](https://docs.python.org/3.14/library/stdtypes.html#text-sequence-type-str).
- [Python: métodos de cadenas](https://docs.python.org/3.14/library/stdtypes.html#string-methods).
- [Python: Unicode HOWTO](https://docs.python.org/3.14/howto/unicode.html).
- [Python: funciones incorporadas](https://docs.python.org/3.14/library/functions.html).
- [Biblioteca estándar de Python](https://docs.python.org/3.14/library/).

[Anterior: Funciones](../../3.05-funciones/python/material.md) · [Siguiente: Listas](../../3.07-listas/python/material.md)
