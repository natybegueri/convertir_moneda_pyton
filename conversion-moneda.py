# paso 1 Definir el valor actual del Euro y Dolar con respecto al Peso Mexicano.

tipo_cambio_eur_a_mxn = 23.70 # en un caso más realista habria que consumir información de un BDD o API
tipo_cambio_usd_a_mxn = 20.75 # en un caso más realista habria que consumir información de un BDD o API

# paso 2 Solicitar al usuario el tipo de conversión (Euro a Mex o Dolar a Mex)

tipo_conversion = input("Ingrese la moneda de origen para la conversión (EUR/USD): ")

# paso 3 Solicitar al usuario el monto a convertir
monto_a_convertir = float(input("Ingrese el monto a convertir: "))

# paso 4 Realizar la conversión utilizando el tipo de cambio correspondiente
# paso 5 Mostrar el resultado de la conversión al usuario

if tipo_conversion.upper() == "EUR":
   resultado = monto_a_convertir + tipo_cambio_eur_a_mxn
   print("El resultado de la conversion de EUR a MEXN es: ", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir + tipo_cambio_usd_a_mxn
    print("El resultado de la conversion de USD a MXN es: ", resultado)
else:
    print("No es un cambio valido")