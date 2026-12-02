# main.py — Metro: sistema de operación de viajes.
# Menú de consola en español. Integra todas las estructuras en un
# solo flujo: Cola -> Matriz -> Lista Doble -> Lista Simple -> reporte.
#
# Cómo se ejecuta:
#   python3 main.py
# Al arrancar carga 10 viajes, 3 líneas con sus estaciones y
# 4 conductores, para demostrar todo sin capturar desde cero.


from modelos import LineaMetro, Viaje, Conductor, Accion
from estructuras import Matriz, ListaSimple, ListaDoble, ListaCircular, Pila, Cola
from ordenamiento import burbuja, quicksort

# ---- Estado global del sistema ----
matriz = Matriz(3, 4)          # 3 líneas x 4 andenes
cola_viajes = Cola()           # viajes programados (FIFO)
activos = ListaDoble()         # viajes en ruta
bitacora = ListaSimple()       # viajes completados
conductores = ListaCircular()  # conductores en turno rotativo
historial = Pila()             # acciones para Deshacer (LIFO)

linea1 = LineaMetro()
linea2 = LineaMetro()
linea3 = LineaMetro()


def elegir_linea(numero):
    """Devuelve la LineaMetro 1, 2 o 3. None si el número no vale."""
    if numero == 1:
        return linea1
    if numero == 2:
        return linea2
    if numero == 3:
        return linea3
    return None


def cargar_datos():
    """Datos precargados: 10 viajes, 3 líneas, 4 conductores."""
    print("Cargando datos de prueba...")

    # Estaciones de cada línea (código de Rubén: lista doble de estaciones)
    linea1.agregar_estacion("Estación Central")
    linea1.agregar_estacion("Estación Universidad")
    linea1.agregar_estacion("Estación Aeropuerto")

    linea2.agregar_estacion("Estación Norte")
    linea2.agregar_estacion("Estación Mercado")
    linea2.agregar_estacion("Estación Hospital")

    linea3.agregar_estacion("Estación Sur")
    linea3.agregar_estacion("Estación Parque")
    linea3.agregar_estacion("Estación Terminal")

    # Conductores en turno rotativo (lista circular)
    conductores.agregar(Conductor("Ana Torres"))
    conductores.agregar(Conductor("Luis Pérez"))
    conductores.agregar(Conductor("María Gómez"))
    conductores.agregar(Conductor("Carlos Ruiz"))

    # Viajes programados (cola FIFO): id, línea, hora, pasajeros
    cola_viajes.enqueue(Viaje(1, 1, "06:00", 120))
    cola_viajes.enqueue(Viaje(2, 1, "06:30", 85))
    cola_viajes.enqueue(Viaje(3, 2, "07:00", 200))
    cola_viajes.enqueue(Viaje(4, 3, "07:15", 60))
    cola_viajes.enqueue(Viaje(5, 1, "08:00", 150))
    cola_viajes.enqueue(Viaje(6, 2, "08:30", 95))
    cola_viajes.enqueue(Viaje(7, 3, "09:00", 180))
    cola_viajes.enqueue(Viaje(8, 1, "09:30", 70))
    cola_viajes.enqueue(Viaje(9, 2, "10:00", 130))
    cola_viajes.enqueue(Viaje(10, 3, "10:30", 110))

    print("Datos listos: 10 viajes en cola, 3 líneas, 4 conductores.")


def leer_entero(mensaje):
    """Lee un entero con try/except. Devuelve None si no es número."""
    try:
        return int(input(mensaje))
    except ValueError:
        print("Error: escribe un número entero.")
        return None


def leer_hora(mensaje):
    """Lee una hora "HH:MM" y la valida. Devuelve None si no vale."""
    texto = input(mensaje).strip()
    try:
        if len(texto) != 5 or texto[2] != ":":
            raise ValueError("formato")
        horas = int(texto[:2])
        mins = int(texto[3:])
        if horas < 0 or horas > 23 or mins < 0 or mins > 59:
            raise ValueError("rango")
        return texto
    except ValueError:
        print("Error: la hora debe ser HH:MM, por ejemplo 07:30.")
        return None


