def contar_vocales(texto):
    cantidad = 0
    for letra in texto.lower():
        if letra in "aeiou":
            cantidad += 1
    return cantidad

nombre = "  Cuenca  ".strip()
print(nombre)
print(f"Vocales: {contar_vocales(nombre)}")


print("Aula" == "aula")
print("aula" in "aula virtual")
print("20" < "3")
print("" in "abc")