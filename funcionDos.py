#crear una lista de 20 notas
import random
def crear_lista (cantidadElementos,rangoInicio,rangoFin):
    lista = []
    for _ in range (cantidadElementos):
        lista.append(random.randint(rangoInicio,rangoFin))
    return lista

