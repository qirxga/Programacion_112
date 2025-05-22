'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
1) Una agencia de viajes nos pide informar si hacemos viajes a lugares según la estación del año. 
En caso de hacerlo mostrar por print  el mensaje “Se viaja”, caso contrario mostrar “No se viaja”. 
a. Si es invierno: solo se viaja a Bariloche.
b. Si es verano: se viaja a Mar del plata y Cataratas.
c. Si es otoño: se viaja a todos los lugares.
d. Si es primavera: se viaja a todos los lugares menos Bariloche.
'''
def viajar(estacion_ingresada, destino_ingresado):
    match(estacion_ingresada):
        case 'Invierno':
            match(destino_ingresado):
                case 'Bariloche':
                    mensaje = "Se viaja"
                case _:
                    mensaje = "No se viaja"

        case 'Verano':
            match(destino_ingresado):
                case 'Mar del plata' | 'Cataratas':
                    mensaje = "Se viaja"
                case _:
                    mensaje = "No se viaja"
        
        case 'Otoño':
            match(destino_ingresado):
                case _:
                    mensaje = "Se viaja"
        
        case 'Primavera':
            match(destino_ingresado):
                case 'Bariloche':
                    mensaje = "No se viaja"
                case _:
                    mensaje = "Se viaja"
    
    print(mensaje)

estacion_ingresada = input("Ingrese la estacion en la que se encuentra: ")
while estacion_ingresada not in ["Invierno", "Verano", "Otoño", "Primavera"]:
    estacion_ingresada = input("Error, reingrese su estacion: ")

destino_ingresado = input("Ingrese el destino al que viajara: ")
while destino_ingresado not in ["Bariloche", "Mar del plata", "Cataratas"]:
    destino_ingresado = input("Error, reingrese su destino: ")

viajar(estacion_ingresada, destino_ingresado)