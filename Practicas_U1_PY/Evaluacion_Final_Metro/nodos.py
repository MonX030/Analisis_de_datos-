# nodos.py — Nodos propios del proyecto Metro.
# Todo se enlaza con referencias de nodos: nada de listas de Python
# para las estructuras (la única excepción es la rejilla de la matriz).


class NodoSimple:
    """Nodo con un solo enlace (siguiente).

    Lo usan: Cola, Pila, ListaSimple y ListaCircular.
    """

    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class NodoDoble:
    """Nodo con dos enlaces (siguiente y anterior).

    Lo usa: ListaDoble (viajes activos en ruta).
    """

    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None
