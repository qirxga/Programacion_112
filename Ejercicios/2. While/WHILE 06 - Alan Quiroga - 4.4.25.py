'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
6) Solicitar al usuario que ingrese números (hasta que no quiera ingresar más). Calcular la suma de los números ingresados y el promedio de los mismos.
'''
i = 0
suma = 0
promedio = 0

while True:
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
