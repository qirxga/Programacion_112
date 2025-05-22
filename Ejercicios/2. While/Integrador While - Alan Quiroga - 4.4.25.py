'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
Integrador While

1. Realizar un programa que permita que el usuario ingrese todos los números que desee. Una vez finalizada la carga determinar:
a) La suma acumulada de los números negativos.
b) La suma acumulada de los números positivos.
c) La cantidad de números negativos ingresados.
d) El promedio de los números positivos.
e) El número positivo más grande.
f) El porcentaje de números negativos ingresados, respecto del total de ingresos.
'''

i = 0
suma_negativos = 0
suma_positivos = 0
cantidad_negativos = 0
promedio = 0
positivo_mas_grande = 0
bandera_positivo_mas_grande = "pasa"
porcentaje_negativos = 0

while True:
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
    
    i += 1
    
    if numero < 0:
        cantidad_negativos += 1
        suma_negativos += numero
    elif numero > 0:
        suma_positivos += numero
    
    if numero > 0 and numero > positivo_mas_grande or bandera_positivo_mas_grande == "pasa":
        positivo_mas_grande = numero
    
        bandera_positivo_mas_grande = "listo"
    
    if continuar == "no":
        break

promedio = suma_positivos / i
porcentaje_negativos = (cantidad_negativos / i)  * 100

print(f"La suma acumulada de los números negativos: {suma_negativos}")
print(f"La suma acumulada de los números positivos: {suma_positivos}")
print(f"La cantidad de números negativos ingresados: {cantidad_negativos}")
print(f"El promedio de los números positivos: {promedio}")
print(f"El número positivo más grande: {positivo_mas_grande}")
print(f"El porcentaje de números negativos ingresados, respecto del total de ingresos: {porcentaje_negativos}")