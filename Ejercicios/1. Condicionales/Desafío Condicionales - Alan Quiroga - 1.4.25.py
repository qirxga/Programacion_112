'''
Apellido: Quiroga
Nombre: Alan
Division: 112
---
Tarifa base:
- Todas las facturas incluyen un cargo fijo de $7000 además del costo por consumo.
- El costo por metro cúbico (m³) de agua es de $200/m³.

Bonificaciones y Recargos según tipo de cliente:
- Cliente Residencial:
  - Si el consumo es menor a 30 m³, se aplica una bonificación del 10% 
    sobre el costo del consumo.
  - Si el consumo supera los 80 m³, se aplica un recargo del 15% sobre el costo 
    del consumo.

- Cliente Comercial:
  - Si el consumo es superior a 150 m³, se aplica una bonificación del 8% 
    sobre el costo del consumo.
  - Si el consumo supera los 300 m³, la bonificación aumenta al 12%.
  - Si el consumo es menor a 50 m³, se aplica un recargo del 5%.

- Cliente Industrial:
  - Si el consumo es superior a 500 m³, se aplica una bonificación del 20% 
    sobre el costo del consumo.
  - Si el consumo supera los 1,000 m³, la bonificación aumenta al 30%.
  - Si el consumo es menor a 200 m³, se aplica un recargo del 10%.

- Casos especiales:
  - Si el cliente es Residencial y el total de la factura sin impuestos ni 
    bonificaciones  es menor a $35000, se aplica un descuento adicional del 5%.

En todos los casos, se aplica el IVA del 21% sobre el total.
'''
def calcular_factura(consumo: float, tipo_cliente: str):
    CARGO_FIJO = 7000
    COSTO_POR_METRO = 200
    IVA = 0.21

    bonificacion = 0
    recargo = 0
    descuento_adicional = 0
    subtotal_consumo = consumo * COSTO_POR_METRO
    subtotal = subtotal_consumo + CARGO_FIJO

    match tipo_cliente:
        case 'Residencial':
            if consumo < 30:
                bonificacion = 0.10 * subtotal_consumo
            elif consumo > 80:
                recargo = 0.15 * subtotal_consumo
            
            subtotal_ajustado = subtotal - bonificacion + recargo
            
            if subtotal_ajustado < 35000:
                descuento_adicional = 0.05 * subtotal_ajustado

        case 'Comercial':
            if consumo > 300:
                bonificacion = 0.12 * subtotal_consumo
            elif consumo > 150:
                bonificacion = 0.08 * subtotal_consumo
            elif consumo < 50:
                recargo = 0.05 * subtotal_consumo

        case 'Industrial':
            if consumo > 1000:
                bonificacion = 0.30 * subtotal_consumo
            elif consumo > 500:
                bonificacion = 0.20 * subtotal_consumo
            elif consumo < 200:
                bonificacion = 0.10 * subtotal_consumo

    subtotal_final = subtotal - bonificacion + recargo - descuento_adicional
    iva_aplicado = subtotal_final * IVA
    total_final = subtotal_final + iva_aplicado

    print("\n--- Factura del Servicio de Agua Potable ---")
    print(f"Tipo de cliente: {tipo_cliente}")
    print(f"Consumo: {consumo} m³")
    print(f"Subtotal de consumo: {subtotal_consumo}")
    print(f"Bonificación aplicada: {bonificacion}")
    print(f"Recargo aplicado: {recargo}")
    print(f"Descuento adicional: {descuento_adicional}")
    print(f"Subtotal con ajustes: {subtotal_final}")
    print(f"IVA (21%): {iva_aplicado}")
    print(f"Total a pagar: {total_final}")

while True:
  try:
    ingresar_metros = float(input("Ingresar cantidad de metros consumidos: "))
    break
  except ValueError:
    print("Error, intente nuevamente.")  

ingresar_tipo_cliente = input("Ingresar su tipo de cliente (Residencial, Comercial, Industrial): ")
while ingresar_tipo_cliente not in ["Residencial", "Comercial", "Industrial"]:
    ingresar_tipo_cliente = input("Error, reingrese su tipo de cliente: ")


calcular_factura(ingresar_metros, ingresar_tipo_cliente)
