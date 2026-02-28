#Crear una funcion que permita generar 20 mediciones de una represa 
#(0-800 y calcular el promedio de esas mediciones)
#debemos ser capaces de indicar cual es el nivel de operacion de la represa 

from funcionDos import crear_lista
from funciontres import calcular_Promedio_lista

def calcular_nivel_represa(promedioNivel):
    
    if promedioNivel > 0 and promedioNivel <= 250:
        print('operando a bajo nivel, se recomienda apagar turbinas')
    elif promedioNivel > 250 and promedioNivel <=400:
        print('operando con normalidad')
    elif promedioNivel > 400:
        print ('operando sobre el nivel, se recomienda abrir las puerta ')
    else :
        print ('medicion promedio ingresada es invalida')