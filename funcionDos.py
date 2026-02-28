#crear una lista de 20 notas
import random

def crear_lista(cantidadElementos,rangoInicial,rangoFinal):
    listas=[]
    for _ in range(cantidadElementos):
        listas.append(random.randint(rangoInicial,rangoFinal))
    return listas