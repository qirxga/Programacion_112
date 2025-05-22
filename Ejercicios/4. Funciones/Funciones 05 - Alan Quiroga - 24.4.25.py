'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
5) Escribe una función que calcule el área de un círculo. La función debe recibir el radio como 
parámetro y devolver el área.
'''

def calcular_area(radio: int) -> float:
    '''
    Calcula el área de un círculo dado su radio.

    Parámetros:
    radio: El radio del círculo. Debe ser un número entero positivo.

    Retorna:
    float: El área del círculo.
    '''
    area = 3.14 * (radio ** 2)

    return area

################################## MAIN ##################################


resultado = calcular_area(5)

print(resultado)