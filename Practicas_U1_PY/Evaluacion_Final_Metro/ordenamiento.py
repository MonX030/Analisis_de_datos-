# ordenamiento.py — Quicksort y Burbuja sobre NODOS.
# Los dos algoritmos ordenan una COPIA de la bitácora (nodos nuevos
# con los mismos viajes), así la bitácora original queda en orden
# de llegada. Nunca se convierte nada a lista de Python ni se usa
# el ordenamiento nativo del lenguaje: todo se hace re-enlazando
# nodos o intercambiando el dato entre nodos adyacentes.


from estructuras import ListaSimple


def minutos(hora):
    """Convierte "HH:MM" a minutos desde las 00:00.

    Se busca el ":" y se corta el texto (sin usar split()).
    """
    i = hora.find(":")
    horas = int(hora[:i])
    mins = int(hora[i + 1:])
    return horas * 60 + mins


def comparar(viaje1, viaje2, criterio):
    """Compara dos viajes por un criterio.

    Devuelve -1 si viaje1 < viaje2, 0 si son iguales, 1 si mayor.
    criterio: "hora" (hora de salida) o "pasajeros".
    """
    if criterio == "hora":
        valor1 = minutos(viaje1.hora_salida)
        valor2 = minutos(viaje2.hora_salida)
    elif criterio == "pasajeros":
        valor1 = viaje1.pasajeros
        valor2 = viaje2.pasajeros
    else:
        raise ValueError("Criterio no válido: usa 'hora' o 'pasajeros'.")
    if valor1 < valor2:
        return -1
    if valor1 > valor2:
        return 1
    return 0


def clonar_lista_simple(lista):
    """Nueva ListaSimple con NODOS nuevos pero los MISMOS viajes.

    Sirve para ordenar sin tocar la bitácora original.
    """
    nueva = ListaSimple()
    actual = lista.cabeza
    while actual is not None:
        nueva.insertar_final(actual.dato)
        actual = actual.siguiente
    return nueva


# ---------------- Burbuja ----------------

def burbuja(lista, criterio):
    """Ordena una copia de la lista con el método Burbuja.

    Pasadas de izquierda a derecha: cada par de nodos adyacentes
    fuera de orden INTERCAMBIA SU DATO (los nodos no se mueven).
    Se repite hasta una pasada completa sin intercambios.
    Devuelve la lista nueva ordenada.
    """
    nueva = clonar_lista_simple(lista)
    if nueva.cabeza is None or nueva.cabeza.siguiente is None:
        return nueva
    hubo_cambio = True
    while hubo_cambio:
        hubo_cambio = False
        actual = nueva.cabeza
        while actual.siguiente is not None:
            if comparar(actual.dato, actual.siguiente.dato, criterio) > 0:
                actual.dato, actual.siguiente.dato = (
                    actual.siguiente.dato, actual.dato)
                hubo_cambio = True
            actual = actual.siguiente
    return nueva


# ---------------- Quicksort ----------------

def _agregar_al_final(cabeza, cola, nodo):
    """Cuelga un nodo al final de una cadena. Devuelve (cabeza, cola)."""
    if cabeza is None:
        return (nodo, nodo)
    cola.siguiente = nodo
    return (cabeza, nodo)


def _concatenar(cabeza1, cola1, cabeza2, cola2):
    """Une dos cadenas: cadena1 + cadena2. Devuelve (cabeza, cola)."""
    if cabeza1 is None:
        return (cabeza2, cola2)
    if cabeza2 is None:
        return (cabeza1, cola1)
    cola1.siguiente = cabeza2
    return (cabeza1, cola2)


def _quicksort_nodos(cabeza, criterio):
    """Quicksort recursivo sobre una cadena de nodos.

    Toma el dato del primer nodo como pivote y reparte los demás
    en tres cadenas RE-ENLAZANDO los nodos (sin crear nodos nuevos):
    menores, iguales y mayores al pivote. Ordena menores y mayores
    por recursión y concatena: menores + iguales + mayores.
    Devuelve (nueva_cabeza, nueva_cola).
    """
    if cabeza is None or cabeza.siguiente is None:
        return (cabeza, cabeza)

    pivote = cabeza.dato
    menor_cabeza = None
    menor_cola = None
    igual_cabeza = None
    igual_cola = None
    mayor_cabeza = None
    mayor_cola = None

    actual = cabeza
    while actual is not None:
        siguiente = actual.siguiente
        actual.siguiente = None
        resultado = comparar(actual.dato, pivote, criterio)
        if resultado < 0:
            menor_cabeza, menor_cola = _agregar_al_final(
                menor_cabeza, menor_cola, actual)
        elif resultado == 0:
            igual_cabeza, igual_cola = _agregar_al_final(
                igual_cabeza, igual_cola, actual)
        else:
            mayor_cabeza, mayor_cola = _agregar_al_final(
                mayor_cabeza, mayor_cola, actual)
        actual = siguiente

    menor_cabeza, menor_cola = _quicksort_nodos(menor_cabeza, criterio)
    mayor_cabeza, mayor_cola = _quicksort_nodos(mayor_cabeza, criterio)

    cabeza_final, cola_final = _concatenar(
        menor_cabeza, menor_cola, igual_cabeza, igual_cola)
    cabeza_final, cola_final = _concatenar(
        cabeza_final, cola_final, mayor_cabeza, mayor_cola)
    return (cabeza_final, cola_final)


def quicksort(lista, criterio):
    """Ordena una copia de la lista con Quicksort.

    Devuelve la lista nueva ordenada.
    """
    nueva = clonar_lista_simple(lista)
    cabeza_nueva, _cola_nueva = _quicksort_nodos(nueva.cabeza, criterio)
    nueva.cabeza = cabeza_nueva
    return nueva
