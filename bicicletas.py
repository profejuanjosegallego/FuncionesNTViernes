from funcionUno import crear_lista_estudiantes
from funcionDos import crear_lista
from funcionTres import calcular_promedio_notas
from funcionCuatro import evaluar_bicicleta

#Equipo 1

equipoUno=crear_lista_estudiantes(4)

notasEficienciaEquipoUno=crear_lista(20)
notasParecidoEquipoUno=crear_lista(20)
notasEstabilidadEquipoUno=crear_lista(20)

promedioEficienciaUno=calcular_promedio_notas(notasEficienciaEquipoUno)
promedioParecidoUno=calcular_promedio_notas(notasParecidoEquipoUno)
promedioEstabilidadUno=calcular_promedio_notas(notasEstabilidadEquipoUno)

evaluacion=evaluar_bicicleta(promedioEstabilidadUno,promedioEficienciaUno,promedioParecidoUno)
print(f"La evaluacion del equipo uno es: {evaluacion}")
