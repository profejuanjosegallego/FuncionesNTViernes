#crear una lista de 20 notas
import random
def crear_lista(cantidadElementos,rangoInicial,rangofinal):
    lista=[]
    for _ in range(cantidadElementos):
        lista.append(random.randint(rangoInicial,rangofinal))
    return lista