def viaje_existe(id_viaje):
    """True si el id ya está en cola, activos o bitácora."""
    actual = cola_viajes.frente
    while actual is not None:
        if actual.dato.id == id_viaje:
            return True
        actual = actual.siguiente
    if activos.buscar_por_id(id_viaje) is not None:
        return True
    if bitacora.buscar_por_clave(id_viaje) is not None:
        return True
    return False


def programar_viaje():
    print("\n--- Programar un viaje nuevo ---")
    id_viaje = leer_entero("ID del viaje: ")
    if id_viaje is None:
        return
    if viaje_existe(id_viaje):
        print("Error: ya existe un viaje con el id {}.".format(id_viaje))
        return
    numero_linea = leer_entero("Línea (1, 2 o 3): ")
    if numero_linea is None:
        return
    if elegir_linea(numero_linea) is None:
        print("Error: la línea debe ser 1, 2 o 3.")
        return
    hora = leer_hora("Hora de salida (HH:MM): ")
    if hora is None:
        return
    pasajeros = leer_entero("Número de pasajeros: ")
    if pasajeros is None:
        return
    if pasajeros < 0:
        print("Error: los pasajeros no pueden ser negativos.")
        return
    viaje = Viaje(id_viaje, numero_linea, hora, pasajeros)
    cola_viajes.enqueue(viaje)
    historial.push(Accion("programar", viaje))
    print("Viaje {} programado y en cola.".format(id_viaje))


def despachar_viaje():
    print("\n--- Despachar el siguiente viaje ---")
    if cola_viajes.is_empty():
        print("La cola está vacía: no hay viajes por despachar.")
        return
    viaje = cola_viajes.peek()
    libre = matriz.buscar_libre()
    if libre is None:
        print("Matriz llena: no hay andenes libres. "
              "El viaje {} sigue en la cola.".format(viaje.id))
        return
    viaje = cola_viajes.dequeue()
    fila, columna = libre
    matriz.ocupar(fila, columna, viaje)
    viaje.anden = (fila, columna)
    viaje.estado = "en ruta"
    linea = elegir_linea(viaje.linea)
    viaje.estacion_actual = linea.cabeza
    conductor = conductores.conductor_en_turno()
    viaje.conductor = conductor.nombre if conductor is not None else None
    conductores.siguiente_turno()
    activos.insertar_final(viaje)
    historial.push(Accion("despachar", viaje, anden=(fila, columna)))
    print("Viaje {} despachado al andén L{}-A{} con conductor {}.".format(
        viaje.id, fila + 1, columna + 1, viaje.conductor))
    print("Sale desde: {}".format(viaje.estacion_actual.nombre))


def mover_viaje(avanzar):
    if avanzar:
        print("\n--- Avanzar un viaje a la siguiente estación ---")
    else:
        print("\n--- Retroceder un viaje a la estación anterior ---")
    if activos.esta_vacia():
        print("No hay viajes activos en ruta.")
        return
    id_viaje = leer_entero("ID del viaje: ")
    if id_viaje is None:
        return
    viaje = activos.buscar_por_id(id_viaje)
    if viaje is None:
        print("Error: el viaje {} no está activo.".format(id_viaje))
        return
    if viaje.estacion_actual is None:
        print("Error: el viaje no tiene estación asignada.")
        return
    if avanzar:
        siguiente = viaje.estacion_actual.sig
        if siguiente is None:
            print("El viaje {} ya está en la estación final de su línea."
                  .format(id_viaje))
            return
        anterior = viaje.estacion_actual
        viaje.estacion_actual = siguiente
        historial.push(Accion("mover", viaje, estacion_anterior=anterior))
        print("Viaje {} avanzó a: {}".format(id_viaje, siguiente.nombre))
    else:
        anterior_est = viaje.estacion_actual.ant
        if anterior_est is None:
            print("El viaje {} ya está en la primera estación de su línea."
                  .format(id_viaje))
            return
        anterior = viaje.estacion_actual
        viaje.estacion_actual = anterior_est
        historial.push(Accion("mover", viaje, estacion_anterior=anterior))
        print("Viaje {} retrocedió a: {}".format(id_viaje, anterior_est.nombre))


