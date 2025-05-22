'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
2) Crear una función que le solicite al usuario el ingreso de un número flotante y lo retorne.
'''

def solicitar_numero_flotante():
    numero_ingresado = float(input("Ingrese un numero flotante: "))

    return numero_ingresado

################################## MAIN ##################################

ingreso = solicitar_numero_flotante()
sumado = ingreso + 2.0

print(sumado)