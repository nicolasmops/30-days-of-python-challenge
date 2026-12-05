totalCuenta = float(input("Ingrese el total de la cuenta: "))
esEstudiante = input("¿Es estudiante de ORT? (si/no): ")
cantidadPersonas = int(input("Ingrese la cantidad de personas: "))

if esEstudiante.lower() == 'si':
    aPagar = totalCuenta * 0.9 / cantidadPersonas
else:
    aPagar = totalCuenta / cantidadPersonas

print (f"Cada persona debe pagar: ${float(aPagar):.2f}")