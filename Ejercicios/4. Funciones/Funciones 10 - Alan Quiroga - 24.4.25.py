'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
10. Crear una función que reciba un número y retorne True si el número es primo, False en caso
contrario. 
'''

def es_primo(numero):
    if numero <= 1:
        return False
    for i in range(2, numero):
        if numero % i == 0:
            return False
    return True

# resultado = es_primo(2)

# print(resultado)

# --------------------