# estructuras.py — Matriz, Cola, Pila y las 3 listas enlazadas.
# Todo opera con referencias de nodos. La matriz es el ÚNICO lugar
# donde se permite usar listas de Python (rejilla fija de None).


from nodos import NodoSimple, NodoDoble


class Matriz:
    """Rejilla fija de andenes: filas = líneas, columnas = andenes.

    Ejemplo 3 x 4: la fila 0 es la Línea 1, la columna 0 es el andén 1.
    Cada celda guarda un Viaje o None (andén libre).
    """

    def __init__(self, filas, columnas):
        self.filas = filas
        self.columnas = columnas
        self.rejilla = [[None] * columnas for _ in range(filas)]

    def ocupar(self, fila, columna, viaje):
        """Ocupa la celda si existe y está libre. False si no se puede."""
        if fila < 0 or fila >= self.filas:
            return False
        if columna < 0 or columna >= self.columnas:
            return False
        if self.rejilla[fila][columna] is not None:
            return False
        self.rejilla[fila][columna] = viaje
        return True

    def liberar(self, fila, columna):
        """Libera la celda. False si no existe o ya estaba libre."""
        if fila < 0 or fila >= self.filas:
            return False
        if columna < 0 or columna >= self.columnas:
            return False
        if self.rejilla[fila][columna] is None:
            return False
        self.rejilla[fila][columna] = None
        return True

    def obtener(self, fila, columna):
        if fila < 0 or fila >= self.filas:
            return None
        if columna < 0 or columna >= self.columnas:
            return None
        return self.rejilla[fila][columna]

    def buscar_libre(self):
        """Primera celda libre, recorriendo fila por fila. None si llena."""
        fila = 0
        while fila < self.filas:
            columna = 0
            while columna < self.columnas:
                if self.rejilla[fila][columna] is None:
                    return (fila, columna)
                columna += 1
            fila += 1
        return None

    def esta_llena(self):
        return self.buscar_libre() is None

    def mostrar(self):
        texto = "ANDENES (filas = líneas, columnas = andenes)\n"
        fila = 0
        while fila < self.filas:
            texto += "Línea {}: ".format(fila + 1)
            columna = 0
            while columna < self.columnas:
                viaje = self.rejilla[fila][columna]
                if viaje is None:
                    texto += "[  --  ] "
                else:
                    texto += "[ V{:<3} ] ".format(viaje.id)
                columna += 1
            texto += "\n"
            fila += 1
        return texto


class Cola:
    """Cola FIFO: viajes programados esperando salir.

    enqueue: entra por el final. dequeue: sale por el frente.
    """

    def __init__(self):
        self.frente = None
        self.final = None
        self.tamano = 0

    def is_empty(self):
        return self.frente is None

    def enqueue(self, dato):
        nuevo = NodoSimple(dato)
        if self.is_empty():
            self.frente = nuevo
            self.final = nuevo
        else:
            self.final.siguiente = nuevo
            self.final = nuevo
        self.tamano += 1

    def dequeue(self):
        """Saca el primer elemento. None si la cola está vacía."""
        if self.is_empty():
            return None
        dato = self.frente.dato
        self.frente = self.frente.siguiente
        if self.frente is None:
            self.final = None
        self.tamano -= 1
        return dato

    def peek(self):
        """Mira el primer elemento sin sacarlo. None si está vacía."""
        if self.is_empty():
            return None
        return self.frente.dato

    def eliminar_por_id(self, id_viaje):
        """Saca un viaje por su id (lo usa Deshacer). False si no está."""
        if self.is_empty():
            return False
        if self.frente.dato.id == id_viaje:
            self.frente = self.frente.siguiente
            if self.frente is None:
                self.final = None
            self.tamano -= 1
            return True
        anterior = self.frente
        actual = self.frente.siguiente
        while actual is not None:
            if actual.dato.id == id_viaje:
                anterior.siguiente = actual.siguiente
                if actual is self.final:
                    self.final = anterior
                self.tamano -= 1
                return True
            anterior = actual
            actual = actual.siguiente
        return False

    def mostrar(self):
        if self.is_empty():
            return "Cola vacía: no hay viajes programados."
        texto = "Cola de viajes programados (frente -> final):\n"
        actual = self.frente
        posicion = 1
        while actual is not None:
            texto += "  {}. {}\n".format(posicion, actual.dato)
            actual = actual.siguiente
            posicion += 1
        return texto


