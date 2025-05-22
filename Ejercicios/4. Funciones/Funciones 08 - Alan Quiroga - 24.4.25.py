'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
8) Define una función que encuentre el máximo de tres números. La función debe aceptar tres 
argumentos y devolver el número más grande.
'''

def encontrar_maximo(numero_uno: int, numero_dos: int, numero_tres: int):
    if numero_uno >= numero_dos and numero_uno >= numero_tres:
        return numero_uno
    elif numero_dos >= numero_uno and numero_dos >= numero_tres:
        return numero_dos
    else:
        return numero_tres

xl = encontrar_maximo(2, 40, 2)
print(xl)

'''
def encontrar_maximo():
    numero_mayor = 0
    bandera_numero_mayor = "pasa"

    for i in range (3):
        numero_ingresado = int(input("Ingrese un numero: "))
        
        if numero_ingresado > numero_mayor or bandera_numero_mayor == "pasa":
            numero_mayor = numero_ingresado
            bandera_numero_mayor = "listo"

    return numero_mayor
'''
################################## MAIN ##################################