# Tipos de árboles - Estructura de Datos
# Ejemplo en Python: árbol binario de búsqueda
# Rubén Morales Reyes - 4C - 7 de diciembre de 2026
# Elaborado con apoyo de IA


class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.izquierda = None
        self.derecha = None


def insertar(raiz, dato):
    if raiz is None:
        return Nodo(dato)
    if dato < raiz.dato:
        raiz.izquierda = insertar(raiz.izquierda, dato)
    else:
        raiz.derecha = insertar(raiz.derecha, dato)
    return raiz


def enorden(raiz):
    if raiz:
        enorden(raiz.izquierda)
        print(raiz.dato, end=" ")
        enorden(raiz.derecha)


raiz = None
for dato in [10, 5, 15, 3, 7, 12, 20]:
    raiz = insertar(raiz, dato)

enorden(raiz)  # Salida: 3 5 7 10 12 15 20
print()
