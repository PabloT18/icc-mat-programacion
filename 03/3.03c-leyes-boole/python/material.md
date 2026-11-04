# Programación

![UPS · Carrera de Computación](../../../assets/logos/ups-computacion.png)

## 3.03c · Leyes de Boole aplicadas a condiciones · Python

**Universidad Politécnica Salesiana** · Computación · Cuenca  
**Unidad 3:** Lenguaje de Programación  
**Docente:** Ing. Pablo Torres, Mgtr.  
**Contacto:** ptorresp@ups.edu.ec



## Descripción general

Aplicar el álgebra de la Unidad 1 a la revisión de condiciones Python. En lugar de repetir únicamente las tablas, identificar redundancias, transformar expresiones paso a paso y comprobar que la decisión y sus mensajes se conservan.

**Prerrequisitos:** dominar `if`, `elif`, `else`, comparaciones y operadores `and`, `or`, `not`. Usar A, B y C como booleanos estables, ya calculados, sin efectos secundarios.



## Índice

- [Fundamento y leyes](#concepto-1)
- [Reducciones guiadas](#demostracion)
- [Ejercicios prácticos](#ejercicios)
- [Práctica de clase](#pc)
- [Lo esencial](#esencial)

<a id="concepto-1"></a>

## 1. Conceptos y leyes

### 1.1 Qué significa simplificar

Dos expresiones booleanas son equivalentes si producen el mismo valor para todas las asignaciones admitidas. Una coincidencia con A verdadero no demuestra equivalencia. Para dos variables independientes, revisar cuatro combinaciones; para tres, ocho. Un solo contraejemplo basta para refutar una equivalencia propuesta.

Usar `≡` para indicar equivalencia matemática. En Python, comparar resultados con `==` y agrupar cada expresión. No confundir el operador de comparación con la asignación `=`.

```python
A = False
B = True
original = not (A and B)
transformada = (not A) or (not B)
print(original, transformada, original == transformada)
```

**Salida esperada:** `True True True`. Esta ejecución comprueba una asignación; todavía faltan las otras tres para verificar la tabla completa.

Distinguir tres tareas: simplificar una expresión conservando su valor, corregir una regla que no cumple el requisito y cambiar una política por una nueva. Solo la primera es una transformación equivalente. Cambiar mensajes o criterios durante una simplificación puede alterar el comportamiento observable.

**Convención.** En las fórmulas siguientes, A, B y C son booleanos. No aplicar directamente todas las sustituciones como igualdades de objetos a valores arbitrarios: `not not "texto"` produce `True`, no la cadena original. Antes de simplificar, fijar el dominio y comprobar que las condiciones pueden evaluarse sin errores.

### 1.2 Ley de Identidad

![Referencia de la ley de Identidad](../assets/3.l1.png)

**Concepto.** Combinar una proposición con el elemento neutro de la operación: verdadero para conjunción y falso para disyunción. El resultado depende solo de la proposición original.

| Expresión | Equivalente |
|---|---|
| `A and True` | `A` |
| `A or False` | `A` |

**Ejemplo en Python.** Calcular ambas formas sobre los mismos datos antes de modificar una decisión.

```python
activo = True
original = activo and True
simplificada = activo
print(original, simplificada, original == simplificada)
```

**Salida esperada:** `True True True`.

**Aplicación y límites.** Eliminar constantes neutras que no añaden requisitos. No confundir una constante True con una variable que hoy contiene True pero podría cambiar.

### 1.3 Ley de Dominación

![Referencia de la ley de Dominación](../assets/3.l2.png)

**Concepto.** Reconocer un operando que determina el resultado: falso domina la conjunción y verdadero domina la disyunción.

| Expresión | Equivalente |
|---|---|
| `A and False` | `False` |
| `A or True` | `True` |

**Ejemplo en Python.** Calcular ambas formas sobre los mismos datos antes de modificar una decisión.

```python
autorizado = True
original = autorizado and False
simplificada = False
print(original, simplificada, original == simplificada)
```

**Salida esperada:** `False False True`.

**Aplicación y límites.** Detectar decisiones constantes. Una rama siempre verdadera o falsa puede ser intencional durante una prueba; revisar el requisito antes de eliminarla. La ley no autoriza borrar operaciones previas con efectos.

### 1.4 Ley de Idempotencia

![Referencia de la ley de Idempotencia](../assets/3.l3.png)

**Concepto.** Repetir la misma proposición con el mismo operador no aporta una condición nueva. El resultado sigue siendo el valor original.

| Expresión | Equivalente |
|---|---|
| `A and A` | `A` |
| `A or A` | `A` |

**Ejemplo en Python.** Calcular ambas formas sobre los mismos datos antes de modificar una decisión.

```python
nota = 8
original = nota >= 7 and nota >= 7
simplificada = nota >= 7
print(original, simplificada, original == simplificada)
```

**Salida esperada:** `True True True`.

**Aplicación y límites.** Eliminar una comprobación duplicada, siempre que represente la misma proposición estable. Dos lecturas de un sensor no son necesariamente la misma observación.

### 1.5 Ley de Complemento

![Referencia de la ley de Complemento](../assets/3.l4.png)

**Concepto.** Combinar una proposición con su negación exacta. La conjunción es una contradicción y la disyunción es una tautología.

| Expresión | Equivalente |
|---|---|
| `A and (not A)` | `False` |
| `A or (not A)` | `True` |

**Ejemplo en Python.** Calcular ambas formas sobre los mismos datos antes de modificar una decisión.

```python
edad = 20
original = edad >= 18 and not (edad >= 18)
simplificada = False
print(original, simplificada, original == simplificada)
```

**Salida esperada:** `False False True`.

**Aplicación y límites.** Detectar requisitos imposibles o filtros que siempre aceptan. No asumir que una tautología demuestra un hecho externo, como que una persona existe en una base de datos.

### 1.6 Ley de Distributiva

![Referencia de la ley de Distributiva](../assets/3.l5.png)

**Concepto.** Expandir una operación sobre otra o factorizar una proposición común. Usar la forma que exprese mejor qué requisito es obligatorio y cuáles son alternativas.

| Expresión | Equivalente |
|---|---|
| `A and (B or C)` | `(A and B) or (A and C)` |
| `A or (B and C)` | `(A or B) and (A or C)` |

**Ejemplo en Python.** Calcular ambas formas sobre los mismos datos antes de modificar una decisión.

```python
activo = True
web = False
app = True
original = (activo and web) or (activo and app)
simplificada = activo and (web or app)
print(original, simplificada, original == simplificada)
```

**Salida esperada:** `True True True`.

**Aplicación y límites.** Factorizar activo para señalar que ambas rutas requieren una cuenta activa. Expandir no siempre simplifica: puede duplicar condiciones y dificultar el mantenimiento.

### 1.7 Ley de Doble negación

![Referencia de la ley de Doble negación](../assets/3.l6.png)

**Concepto.** Negar dos veces un booleano recupera su valor inicial. Eliminar ambas negaciones sin intercambiar las acciones de las ramas.

| Expresión | Equivalente |
|---|---|
| `not (not A)` | `A` |

**Ejemplo en Python.** Calcular ambas formas sobre los mismos datos antes de modificar una decisión.

```python
bloqueado = False
original = not (not bloqueado)
simplificada = bloqueado
print(original, simplificada, original == simplificada)
```

**Salida esperada:** `False False True`.

**Aplicación y límites.** Mantener los mismos mensajes antes y después. Simplificar una condición no significa corregir automáticamente una política mal formulada.

### 1.8 Ley de Conmutativa

![Referencia de la ley de Conmutativa](../assets/3.l7.png)

**Concepto.** Intercambiar las proposiciones de una conjunción o disyunción sin cambiar la tabla de verdad. Diferenciar esa equivalencia lógica del orden de evaluación en el programa.

| Expresión | Equivalente |
|---|---|
| `A and B` | `B and A` |
| `A or B` | `B or A` |

**Ejemplo en Python.** Calcular ambas formas sobre los mismos datos antes de modificar una decisión.

```python
licencia = True
edad = 20
original = licencia and edad >= 18
simplificada = edad >= 18 and licencia
print(original, simplificada, original == simplificada)
```

**Salida esperada:** `True True True`.

**Aplicación y límites.** Aplicar a comparaciones independientes y seguras. No mover una división antes de la validación de su divisor. La equivalencia booleana no garantiza que dos programas tengan las mismas excepciones.

### 1.9 Ley de Asociativa

![Referencia de la ley de Asociativa](../assets/3.l8.png)

**Concepto.** Cambiar la agrupación de tres proposiciones cuando se repite el mismo operador. No cambiar el orden de las proposiciones ni mezclar operadores bajo esta ley.

| Expresión | Equivalente |
|---|---|
| `(A and B) and C` | `A and (B and C)` |
| `(A or B) or C` | `A or (B or C)` |

**Ejemplo en Python.** Calcular ambas formas sobre los mismos datos antes de modificar una decisión.

```python
identidad = True
inscrito = True
solvente = False
original = (identidad and inscrito) and solvente
simplificada = identidad and (inscrito and solvente)
print(original, simplificada, original == simplificada)
```

**Salida esperada:** `False False True`.

**Aplicación y límites.** Aplanar una cadena homogénea si mejora la lectura. No justificar A and (B or C) = (A and B) or C con asociatividad: allí aparecen operadores diferentes.

### 1.10 Ley de De Morgan

![Referencia de la ley de De Morgan](../assets/3.l9.png)

**Concepto.** Negar una expresión compuesta cambiando conjunción por disyunción o viceversa y negando cada proposición. Conservar el alcance completo de la negación.

| Expresión | Equivalente |
|---|---|
| `not (A and B)` | `(not A) or (not B)` |
| `not (A or B)` | `(not A) and (not B)` |

**Ejemplo en Python.** Calcular ambas formas sobre los mismos datos antes de modificar una decisión.

```python
cuenta = True
verificado = False
original = not (cuenta and verificado)
simplificada = not cuenta or not verificado
print(original, simplificada, original == simplificada)
```

**Salida esperada:** `True True True`.

**Aplicación y límites.** Expresar por qué falla un requisito compuesto. No negar únicamente el primer operando ni mantener el mismo operador. Elegir entre forma agrupada y distribuida según la claridad del requisito.

### 1.11 Ley de Absorción

![Referencia de la ley de Absorción](../assets/3.l10.png)

**Concepto.** Eliminar una alternativa redundante que ya está cubierta por una condición más general. En estas formas, el resultado depende solo de A.

| Expresión | Equivalente |
|---|---|
| `A or (A and B)` | `A` |
| `A and (A or B)` | `A` |

**Ejemplo en Python.** Calcular ambas formas sobre los mismos datos antes de modificar una decisión.

```python
premium = True
cupon = False
original = premium or (premium and cupon)
simplificada = premium
print(original, simplificada, original == simplificada)
```

**Salida esperada:** `True True True`.

**Aplicación y límites.** Si premium basta, añadir premium y cupón como alternativa no amplía los casos aceptados. Revisar si la regla pretendida era otra antes de considerar la redundancia un error de implementación.

![Referencia adicional de absorción](../assets/3.4.png)

### 1.12 Equivalencia de condiciones frente a equivalencia de programas

No eliminar ni reordenar automáticamente operaciones que lean datos, modifiquen estado o puedan fallar. Una tabla booleana presupone que sus variables ya tienen valor; una expresión del programa puede calcularlo mediante operaciones con precondiciones.

```python
divisor = 0
seguro = divisor != 0 and 12 / divisor > 2
print(seguro)
```

**Salida esperada:** `False`. La conmutación conceptual no autoriza evaluar primero `12 / divisor > 2`: esa evaluación produciría `ZeroDivisionError` para estos datos. Conservar primero la protección.

Tampoco convertir `input() == "si" or input() == "si"` en una sola lectura por idempotencia: las dos llamadas pueden recibir respuestas distintas. En este documento, practicar las leyes con proposiciones almacenadas y comparaciones de datos que no cambien durante la evaluación.

**Negación y precedencia.** Distinguir `(not A) == False` de `not (A == False)` en su agrupación. Python interpreta `not A == False` como la segunda. Aunque esas dos expresiones coinciden para A booleano, no razonar sobre su sintaxis como si `not` tuviera mayor precedencia que `==`. Escribir directamente A cuando el contrato sea booleano y se quiera comprobar A.

<a id="demostracion"></a>

## 2. Demostraciones de reducción

![Referencia de combinación de leyes](../assets/3.3.png)

### 2.1 Disponibilidad: cuatro pasos

**Problema.** Reducir `not (not A) and not (B and not B)`, donde A significa «en stock» y B «retirado». Analizar la expresión recibida antes de decidir si representa la política deseada.

| Paso | Expresión | Justificación |
|---|---|---|
| 0 | `not (not A) and not (B and not B)` | Expresión inicial |
| 1 | `A and not (B and not B)` | Doble negación sobre A |
| 2 | `A and not False` | Complemento: B y su negación |
| 3 | `A and True` | Negación de False |
| 4 | `A` | Identidad |

**Interpretación.** La expresión original no impide aceptar un producto retirado: B se elimina por contradicción. Si el requisito exigiera «en stock y no retirado», la política correcta sería `A and not B`; ese cambio sería una corrección del requisito implementado, no una simplificación equivalente de la expresión inicial.

```python
en_stock = True
retirado = True
original = not (not en_stock) and not (retirado and not retirado)
simplificada = en_stock
print(original, simplificada)
```

**Salida esperada:** `True True`. El caso con retirado verdadero hace visible el problema de la política original.

### 2.2 Acceso por web o aplicación

**Problema.** Factorizar una condición repetida. A representa cuenta activa, B acceso web y C acceso por aplicación.

| Paso | Expresión | Ley |
|---|---|---|
| 0 | `(A and B) or (A and C) or (A and B)` | Inicial |
| 1 | `((A and B) or (A and B)) or (A and C)` | Asociativa y conmutativa |
| 2 | `(A and B) or (A and C)` | Idempotencia |
| 3 | `A and (B or C)` | Distributiva en sentido de factorización |

```python
activa = True
web = False
app = True
original = (activa and web) or (activa and app) or (activa and web)
simplificada = activa and (web or app)
print(original == simplificada)
if simplificada:
    print("Acceso concedido")
else:
    print("Acceso denegado")
```

**Salida esperada:** `True` y `Acceso concedido`, en líneas separadas.

| A | B | C | Original | Simplificada |
|---|---|---|---|---|
| False | False | False | False | False |
| False | False | True | False | False |
| False | True | False | False | False |
| False | True | True | False | False |
| True | False | False | False | False |
| True | False | True | True | True |
| True | True | False | True | True |
| True | True | True | True | True |

La tabla verifica toda la combinación de los tres booleanos. No demuestra que una cuenta real esté activa ni que un sistema de autenticación sea seguro; verifica únicamente la equivalencia de esta regla.

### 2.3 Despacho: De Morgan y absorción

Definir A como dirección válida, B como pago confirmado y C como cobertura disponible. Reducir la siguiente condición sin cambiar su significado.

| Paso | Expresión | Ley |
|---|---|---|
| 0 | `not (not A or not B) and (C or (C and B))` | Inicial |
| 1 | `(not (not A) and not (not B)) and (C or (C and B))` | De Morgan |
| 2 | `(A and B) and (C or (C and B))` | Doble negación |
| 3 | `(A and B) and C` | Absorción |
| 4 | `A and B and C` | Asociativa |

```python
direccion = True
pago = True
cobertura = False
original = not (not direccion or not pago) and (cobertura or (cobertura and pago))
simplificada = direccion and pago and cobertura
print(original, simplificada)
```

**Salida esperada:** `False False`. Conservar la falta de cobertura como causa de rechazo.

### 2.4 Conservar los mensajes al simplificar

```python
bloqueado = False
if not (not bloqueado):
    print("Bloqueado")
else:
    print("Disponible")
```

Sustituir únicamente la condición:

```python
bloqueado = False
if bloqueado:
    print("Bloqueado")
else:
    print("Disponible")
```

**Salida esperada en ambos:** `Disponible`. Cambiar el texto de las ramas durante la transformación rompería la equivalencia del programa aun si la nueva condición fuera equivalente.

**Ejecución y comprobación.** Guardar cada bloque completo en un archivo y ejecutar `python3 ejemplo.py`. Modificar una asignación por vez. Para dos booleanos, ejecutar cuatro combinaciones; para tres, ocho. Comparar condición original, simplificada y salida final. No exigir implementar bucles para esta verificación manual.

<a id="ejercicios"></a>

## 3. Ejercicios prácticos

En todos los ejercicios, considerar booleanos estables. Entregar expresión original, pasos con nombre de la ley, resultado propuesto y verificación sobre todas las combinaciones. No sustituir la justificación por una sola ejecución favorable. Mantener los mensajes de cualquier programa que se transforme.

### 3.1 Aplicar una ley

| Código | Contexto y expresión por transformar | Trabajo solicitado |
|---|---|---|
| S01 | Asistencia: `presente and True` | Reducir y comprobar ambos valores |
| S02 | Sensor: `not (not alarma)` | Eliminar negaciones y conservar el significado |
| S03 | Turno: `disponible or False` | Identificar el elemento neutro |
| S04 | Inventario: `stock and stock` | Eliminar la condición duplicada |
| S05 | Filtro: `habilitado and not habilitado` | Determinar si alguna entrada permite pasar |
| S06 | Registro: `registrado or not registrado` | Determinar si el filtro selecciona realmente |
| S07 | Rechazo: `not (cuenta and verificado)` | Distribuir la negación |
| S08 | Día hábil: `not (fin_semana or feriado)` | Expresar ambos requisitos en forma negativa |
| S09 | Catálogo: `premium or (premium and cupon)` | Detectar la alternativa redundante |
| S10 | Conexión: `(activa and web) or (activa and app)` | Factorizar un requisito común |

### 3.2 Combinar varias leyes

Resolver sin entregar únicamente el resultado final. Utilizar A, B y C con los significados indicados.

| Código | Significado | Expresión inicial |
|---|---|---|
| C01 | A: identidad; B: saldo | `not (not A) and (B or False)` |
| C02 | A: alerta; B: mantenimiento | `(A and B) or (A and not B)` |
| C03 | A: formulario válido; B: captcha | `(A or B) and (A or not B)` |
| C04 | A: reserva; B: pago | `not (not A or not B) or (A and B)` |
| C05 | A: activo; B: web; C: app | `(A and B) or (A and C) or (A and B)` |
| C06 | A: sesión; B: dispositivo | `A and (A or B) and True` |
| C07 | A: autorizado; B: bloqueado; C: revisión | `not ((not A) or (B and C))` |
| C08 | A: control; B: excepción | `(A or True) and (B or False)` |

Para C02 y C03, construir las cuatro filas. Para C05 y C07, construir ocho. En C07, no asumir que toda reducción termina en una sola variable: buscar una forma clara y equivalente.

### 3.3 Analizar límites y requisitos

1. **Contraejemplo.** Comparar `A or (B and C)` con `(A or B) and C`. Encontrar una asignación que produzca resultados distintos y explicar qué requisito se vuelve obligatorio.
2. **Orden seguro.** Analizar la propuesta de cambiar `divisor != 0 and 10 / divisor > 1` por su conmutación. Probar divisor cero y justificar por qué la tabla booleana no basta para aprobar el cambio.
3. **Política y simplificación.** Una regla pretende exigir cuenta activa y no bloqueada, pero contiene `activa or (activa and not bloqueada)`. Simplificarla, identificar la diferencia respecto al requisito y entregar por separado la corrección de la política.
4. **Dominio.** Comparar el tipo y valor de `not not "UPS"` con `"UPS"`. Explicar por qué la doble negación no conserva el objeto original si no es booleano.
5. **Diagnóstico.** Una cadena informa primero Cuenta inactiva y después Factor faltante. Explicar qué información se pierde al reemplazarla por una decisión binaria con `activa and factor`, aunque acepte los mismos casos.

<a id="pc"></a>

## 4. PC3.03c · Revisar una política redundante

Definir A: cuenta activa; B: dispositivo conocido; C: segundo factor confirmado; D: cuenta bloqueada. Revisar la condición recibida:

```text
((A and B) or (A and C) or (A and B)) and not (D or False)
```

La política debe exigir cuenta activa, ausencia de bloqueo y al menos un medio de verificación. Reducir la condición con leyes, implementar ambas versiones con las mismas cuatro variables booleanas y mostrar Permitido o Denegado sin cambiar los mensajes. Leer cuatro líneas `si` o `no`, en el orden A, B, C, D; garantizar vocabulario válido.

| A | B | C | D | Salida esperada |
|---|---|---|---|---|
| False | True | True | False | Denegado |
| True | False | False | False | Denegado |
| True | True | False | False | Permitido |
| True | False | True | False | Permitido |
| True | True | True | True | Denegado |



<a id="esencial"></a>

## Lo esencial

- Fijar el significado y dominio de cada proposición antes de operar.
- Nombrar la ley aplicada en cada transformación.
- Verificar equivalencia para todas las asignaciones admitidas.
- Conservar salidas, orden seguro y efectos observables del programa.
- Distinguir simplificación equivalente de corrección de una política.

## Referencias técnicas

- [Python: operaciones booleanas](https://docs.python.org/3/reference/expressions.html#boolean-operations).
- [Python: comparaciones y precedencia](https://docs.python.org/3/reference/expressions.html#operator-precedence).
- Material de Álgebra de Boole de la Unidad 1: fundamento conceptual previo del curso.