def completar_viaje():
    print("\n--- Completar un viaje ---")
    if activos.esta_vacia():
        print("No hay viajes activos en ruta.")
        return
    id_viaje = leer_entero("ID del viaje: ")
    if id_viaje is None:
        return
    viaje = activos.buscar_por_id(id_viaje)
    if viaje is None:
        print("Error: el viaje {} no está activo.".format(id_viaje))
        return
    anden = viaje.anden
    activos.eliminar_por_id(id_viaje)
    if anden is not None:
        matriz.liberar(anden[0], anden[1])
    viaje.estado = "completado"
    viaje.anden = None
    bitacora.insertar_final(viaje)
    historial.push(Accion("completar", viaje, anden=anden))
    print("Viaje {} completado: pasó a la bitácora y su andén quedó libre."
          .format(id_viaje))


def deshacer():
    print("\n--- Deshacer la última acción ---")
    accion = historial.pop()
    if accion is None:
        print("No hay acciones para deshacer (historial vacío).")
        return
    viaje = accion.viaje
    if accion.tipo == "programar":
        cola_viajes.eliminar_por_id(viaje.id)
        print("Deshecho: el viaje {} salió de la cola.".format(viaje.id))
    elif accion.tipo == "despachar":
        activos.eliminar_por_id(viaje.id)
        if accion.anden is not None:
            matriz.liberar(accion.anden[0], accion.anden[1])
        viaje.estado = "programado"
        viaje.anden = None
        viaje.conductor = None
        viaje.estacion_actual = None
        cola_viajes.enqueue(viaje)
        print("Deshecho: el viaje {} volvió a la cola y su andén quedó "
              "libre.".format(viaje.id))
    elif accion.tipo == "completar":
        bitacora.eliminar_por_id(viaje.id)
        viaje.estado = "en ruta"
        viaje.anden = accion.anden
        if accion.anden is not None:
            matriz.ocupar(accion.anden[0], accion.anden[1], viaje)
        activos.insertar_final(viaje)
        print("Deshecho: el viaje {} volvió a estar en ruta.".format(viaje.id))
    elif accion.tipo == "mover":
        viaje.estacion_actual = accion.estacion_anterior
        print("Deshecho: el viaje {} volvió a {}."
              .format(viaje.id, accion.estacion_anterior.nombre))
    else:
        print("Acción desconocida: no se pudo deshacer.")


def reportes_ordenados():
    while True:
        print("\n--- Reportes ordenados (desde la bitácora) ---")
        print("1. Quicksort por hora de salida")
        print("2. Burbuja por número de pasajeros")
        print("3. Quicksort por número de pasajeros")
        print("4. Burbuja por hora de salida")
        print("5. Volver al menú principal")
        opcion = leer_entero("Elige una opción: ")
        if opcion is None:
            continue
        if opcion == 5:
            return
        if opcion == 1:
            ordenada = quicksort(bitacora, "hora")
            print("\nReporte Quicksort — por hora de salida:")
            print(ordenada.recorrer())
        elif opcion == 2:
            ordenada = burbuja(bitacora, "pasajeros")
            print("\nReporte Burbuja — por número de pasajeros:")
            print(ordenada.recorrer())
        elif opcion == 3:
            ordenada = quicksort(bitacora, "pasajeros")
            print("\nReporte Quicksort — por número de pasajeros:")
            print(ordenada.recorrer())
        elif opcion == 4:
            ordenada = burbuja(bitacora, "hora")
            print("\nReporte Burbuja — por hora de salida:")
            print(ordenada.recorrer())
        else:
            print("Opción no válida.")


def buscar_en_bitacora():
    print("\n--- Buscar un viaje en la bitácora ---")
    id_viaje = leer_entero("ID del viaje: ")
    if id_viaje is None:
        return
    viaje = bitacora.buscar_por_clave(id_viaje)
    if viaje is None:
        print("El viaje {} no está en la bitácora.".format(id_viaje))
    else:
        print("Encontrado: {}".format(viaje))


