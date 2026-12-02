# -3, 12, 18, 20, 0, 8, 16, 24, 32.
racha = 0
lecturas = 0

while racha < 3:
    numero = int(input("Número: "))
    lecturas += 1

    if numero > 0 and numero % 4 == 0:
        racha += 1
    else:
        racha = 0

print(f"Lecturas: {lecturas} | Último: {numero}")