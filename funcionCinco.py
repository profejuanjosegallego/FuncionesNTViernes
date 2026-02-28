#Crear una funcion que nos permitA generar 20 mediciones de una represa
#(0-800) y calcular el proemedio de esas mediciones
#debemos ser capaces de iniciar cual es el nivel de operaciones de la represa

def calcular_nivel_represa(promedioNivel):

    if promedioNivel>0 and promedioNivel<=250:
        print("operando bajo nivel, se recomienda apagar algunas turbinas")
    elif promedioNivel>250 and promedioNivel<=400:    
        print("operando en nivel normal")
    elif promedioNivel>400:
        print("operando sobre el nivel, cuidado abrir compuertos")
    else:
        print("Medicion promedio ingresada es invalida")