# Programación

![UPS · Carrera de Computación](../../../assets/logos/ups-computacion.png)

## 3.03b · Operadores lógicos y condiciones compuestas · Python

**Universidad Politécnica Salesiana** · Computación · Cuenca  
**Unidad 3:** Lenguaje de Programación  
**Docente:** Ing. Pablo Torres, Mgtr.  
**Contacto:** ptorresp@ups.edu.ec



## Descripción general

Profundizar en la construcción de condiciones dentro de `if`, `elif` y `else`. Partir de decisiones simples ya estudiadas y combinar requisitos, alternativas y exclusiones sin perder el significado del problema. Interpretar este documento como un subtema editorial de 3.03, no como una nueva unidad curricular.

**Prerrequisitos:** manejar variables, comparaciones, entrada y salida, conversión numérica y selección condicional. Trabajar con valores booleanos explícitos antes de estudiar valores de verdad de otros tipos.

![Referencia conceptual de operadores lógicos](../assets/2-0-operadores.png)

## Índice

- [Conceptos y ejemplos](#concepto-1)
- [Demostraciones guiadas](#demostracion)
- [Ejercicios prácticos](#ejercicios)
- [Práctica de clase](#pc)
- [Lo esencial](#esencial)

<a id="concepto-1"></a>

## 1. Conceptos y ejemplos

### 1.1 De una comparación a una condición compuesta

Una comparación relaciona valores y produce un booleano. Una condición compuesta combina resultados lógicos. Distinguir el dato, la proposición que se formula sobre él y el resultado de esa proposición.

```python
edad = 19
licencia = True
es_mayor = edad >= 18
puede_conducir = es_mayor and licencia
print(es_mayor, puede_conducir)
```

**Salida esperada:** `True True`. Interpretar esta regla como una simulación del ejercicio, no como una especificación legal completa.

| Elemento | Ejemplo | Función |
|---|---|---|
| Dato | `edad = 19` | Guardar un valor |
| Comparación | `edad >= 18` | Obtener verdadero o falso |
| Variable booleana | `es_mayor` | Nombrar una proposición |
| Composición | `es_mayor and licencia` | Combinar requisitos |
| Decisión | `if puede_conducir:` | Seleccionar un bloque |

No usar `=` para comparar. Tampoco escribir `True` o `False` entre comillas: `"False"` es texto y tiene valor de verdad verdadero por ser una cadena no vacía.

### 1.2 Conjunción: `and`

**Definición.** Exigir que ambas proposiciones sean verdaderas. Si cualquiera falla, la conjunción es falsa. Al combinar más requisitos, exigir que se cumplan todos.

![Flujo de la conjunción](../assets/2-1-andflujo.png)

| A | B | A and B |
|---|---|---|
| False | False | False |
| False | True | False |
| True | False | False |
| True | True | True |

**Aplicación.** Representar un intervalo cerrado mediante dos límites simultáneos. El valor debe ser suficientemente grande y suficientemente pequeño.

```python
numero = 100
dentro = numero >= 1 and numero <= 100
if dentro:
    print("Dentro")
else:
    print("Fuera")
```

**Salida esperada:** `Dentro`. Probar 0, 1, 100 y 101 para revisar ambas fronteras. Escribir también `1 <= numero <= 100` cuando convenga expresar el intervalo directamente. Las comparaciones encadenadas son una construcción de Python; no trasladarlas literalmente a todos los lenguajes.

**Error frecuente.** Usar `numero >= 1 or numero <= 100` para este intervalo. Cualquier entero cumple al menos una de esas comparaciones, incluso 150. Distinguir una condición que contiene límites de una condición que realmente restringe el rango.

### 1.3 Disyunción inclusiva: `or`

**Definición.** Aceptar que al menos una proposición sea verdadera. Admitir también que ambas sean verdaderas. Rechazar únicamente cuando todas sean falsas.

![Flujo de la disyunción](../assets/2-2-orflujo.png)

| A | B | A or B |
|---|---|---|
| False | False | False |
| False | True | True |
| True | False | True |
| True | True | True |

**Aplicación.** Ofrecer alternativas válidas para una misma decisión.

```python
dia = "domingo"
if dia == "sábado" or dia == "domingo":
    print("Fin de semana")
else:
    print("Otro día")
```

**Salida esperada:** `Fin de semana`. Suponer un nombre de día válido y escrito exactamente como se espera. Repetir la comparación en cada alternativa: `dia == "sábado" or "domingo"` es incorrecto para este objetivo, porque la segunda parte es un texto no vacío.

Para rechazar un dato fuera de [1,100], usar `numero < 1 or numero > 100`: basta incumplir uno de los límites. No confundir unión de alternativas con intersección de requisitos.

### 1.4 Negación: `not`

**Definición.** Invertir el valor de verdad de una condición. Actuar sobre un único operando, que puede ser una expresión compuesta entre paréntesis.

![Flujo de la negación](../assets/2-3-notflujo.png)

| A | not A |
|---|---|
| False | True |
| True | False |

```python
numero = -3
if not (numero > 0):
    print("No positivo")
else:
    print("Positivo")
```

**Salida esperada:** `No positivo`. Incluir el cero dentro de «no positivo». No reemplazar esta descripción por «negativo», porque cero no es negativo. Para números reales finitos, expresar la misma condición como `numero <= 0`.

```python
bloqueado = False
if not bloqueado:
    print("Continuar")
else:
    print("Detener")
```

**Salida esperada:** `Continuar`. Relacionar los mensajes con el significado del nombre: si `bloqueado` es verdadero, `not bloqueado` es falso.

### 1.5 Agrupación y precedencia

![Referencia de composición lógica](../assets/2-combinacion.png)

Las comparaciones se resuelven antes que `not`; entre operadores lógicos, la precedencia es `not`, después `and` y después `or`. Los paréntesis permiten expresar otra agrupación o hacer explícita la ya existente. No implican por sí mismos que una expresión se ejecute antes de un operando situado a su izquierda: el cortocircuito puede impedir evaluarla.

| Expresión | Agrupación implícita |
|---|---|
| `A or B and C` | `A or (B and C)` |
| `not A and B` | `(not A) and B` |
| `not x > 10` | `not (x > 10)` |

```python
A = True
B = False
C = False
print(A or B and C)
print((A or B) and C)
```

**Salida esperada:** `True` y `False`, en líneas separadas. En la primera expresión basta A. En la segunda, C es obligatorio para cualquiera de las alternativas A o B.

![Referencia de agrupación de condiciones](../assets/2-combincacion2.png)

**Método de formulación.** Nombrar cada proposición, localizar los requisitos obligatorios, agrupar alternativas y añadir exclusiones. Leer después la expresión como una oración y buscar un caso que diferencie dos agrupaciones posibles.

Ejemplo: «Aceptar una cuenta activa si utiliza un dispositivo conocido o presenta segundo factor». Formular `activa and (conocido or segundo_factor)`. La expresión `activa and conocido or segundo_factor` permitiría que el segundo factor autorizara por sí solo una cuenta inactiva.

### 1.6 Cortocircuito y orden seguro

Evaluar de izquierda a derecha. En `A and B`, omitir B si A es falso. En `A or B`, omitir B si A es verdadero. Omitir no significa que B sea falso: significa que no se necesita evaluar para decidir.

```python
divisor = 0
if divisor != 0 and 12 / divisor > 2:
    print("Cociente mayor que dos")
else:
    print("No cumple")
```

**Salida esperada:** `No cumple`. La primera comparación evita la división entre cero. Cambiar el orden a `12 / divisor > 2 and divisor != 0` produciría un error antes de alcanzar la validación. Conservar la condición protectora a la izquierda.

Distinguir `and` y `or` de los operadores de bits `&` y `|`. No sustituirlos para construir estas decisiones: no ofrecen el mismo cortocircuito y su precedencia es distinta.

### 1.7 Valor de verdad y operandos devueltos

Para booleanos explícitos, aplicar las tablas anteriores. Con otros tipos, `and` y `or` devuelven uno de sus operandos; `not` siempre devuelve un booleano. Cero y la cadena vacía tienen valor de verdad falso; un número distinto de cero y una cadena no vacía tienen valor de verdad verdadero.

```python
print(0 or 7)
print("UPS" and 4)
print(not "False")
```

**Salida esperada:** `7`, `4` y `False`, en líneas separadas. No describir `and` y `or` como operadores que siempre producen `bool`. Para esta unidad, construir reglas con comparaciones o variables booleanas para mantener clara la interpretación.

Para leer una respuesta `si` o `no`, comparar el texto: `confirmado = input() == "si"`. No usar `bool(input())`: tanto `"si"` como `"no"` son verdaderos como textos no vacíos.

### 1.8 Alternativa exclusiva y equivalencia

Cuando el problema exige exactamente una alternativa, usar XOR conceptual. Con dos booleanos, `A != B` expresa valores distintos y `A == B` expresa equivalencia, también llamada XNOR. Python no tiene palabras clave `xor` ni `xand`. Reservar `^` para un tratamiento explícito de su comportamiento según el tipo; aquí utilizar comparaciones entre booleanos.

| A | B | Exclusiva: A != B | Equivalencia: A == B |
|---|---|---|---|
| False | False | False | True |
| False | True | True | False |
| True | False | True | False |
| True | True | False | True |

### 1.9 Errores de modelado

| Error | Consecuencia | Corrección |
|---|---|---|
| `x == 1 or 2` | Aceptar por el valor de verdad de 2 | Repetir `x == 2` |
| Tratar `"no"` como booleano | Interpretarlo como verdadero | Comparar con el texto acordado |
| Negar solo parte de una regla | Cambiar su alcance | Agrupar antes de negar |
| Afirmar que una clave es segura por su longitud | Confundir una regla didáctica con seguridad real | Describir solo el requisito comprobado |
| Comparar una contraseña con un valor distinto del prohibido | Aceptar cualquier otra cadena | No presentar esa prueba como autenticación |

<a id="demostracion"></a>

## 2. Demostraciones guiadas

### 2.1 Reserva de equipo con diagnóstico

**Problema.** Aceptar una reserva de una a cuatro horas si la capacitación está vigente, existe equipo disponible y no hay bloqueo administrativo.

**Contrato.** Leer cuatro líneas: horas enteras y tres respuestas exactas `si` o `no`, correspondientes a capacitación, equipo y bloqueo. Garantizar formato y vocabulario. Priorizar: horas inválidas, bloqueo, capacitación, disponibilidad. Mostrar una sola salida.

```python
horas = int(input())
capacitacion = input() == "si"
equipo = input() == "si"
bloqueo = input() == "si"

if horas <= 0 or horas > 4:
    print("Dato inválido")
elif bloqueo:
    print("Bloqueada")
elif not capacitacion:
    print("Capacitación requerida")
elif not equipo:
    print("Equipo no disponible")
else:
    print("Aceptada")
```

| Entrada en líneas sucesivas | Salida esperada | Motivo |
|---|---|---|
| 0 / si / si / no | Dato inválido | Incumplir el límite inferior |
| 4 / si / si / no | Aceptada | Cumplir todos los requisitos |
| 2 / no / no / si | Bloqueada | Aplicar prioridad del bloqueo |
| 2 / no / si / no | Capacitación requerida | Faltar capacitación |
| 2 / si / no / no | Equipo no disponible | Faltar equipo |

La condición de aceptación puede escribirse como `1 <= horas <= 4 and capacitacion and equipo and not bloqueo`. Sin embargo, una única condición con dos salidas no explica por sí sola cuál requisito falló. Elegir entre decisión binaria y diagnóstico según el contrato.

### 2.2 Beca con rutas alternativas

**Contrato.** Leer promedio real finito entre 0 y 10 y respuesta exacta `si` o `no` sobre apoyo económico. Garantizar entradas válidas. Otorgar la beca desde 9, o desde 8 si existe necesidad de apoyo. Las reglas pertenecen al ejercicio.

```python
promedio = float(input())
apoyo = input() == "si"
if promedio >= 9 or (promedio >= 8 and apoyo):
    print("Beca")
else:
    print("Sin beca")
```

| Entrada | Salida esperada |
|---|---|
| 9 / no | Beca |
| 8 / si | Beca |
| 8 / no | Sin beca |
| 7.99 / si | Sin beca |

**Ejecución.** Guardar cada demostración en un archivo `.py` y ejecutar `python3 nombre.py` desde su carpeta. En Windows, usar `py nombre.py` si ese es el comando configurado. Ingresar cada dato en una línea. No incluir `/` en la entrada: es únicamente el separador usado en las tablas.

<a id="ejercicios"></a>

## 3. Ejercicios prácticos

Resolver sin bucles ni funciones propias. Suponer conversiones correctas, números finitos y respuestas `si` o `no`, salvo validaciones de dominio expresas. No presentar soluciones completas: entregar código propio, decisiones justificadas y pruebas. Leer cada dato en una línea, en el orden indicado; mostrar únicamente el resultado solicitado.

### 3.01 Temperatura

Leer temperatura real. Mostrar Confortable si pertenece a [18,26]; Fuera en otro caso. Usar and.

**Casos de aceptación:** 18 → Confortable; 26 → Confortable; 26.1 → Fuera.

### 3.02 Dos requisitos

Leer edad entera no negativa y licencia. Mostrar Cumple únicamente desde 18 y con licencia; No cumple en otro caso.

**Casos de aceptación:** 18 / si → Cumple; 17 / si → No cumple; 25 / no → No cumple.

### 3.03 Alternativas de atención

Leer día exacto sábado, domingo o lunes y respuesta sobre feriado. Mostrar Especial para fin de semana o feriado; Normal para los demás.

**Casos de aceptación:** lunes / si → Especial; lunes / no → Normal; domingo / no → Especial.

### 3.04 Exclusión

Leer indicador de bloqueo. Mostrar Continuar si no existe bloqueo; Detener en caso contrario. Usar not.

**Casos de aceptación:** no → Continuar; si → Detener.

### 3.05 Fuera del intervalo

Leer un entero. Mostrar Fuera si es menor que 10 o mayor que 50; Dentro en otro caso.

**Casos de aceptación:** 9 → Fuera; 10 → Dentro; 50 → Dentro; 51 → Fuera.

### 3.06 Rango con exclusión

Leer un entero. Aceptar valores de 1 a 50 que no sean múltiplos de 5. Mostrar Aceptado o Rechazado.

**Casos de aceptación:** 1 → Aceptado; 25 → Rechazado; 51 → Rechazado.

### 3.07 Clasificación completa

Leer un entero. Mostrar Positivo par, Positivo impar, Negativo o Cero, según corresponda.

**Casos de aceptación:** 2 → Positivo par; 3 → Positivo impar; -2 → Negativo; 0 → Cero.

### 3.08 Múltiplos

Leer un entero. Mostrar Ambos si es múltiplo de 3 y 5; Solo 3, Solo 5 o Ninguno para los demás casos. Considerar cero múltiplo de ambos.

**Casos de aceptación:** 0 → Ambos; 9 → Solo 3; 10 → Solo 5; 7 → Ninguno.

### 3.09 Clima

Leer temperatura y viento real no negativo. Mostrar Caluroso sin viento si temperatura > 30 y viento < 10; Caluroso ventoso si temperatura > 30 y viento >= 10; Fresco ventoso si temperatura <= 30 y viento >= 10; Agradable en el caso restante.

**Casos de aceptación:** 35 / 5 → Caluroso sin viento; 30 / 10 → Fresco ventoso; 30 / 9 → Agradable.

### 3.10 Elección exclusiva

Leer indicadores de selección presencial y virtual. Mostrar Válida si exactamente uno es si; Inválida si ambos coinciden. Comparar booleanos.

**Casos de aceptación:** si / no → Válida; si / si → Inválida; no / no → Inválida.

### 3.11 Regla local de clave

Leer una cadena de prueba. Exigir al menos 8 caracteres y que sea distinta de clave123. Mostrar Cumple regla o No cumple regla. Usar len para contar caracteres; no atribuir seguridad real a esta regla.

**Casos de aceptación:** abcd1234 → Cumple regla; clave123 → No cumple regla; abc → No cumple regla.

### 3.12 Cuenta y segundo factor

Leer cuenta activa, dispositivo conocido y segundo factor. Exigir cuenta activa y alguna de las otras dos condiciones. Mostrar Permitido o Denegado.

**Casos de aceptación:** no / no / si → Denegado; si / no / si → Permitido; si / no / no → Denegado.

### 3.13 Alerta de monitoreo

Leer intentos enteros no negativos, origen confiable y mantenimiento. Emitir Alerta si no hay mantenimiento y existen al menos 5 intentos o el origen no es confiable. Aplicar la exclusión de mantenimiento a ambas causas. Mostrar Sin alerta en otro caso.

**Casos de aceptación:** 5 / si / no → Alerta; 0 / no / si → Sin alerta; 0 / si / no → Sin alerta.

### 3.14 División protegida

Leer numerador y divisor reales. Mostrar Cumple si divisor no es cero y el cociente es mayor que 2; No cumple en otro caso. Evitar evaluar divisiones por cero.

**Casos de aceptación:** 6 / 0 → No cumple; 6 / 3 → No cumple; 7 / 3 → Cumple.

### 3.15 Equivalencia propuesta

Analizar si A and (B or C) y (A and B) or C son equivalentes. Completar las ocho asignaciones de booleanos y entregar un contraejemplo si difieren. No usar un solo caso para afirmar equivalencia.

**Casos de aceptación:** Registrar las ocho filas con ambos resultados; justificar cada diferencia..

<a id="pc"></a>

## 4. PC3.03b · Clasificar solicitudes de acceso

Construir un evaluador de una solicitud simulada. Leer edad entera, cuenta activa, segundo factor y dispositivo conocido. Garantizar formato y respuestas; validar edad de 0 a 120. Priorizar Edad inválida, Cuenta inactiva, Edad insuficiente para menores de 18, Verificación requerida si no existe segundo factor ni dispositivo conocido, y Permitido en el caso restante. Mostrar un único mensaje.

| Entrada | Salida esperada |
|---|---|
| -1 / no / no / no | Edad inválida |
| 18 / no / si / si | Cuenta inactiva |
| 17 / si / si / si | Edad insuficiente |
| 18 / si / no / no | Verificación requerida |
| 18 / si / no / si | Permitido |
| 120 / si / si / no | Permitido |


<a id="esencial"></a>

## Lo esencial

- Usar `and` para requisitos simultáneos y `or` para alternativas inclusivas.
- Negar la proposición completa mediante `not` y paréntesis.
- Verificar límites y combinaciones que distingan agrupaciones.
- Conservar la condición protectora antes de una operación que pueda fallar.
- Separar la regla booleana del orden de los mensajes de diagnóstico.

## Referencias técnicas

- [Python: operaciones booleanas](https://docs.python.org/3/reference/expressions.html#boolean-operations).
- [Python: precedencia de operadores](https://docs.python.org/3/reference/expressions.html#operator-precedence).

