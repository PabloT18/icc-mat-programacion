# unidades = int(input("Unidades: "))
# precio = int(input("Precio: "))

unidades= 286
precio = 235


### VERSION CORRECTA
unidades = int(input("Unidades: "))
precio = int(input("Precio: "))

subtotal = unidades * precio

if unidades >= 200:
    descuento = subtotal * 8 // 100
else:
    descuento = 0

base = subtotal - descuento
impuesto = base * 15 // 100

total = base + impuesto

print(f"Final: {total}")





### VERSION INCORRECTA

subtotal = unidades * precio

if unidades >= 200:
    subtotal = subtotal * 92 // 100

total = subtotal * 115 // 100

print(f"Final: {total}")


# Este código no produce exactamente el mismo resultado debido a la división entera.
# Operación	Método original	Método simplificado
# Subtotal	67210	67210
# Base con descuento	61834	61833
# Total con impuesto	71109	71107

# La diferencia ocurre porque:
# subtotal - (subtotal * 8 // 100)



# no siempre equivale a:
# subtotal * 92 // 100



# Conclusión: Matemáticamente puedes utilizar 92 % y 115 %, pero si necesitas obtener exactamente Final: 71109, debes mantener el cálculo original del descuento y del impuesto por separado.