class ListaSimple:
    """Lista simplemente enlazada: bitácora de viajes completados.

    Inserción al inicio y al final, búsqueda por clave (id del viaje)
    y recorrido lineal.
    """

    def __init__(self):
        self.cabeza = None
        self.tamano = 0

    def esta_vacia(self):
        return self.cabeza is None

    def insertar_inicio(self, dato):
        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.cabeza
        self.cabeza = nuevo
        self.tamano += 1

    def insertar_final(self, dato):
        nuevo = NodoSimple(dato)
        if self.esta_vacia():
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente is not None:
                actual = actual.siguiente
            actual.siguiente = nuevo
        self.tamano += 1

    def buscar_por_clave(self, id_viaje):
        """Busca un viaje por su id. Devuelve el viaje o None."""
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id == id_viaje:
                return actual.dato
            actual = actual.siguiente
        return None

    def eliminar_por_id(self, id_viaje):
        """Elimina un viaje por su id (lo usa Deshacer). False si no está."""
        if self.esta_vacia():
            return False
        if self.cabeza.dato.id == id_viaje:
            self.cabeza = self.cabeza.siguiente
            self.tamano -= 1
            return True
        anterior = self.cabeza
        actual = self.cabeza.siguiente
        while actual is not None:
            if actual.dato.id == id_viaje:
                anterior.siguiente = actual.siguiente
                self.tamano -= 1
                return True
            anterior = actual
            actual = actual.siguiente
        return False

    def recorrer(self):
        if self.esta_vacia():
            return "Bitácora vacía: aún no hay viajes completados."
        texto = "Bitácora de viajes completados (en orden de llegada):\n"
        actual = self.cabeza
        posicion = 1
        while actual is not None:
            texto += "  {}. {}\n".format(posicion, actual.dato)
            actual = actual.siguiente
            posicion += 1
        return texto


class ListaDoble:
    """Lista doblemente enlazada: viajes activos en ruta.

    Navegación bidireccional (siguiente / anterior) y eliminación
    en extremos o en posiciones intermedias.
    """

    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    def esta_vacia(self):
        return self.cabeza is None

    def insertar_inicio(self, dato):
        nuevo = NodoDoble(dato)
        if self.esta_vacia():
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            nuevo.siguiente = self.cabeza
            self.cabeza.anterior = nuevo
            self.cabeza = nuevo
        self.tamano += 1

    def insertar_final(self, dato):
        nuevo = NodoDoble(dato)
        if self.esta_vacia():
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo
        self.tamano += 1

    def buscar_por_id(self, id_viaje):
        """Busca un viaje por su id. Devuelve el viaje o None."""
        actual = self.cabeza
        while actual is not None:
            if actual.dato.id == id_viaje:
                return actual.dato
            actual = actual.siguiente
        return None

    def eliminar_por_id(self, id_viaje):
        """Elimina un viaje por su id, sea extremo o intermedio.

        Re-enlaza a los vecinos para no perder referencias.
        False si el viaje no está en la lista.
        """
        if self.esta_vacia():
            return False
        actual = self.cabeza
        while actual is not None and actual.dato.id != id_viaje:
            actual = actual.siguiente
        if actual is None:
            return False
        if actual.anterior is not None:
            actual.anterior.siguiente = actual.siguiente
        else:
            self.cabeza = actual.siguiente
        if actual.siguiente is not None:
            actual.siguiente.anterior = actual.anterior
        else:
            self.cola = actual.anterior
        actual.siguiente = None
        actual.anterior = None
        self.tamano -= 1
        return True

    def eliminar_inicio(self):
        if self.esta_vacia():
            return None
        dato = self.cabeza.dato
        self.cabeza = self.cabeza.siguiente
        if self.cabeza is not None:
            self.cabeza.anterior = None
        else:
            self.cola = None
        self.tamano -= 1
        return dato

    def eliminar_final(self):
        if self.esta_vacia():
            return None
        dato = self.cola.dato
        self.cola = self.cola.anterior
        if self.cola is not None:
            self.cola.siguiente = None
        else:
            self.cabeza = None
        self.tamano -= 1
        return dato

    def recorrer(self):
        if self.esta_vacia():
            return "No hay viajes activos en ruta."
        texto = "Viajes activos (de primero a último):\n"
        actual = self.cabeza
        posicion = 1
        while actual is not None:
            texto += "  {}. {}\n".format(posicion, actual.dato)
            actual = actual.siguiente
            posicion += 1
        return texto

    def recorrer_inverso(self):
        if self.esta_vacia():
            return "No hay viajes activos en ruta."
        texto = "Viajes activos (de último a primero):\n"
        actual = self.cola
        posicion = self.tamano
        while actual is not None:
            texto += "  {}. {}\n".format(posicion, actual.dato)
            actual = actual.anterior
            posicion -= 1
        return texto


