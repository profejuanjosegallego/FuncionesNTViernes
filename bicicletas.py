#Crear una lista de 30 estudiantes


#crear una lista de 20 calificaciones de eficiencia
#crear una lista de 20 calificaciones de apariencia
#crear una lista de 20 calificaciones de estabilidad
#calcular el promedio de las notas
#evaluar la bicicleta ganadora

from funcionUno import crear_lista_estudiantes
from funcionDos import crear_lista_notas
from funciontres import calcular_Promedio_Notas
from funcionCuatro import evaluar_bicicletas

#Equipo 1
EquipoUno = crear_lista_estudiantes(4)
notasEficienciaequipoUno = crear_lista_notas (20)
notasParecidoequipoUno = crear_lista_notas (20)
notasEstabilidadequipoUno = crear_lista_notas (20)

promedioEficienciaequipoUno = calcular_Promedio_Notas (notasEficienciaequipoUno)
promedioParecidoequipoUno = calcular_Promedio_Notas (notasParecidoequipoUno)
promedioEstabilidadequipoUno = calcular_Promedio_Notas (notasEstabilidadequipoUno)

evaluacion = evaluar_bicicletas(promedioEficienciaequipoUno,promedioEstabilidadequipoUno,promedioParecidoequipoUno)

print(f'el resultado global del equipo fue  {evaluacion}')


#Equipo 2
