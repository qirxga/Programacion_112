'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
1) A partir del ingreso de la altura en centímetros de un jugador de baloncesto, el programa deberá determinar la posición del jugador en la cancha, considerando los siguientes parámetros:
Menos de 160 cm: Base
Entre 160 cm y 179 cm: Escolta
Entre 180 cm y 199 cm: Alero
200 cm o más: Ala-Pívot o Pívot
'''

def calcular_altura(altura = float):
    if(altura < 1.60):
        mensaje = "Su posición es base"

    elif(altura < 1.80):
        mensaje = "Su posición es escolta"
        
    elif(altura < 2.00):
        mensaje = "Su posición es alero"

    else:
        mensaje = "Su posición es pívot"

    print(f"{mensaje}")

while True:
    try:
        ingresar_altura = float(input("Ingrese su altura en metros (ejemplo: 1.75): "))
        break
    except ValueError:
        print("Error, intente nuevamente.")

calcular_altura(ingresar_altura)