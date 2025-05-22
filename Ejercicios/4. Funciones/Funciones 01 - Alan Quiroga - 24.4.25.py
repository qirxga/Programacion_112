'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
1) Crear una función que le solicite al usuario el ingreso de un número entero y lo retorne.
'''

def solicitar_numero():
    numero_ingresado = int(input("Ingrese un numero: "))

    return numero_ingresado

################################## MAIN ##################################

ingreso = solicitar_numero()
sumado = ingreso + 1

print(sumado)