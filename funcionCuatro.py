#Evaluar las bicicletas segun la ecuacion de negocio

def evaluar_bicicleta(promedioEstabilidad,promedioEficiencia,PromedioParecido):
    evaluacion=0.4*promedioEstabilidad+0.3*promedioEficiencia+0.3*PromedioParecido
    return evaluacion