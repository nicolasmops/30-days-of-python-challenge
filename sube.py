
"""
| Distancia | Con SUBE registrada | Con SUBE sin registrar |
| 0-3 km	| $ 996,60	          | $ 1.584,59             | 
| 3-6 km	| $ 1.107,39	      | $ 1.760,75             |
| 6-12 km   | $ 1.192,68	      | $ 1.896,36             |
| 12-27 km  | $1.278,05	          | $ 2.032,10             |
"""

conR = {
    '3': 996.60,
    '6': 1107.39,
    '12': 1192.68,
    '27': 1278.05
}
sinR = {
    '3': 1584.59,
    '6': 1760.75,
    '12': 1896.36,
    '27': 2032.10
}

registrada = input("¿Está registrada la SUBE? (si/no): ")
distancia = float(input("Ingrese la distancia del viaje en km: "))

if registrada.lower() == 'si':
    if distancia <= 3:
        precio = conR['3']
    else:
        if distancia <= 6:
            precio = conR['6']
        else:
            if distancia <= 12:
                precio = conR['12']
            else:
                if distancia <= 27:
                    precio = conR['27']
                    
else:

    if registrada.lower() == 'no':     
        if distancia <= 3:
            precio = sinR['3']
        else:
            if distancia <= 6:
                precio = sinR['6']
            else:
                if distancia <= 12:
                    precio = sinR['12']
                else:
                    if distancia <= 27:
                        precio = sinR['27']

print(f"Debes pagar: ${precio}")