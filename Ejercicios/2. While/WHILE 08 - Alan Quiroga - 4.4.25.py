'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
8) Ingresar 10 números enteros. Determinar el máximo y el mínimo.
'''
i = 0
numero_max = 0
numero_min = 0
bandera_numero_max = "pasa"
bandera_numero_min = "pasa"

while i < 10:
    while True:
        try:
            numero = int(input("Ingrese un numero: "))
            break
        except ValueError:
            print("Error, Ingrese un numero.")  
    
    while True:
        continuar = input("Continuar? ")
        if continuar in ["si", "no"]:
            break
        print("responde solo con 'si' o 'no'.")

    if numero > numero_max or bandera_numero_max == "pasa":
        numero_max = numero

        bandera_numero_max = "listo"

    if numero < numero_min or bandera_numero_min == "pasa":
        numero_min = numero

        bandera_numero_min = "listo"

    i += 1

    if continuar == "no":
        break

print(f"el número máximo es: {numero_max}")
print(f"el número mínimo es: {numero_min}")