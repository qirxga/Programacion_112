'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
7) Solicitar al usuario que ingrese números (hasta que no quiera ingresar más). Calcular la suma de los números positivos y el producto de los negativos.
'''

suma_positivos = 0
producto_negativos = 1

while True:
    numero = int(input("Ingrese un numero: "))
    continuar = input("Continuar? ")
    if continuar == "si":
        numero
    elif continuar == "no":
        break

    if numero > 0:
        suma_positivos += numero
    
    if numero < 0:
        producto_negativos *= numero

print(f"La suma de los números positivos es {suma_positivos}")
print(f"El producto de los números negativos es {producto_negativos}")
