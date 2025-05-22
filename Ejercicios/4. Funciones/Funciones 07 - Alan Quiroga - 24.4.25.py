'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
7) Crea una función que verifique si un número dado es par o impar. La función retorna True si 
el número es par, False en caso contrario.
'''

def verificar_par(numero: int):
    if (numero % 2 == 0):
        es_par = True
    else:
        es_par = False
    
    return es_par

################################## MAIN ##################################


verificacion = verificar_par(5)

print(verificacion)