class ListaCircular:
    """Lista circular: conductores en turno rotativo.

    El último nodo apunta al primero (ultimo.siguiente = primero)
    y el puntero 'turno' marca al conductor en turno actual.
    El recorrido usa un contador (nunca un while sin fin).
    """

    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.turno = None
        self.tamano = 0

    def esta_vacia(self):
        return self.primero is None

    def agregar(self, dato):
        nuevo = NodoSimple(dato)
        if self.esta_vacia():
            self.primero = nuevo
            self.ultimo = nuevo
            nuevo.siguiente = nuevo  # se apunta a sí mismo: círculo de 1
            self.turno = nuevo
        else:
            nuevo.siguiente = self.primero
            self.ultimo.siguiente = nuevo
            self.ultimo = nuevo
        self.tamano += 1

    def conductor_en_turno(self):
        if self.turno is None:
            return None
        return self.turno.dato

    def siguiente_turno(self):
        """Avanza el turno al siguiente conductor. Lo devuelve o None."""
        if self.turno is None:
            return None
        self.turno = self.turno.siguiente
        return self.turno.dato

    def mostrar(self):
        if self.esta_vacia():
            return "Sin conductores en turno."
        texto = "Conductores en turno rotativo (el círculo se cierra):\n"
        actual = self.primero
        contador = 0
        while contador < self.tamano:
            marca = "  <- EN TURNO" if actual is self.turno else ""
            texto += "  - {}{}\n".format(actual.dato, marca)
            actual = actual.siguiente
            contador += 1
        return texto


class Pila:
    """Pila LIFO: historial de acciones para Deshacer.

    push: guarda la acción arriba. pop: saca la última acción.
    """

    def __init__(self):
        self.tope = None
        self.tamano = 0

    def is_empty(self):
        return self.tope is None

    def push(self, dato):
        nuevo = NodoSimple(dato)
        nuevo.siguiente = self.tope
        self.tope = nuevo
        self.tamano += 1

    def pop(self):
        """Saca la última acción. None si la pila está vacía."""
        if self.is_empty():
            return None
        dato = self.tope.dato
        self.tope = self.tope.siguiente
        self.tamano -= 1
        return dato

    def peek(self):
        """Mira la última acción sin sacarla. None si está vacía."""
        if self.is_empty():
            return None
        return self.tope.dato

    def mostrar(self):
        if self.is_empty():
            return "Historial vacío: no hay acciones para deshacer."
        texto = "Historial de acciones (la última arriba):\n"
        actual = self.tope
        posicion = 1
        while actual is not None:
            texto += "  {}. {}\n".format(posicion, actual.dato)
            actual = actual.siguiente
            posicion += 1
        return texto
