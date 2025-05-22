'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
12. Crear una función que imprima la tabla de multiplicar de un número recibido como parámetro. La
función debe aceptar parámetros opcionales (inicio y fin) para definir el rango de multiplicación. Por
defecto es del 1 al 10.
'''

def imprimir_tabla_multiplicar(numero:int, inicio:int = 1, fin:int = 10):

    for n in range(inicio, fin + 1):
        print(f"El resultado de {numero} * {n} = {numero * n}")

imprimir_tabla_multiplicar(2)