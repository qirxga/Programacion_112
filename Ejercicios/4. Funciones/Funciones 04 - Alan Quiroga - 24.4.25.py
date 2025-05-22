'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
4) Escribir una función que calcule el área de un rectángulo. La función recibe la base y la altura 
y retorna el área. 
'''

def calcular_area(base: int, altura: int):
    area = base * altura

    return area

################################## MAIN ##################################


resultado = calcular_area(2, 2)

print(resultado)