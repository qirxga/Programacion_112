'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
1) Cantidad de empleados de género masculino que votaron por IOT o IA, cuya edad esté entre 25 y 50 años (inclusive).
2) Porcentaje de empleados que NO votaron por IA, siempre y cuando:
Su género no sea Femenino 
Su edad está entre los 33 y 40 años.
3) Empleado masculino de mayor edad: Mostrar su nombre y la tecnología que votó.
'''

i = 0
edad_hombre_mas_grande = 0
bandera_hombre_mas_grande = "pasa"
cantidad_hombres = 0
cantidad_mujeres = 0
cantidad_otros = 0
cantidad_no_votantes_ia = 0
cantidad_votantes_iot_o_ia = 0

while i < 10:
    nombre = input("Ingrese su nombre: ")

    edad = int(input("Ingrese su edad: "))
    while edad < 18:
        edad = int(input("ERROR. Reingrese su edad: "))

    genero = input("Ingrese su genero (masculino, femenino, otro): ")
    while genero != "masculino" and genero != "femenino" and genero != "otro":
        genero = input("ERROR. Reingrese su genero (masculino, femenino, otro): ")

    tecnologia = input("Ingrese su tecnologia (IA, RV/RA, IOT): ")
    while tecnologia != "IA" and tecnologia != "RV/RA" and tecnologia != "IOT":
        tecnologia = input("ERROR. Reingrese su tecnologia (IA, RV/RA, IOT): ")
    
    if genero == "masculino":
        cantidad_hombres += 1
    elif genero == "femenino":
        cantidad_mujeres += 1
    else:
        cantidad_otros += 1
    
    if genero == "masculino" and edad > edad_hombre_mas_grande or bandera_hombre_mas_grande == "pasa":
        edad_hombre_mas_grande = edad
        nombre_hombre_mas_grande = nombre
        tecnologia_hombre_mas_grande = tecnologia

        bandera_hombre_mas_grande = "listo"

    if genero == "masculino" and tecnologia == "IOT" or tecnologia == "IA" and edad >= 25 and edad <= 50:
        cantidad_votantes_iot_o_ia += 1

    if genero != "femenino" and tecnologia != "IA" and edad >= 33 and edad <= 40:
        cantidad_no_votantes_ia += 1

    i += 1

porcentaje_no_voto_ia = (cantidad_no_votantes_ia / 10)  * 100

print("\n--- Análisis de Datos ---")
print(f"Cantidad de empleados de género masculino que votaron por IOT o IA, cuya edad esté entre 25 y 50 años: {cantidad_votantes_iot_o_ia}")
print(f"Porcentaje de empleados entre los 33 y 40 años que NO votaron por IA: {porcentaje_no_voto_ia}")
print(f"Nombre y la tecnología del empleado masculino de mayor edad: {nombre_hombre_mas_grande} utiliza {tecnologia_hombre_mas_grande}")