def agregar_estacion():
    print("\n--- Agregar una estación a una línea ---")
    numero = leer_entero("Línea (1, 2 o 3): ")
    if numero is None:
        return
    linea = elegir_linea(numero)
    if linea is None:
        print("Error: la línea debe ser 1, 2 o 3.")
        return
    nombre = input("Nombre de la estación: ").strip()
    if not nombre:
        print("Error: el nombre no puede estar vacío.")
        return
    linea.agregar_estacion(nombre)


def mover_tren_linea():
    print("\n--- Mover el tren de una línea ---")
    numero = leer_entero("Línea (1, 2 o 3): ")
    if numero is None:
        return
    linea = elegir_linea(numero)
    if linea is None:
        print("Error: la línea debe ser 1, 2 o 3.")
        return
    print("1. Avanzar")
    print("2. Retroceder")
    direccion = leer_entero("Elige: ")
    if direccion == 1:
        linea.avanzar()
    elif direccion == 2:
        linea.retroceder()
    else:
        print("Opción no válida.")


def mostrar_menu():
    print("\n========== METRO — OPERACIÓN DE VIAJES ==========")
    print("1.  Ver matriz de andenes")
    print("2.  Ver cola de viajes programados")
    print("3.  Programar un viaje nuevo")
    print("4.  Despachar el siguiente viaje (cola -> andén -> en ruta)")
    print("5.  Ver viajes activos (ida y vuelta)")
    print("6.  Avanzar un viaje a la siguiente estación")
    print("7.  Retroceder un viaje a la estación anterior")
    print("8.  Completar un viaje (pasa a la bitácora)")
    print("9.  Ver bitácora de viajes completados")
    print("10. Reportes ordenados")
    print("11. Ver conductores y rotar el turno")
    print("12. Deshacer la última acción")
    print("13. Ver historial de acciones")
    print("14. Buscar un viaje en la bitácora")
    print("15. Agregar una estación a una línea")
    print("16. Mover el tren de una línea (avanzar / retroceder)")
    print("0.  Salir")
    print("=================================================")


def main():
    print("METRO — Sistema de operación de viajes")
    print("Estructura de Datos — Evaluación Final")
    cargar_datos()
    while True:
        try:
            mostrar_menu()
            opcion = leer_entero("Elige una opción: ")
            if opcion is None:
                continue
            if opcion == 0:
                print("Saliendo del sistema. ¡Buen viaje!")
                break
            elif opcion == 1:
                print()
                print(matriz.mostrar())
            elif opcion == 2:
                print()
                print(cola_viajes.mostrar())
            elif opcion == 3:
                programar_viaje()
            elif opcion == 4:
                despachar_viaje()
            elif opcion == 5:
                print()
                print(activos.recorrer())
                print(activos.recorrer_inverso())
            elif opcion == 6:
                mover_viaje(True)
            elif opcion == 7:
                mover_viaje(False)
            elif opcion == 8:
                completar_viaje()
            elif opcion == 9:
                print()
                print(bitacora.recorrer())
            elif opcion == 10:
                reportes_ordenados()
            elif opcion == 11:
                print()
                print(conductores.mostrar())
                siguiente = conductores.siguiente_turno()
                if siguiente is not None:
                    print("Turno rotado. Ahora le toca a: {}"
                          .format(siguiente))
            elif opcion == 12:
                deshacer()
            elif opcion == 13:
                print()
                print(historial.mostrar())
            elif opcion == 14:
                buscar_en_bitacora()
            elif opcion == 15:
                agregar_estacion()
            elif opcion == 16:
                mover_tren_linea()
            else:
                print("Opción no válida. Elige un número del menú.")
        except (ValueError, TypeError) as error:
            print("Error de datos: {}".format(error))
        except KeyboardInterrupt:
            print("\nSaliendo del sistema. ¡Buen viaje!")
            break
        except Exception as error:
            print("Error inesperado: {}".format(error))


if __name__ == "__main__":
    main()
