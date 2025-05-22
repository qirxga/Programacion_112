'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
5) Solicitar el ingreso de 5 números, calcular la suma de los números ingresados y el promedio. Mostrar la suma y el promedio por pantalla.
'''
i = 0
suma = 0
promedio = 0

while i < 5:
    numero = int(input("Ingrese un numero: "))
    continuar = input("Continuar? ")
    if continuar == "si":
        numero
    elif continuar == "no":
        break

    i += 1
    suma += numero

promedio = suma / i

print(f"La suma de los números es {suma}")
print(f"El promedio de los números es {promedio}")
