# modelos.py — Clases propias del Metro.
# Estacion y LineaMetro son el código original de Rubén, tal cual.
# Viaje es la entidad principal; Conductor y Accion apoyan el flujo.


class Estacion:
    def __init__(self, nombre):
        self.nombre = nombre
        self.sig = None  # Estación siguiente
        self.ant = None  # Estación anterior


class LineaMetro:
    def __init__(self):
        self.cabeza = None
        self.actual = None  # Posición actual del tren

    def agregar_estacion(self, nombre):
        nueva = Estacion(nombre)
        if not self.cabeza:
            self.cabeza = nueva
            self.actual = nueva
            print(f"🚇 Tren iniciado en la terminal: {self.actual.nombre}")
            return

        # Recorrer hasta la última estación
        temp = self.cabeza
        while temp.sig:
            temp = temp.sig

        # Conexión en ambas direcciones
        temp.sig = nueva
        nueva.ant = temp
        print(f"🚇 Estación agregada: {nombre}")

    def avanzar(self):
        if self.actual and self.actual.sig:
            self.actual = self.actual.sig
            print(f"➡️ Avanzando a: {self.actual.nombre}")
        else:
            print("🔴 Llegaste a la estación final de la línea")

    def retroceder(self):
        if self.actual and self.actual.ant:
            self.actual = self.actual.ant
            print(f"⬅️ Retrocediendo a: {self.actual.nombre}")
        else:
            print("🔴 Estás en la primera estación de la línea")


class Viaje:
    """Entidad principal del sistema.

    id: clave única del viaje.
    linea: número de línea (1, 2 o 3).
    hora_salida: texto "HH:MM" (se compara en minutos).
    pasajeros: número de pasajeros del viaje.
    estado: programado | en ruta | completado.
    conductor: nombre del conductor asignado (o None).
    anden: tupla (fila, columna) de la matriz (o None).
    estacion_actual: puntero al nodo Estacion donde va el tren.
    """

    def __init__(self, id_viaje, linea, hora_salida, pasajeros):
        self.id = id_viaje
        self.linea = linea
        self.hora_salida = hora_salida
        self.pasajeros = pasajeros
        self.estado = "programado"
        self.conductor = None
        self.anden = None
        self.estacion_actual = None

    def __str__(self):
        conductor = self.conductor if self.conductor else "sin asignar"
        if self.anden is not None:
            anden = "L{}-A{}".format(self.anden[0] + 1, self.anden[1] + 1)
        else:
            anden = "sin andén"
        if self.estacion_actual is not None:
            estacion = self.estacion_actual.nombre
        else:
            estacion = "—"
        return ("Viaje {} | Línea {} | Salida {} | {} pasajeros | {} | "
                "Conductor: {} | Andén: {} | Estación: {}").format(
                    self.id, self.linea, self.hora_salida, self.pasajeros,
                    self.estado, conductor, anden, estacion)


class Conductor:
    """Conductor del Metro. Gira en la lista circular de turnos."""

    def __init__(self, nombre):
        self.nombre = nombre

    def __str__(self):
        return self.nombre


class Accion:
    """Una acción reversible del historial (para Deshacer).

    tipo: programar | despachar | completar | mover.
    viaje: el viaje afectado.
    anden: andén usado (despachar / completar).
    estacion_anterior: estación donde estaba el viaje antes de moverse.
    """

    def __init__(self, tipo, viaje, anden=None, estacion_anterior=None):
        self.tipo = tipo
        self.viaje = viaje
        self.anden = anden
        self.estacion_anterior = estacion_anterior

    def __str__(self):
        if self.tipo == "programar":
            return "Programar viaje {}".format(self.viaje.id)
        if self.tipo == "despachar":
            return "Despachar viaje {} al andén L{}-A{}".format(
                self.viaje.id, self.anden[0] + 1, self.anden[1] + 1)
        if self.tipo == "completar":
            return "Completar viaje {} (andén L{}-A{} libre)".format(
                self.viaje.id, self.anden[0] + 1, self.anden[1] + 1)
        if self.tipo == "mover":
            return "Mover viaje {} a {}".format(
                self.viaje.id, self.viaje.estacion_actual.nombre)
        return self.tipo
