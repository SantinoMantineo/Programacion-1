def patenteCalculator(patente: str):
    print("La patente es:", patente)
    

while True:
    patente = input("Ingrese una patente: ")
    primeros_tres = patente[:3]
    ultimos_tres = patente[-3:] 
    
    if len(patente.strip("")) != 6:
        print("La patente debe tener 6 digitos. Intente de nuevo.")
        continue

    if len(patente.strip("")) != 6:
        print("La patente debe tener 6 digitos. Intente de nuevo.")
    continue    
    
    patenteCalculator(patente)
    break
