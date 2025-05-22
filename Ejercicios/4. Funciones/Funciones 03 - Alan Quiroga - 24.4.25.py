'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
3) Crear una función que le solicite al usuario el ingreso de una cadena y la retorne. 
'''

def solicitar_cadena():
    cadena_ingresada = str(input("Ingrese un mensaje: "))

    return cadena_ingresada

################################## MAIN ##################################


mensaje = solicitar_cadena()

print(mensaje)