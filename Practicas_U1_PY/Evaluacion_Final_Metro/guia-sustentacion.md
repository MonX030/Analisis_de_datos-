# Guía de sustentación — Metro: operación de viajes

**Evaluación Final de Estructura de Datos — UTXJ, 4C**
**Tema:** el Metro. **Entidad principal:** Viaje (id, línea, hora de salida,
pasajeros, estado).

## 1. Cómo fluye un viaje por las 5 estructuras

Un viaje nace programado y muere en la bitácora. Este es el recorrido completo:

1. **Cola (FIFO) — viajes programados.** El viaje se crea con
   `programar_viaje()` y entra por el final de la cola (`enqueue`). Sale por el
   frente (`dequeue`): el primero que se programó es el primero que se despacha.
2. **Matriz 2D (3 líneas × 4 andenes) — andenes.** Al despachar, el sistema
   busca la primera celda libre con `buscar_libre()` y la ocupa con el viaje.
   La fila es la línea y la columna es el andén. Es el único lugar del proyecto
   donde se permite usar listas de Python (la rejilla se inicializa con `None`).
3. **Lista Doblemente Enlazada — viajes activos en ruta.** El viaje despachado
   se inserta al final de la lista doble. Desde ahí se puede recorrer hacia
   adelante y hacia atrás, y se puede eliminar en un extremo o en medio sin
   perder referencias (se re-enlazan los vecinos). El viaje lleva un puntero
   `estacion_actual` a un nodo `Estacion` de su línea.
4. **Lista Doblemente Enlazada de estaciones (código de Rubén).** Cada línea es
   una `LineaMetro` con sus estaciones enlazadas en ambas direcciones
   (`sig` / `ant`). El viaje avanza con `estacion_actual = estacion_actual.sig`
   y retrocede con `.ant`. El tren de la línea se mueve con `avanzar()` y
   `retroceder()` (opción 16 del menú).
5. **Lista Simplemente Enlazada — bitácora de viajes completados.** Al
   completar un viaje se elimina de la lista doble, se libera su andén y se
   inserta al final de la bitácora (`insertar_final`). La bitácora se recorre
   en orden de llegada y se puede buscar un viaje por su id.
6. **Reportes ordenados.** Desde la bitácora se genera una copia (nodos nuevos
   con los mismos viajes) y se ordena con Quicksort o con Burbuja, por hora de
   salida o por número de pasajeros. La bitácora original no se toca.

**Ejemplo concreto:** el Viaje 3 (Línea 2, 07:00, 200 pasajeros) se programa y
entra a la cola; al despacharlo ocupa el andén L1-A3 de la matriz (primera celda
libre) y pasa a la lista doble de activos con conductor Ana Torres; avanza de
Estación Norte a Estación Mercado y a Estación Hospital; al completarlo, su
andén queda libre y el viaje se guarda al final de la bitácora.

## 2. Qué hace cada estructura

| Estructura | Archivo | Uso en el Metro |
|---|---|---|
| `NodoSimple` / `NodoDoble` | `nodos.py` | Unidad de memoria: dato + puntero(s). Todo se enlaza con referencias. |
| `Matriz` (3 × 4) | `estructuras.py` | Andenes: `ocupar`, `liberar`, `buscar_libre`, `esta_llena`, `mostrar`. |
| `Cola` (FIFO) | `estructuras.py` | Viajes programados: `enqueue`, `dequeue`, `peek`, `is_empty`. |
| `ListaDoble` | `estructuras.py` | Viajes activos: inserción en extremos, `buscar_por_id`, `eliminar_por_id`, recorrido ida y vuelta. |
| `LineaMetro` (doble, de estaciones) | `modelos.py` | Estaciones de cada línea (código de Rubén): `agregar_estacion`, `avanzar`, `retroceder`. |
| `ListaCircular` | `estructuras.py` | Conductores en turno: `ultimo.siguiente = primero`, puntero `turno` que rota con `siguiente_turno()`. |
| `Pila` (LIFO) | `estructuras.py` | Historial de acciones: `push`, `pop`, `peek`, `is_empty`. Deshacer revierte la última acción. |
| `ListaSimple` | `estructuras.py` | Bitácora: `insertar_inicio`, `insertar_final`, `buscar_por_clave`, `recorrer`. |

## 3. Qué hacen los dos algoritmos

Ambos están en `ordenamiento.py` y ordenan una **copia** de la bitácora (nodos
nuevos, mismos viajes). Los criterios se comparan con `comparar(v1, v2,
criterio)`: `"hora"` convierte `"HH:MM"` a minutos, `"pasajeros"` compara el
número directo. Nunca se usa `.sort()` ni `sorted()` ni se convierte nada a
lista de Python.

- **Burbuja:** pasadas de izquierda a derecha sobre la cadena de nodos. Cada
  par de nodos adyacentes fuera de orden **intercambia su dato** (los nodos no
  se mueven). Se repite hasta una pasada completa sin intercambios. Es el más
  fácil de explicar: "comparo vecinos y los cambio de lugar hasta que todo
  queda en orden".
- **Quicksort:** toma el dato del primer nodo como pivote y reparte los demás
  en tres cadenas **re-enlazando los nodos** (sin crear nodos nuevos):
  menores, iguales y mayores al pivote. Ordena menores y mayores por
  recursión y concatena: menores + iguales + mayores. Es el más rápido de los
  dos y el que muestra dominio de punteros: hay que cuidar que ningún nodo se
  pierda al repartir y al concatenar.

## 4. Traza de punteros (para defender en vivo)

### a) Agregar una estación a la Línea 1

Estado inicial: `Central <-> Universidad <-> Aeropuerto`.
`cabeza = Central`, `actual = Central`.

1. `agregar_estacion("Estación Museo")`: se crea el nodo `Museo` con
   `sig = None`, `ant = None`.
2. Se recorre desde `cabeza` hasta el último: `temp` llega a `Aeropuerto`
   (su `sig` es `None`).
3. Se enlaza en ambas direcciones: `Aeropuerto.sig = Museo` y
   `Museo.ant = Aeropuerto`.
4. Resultado: `Central <-> Universidad <-> Aeropuerto <-> Museo`. La cabeza
   no cambia.

### b) Avanzar el tren (opción 16, Línea 1)

Estado: `actual = Central`.

1. `avanzar()`: `actual.sig` es `Universidad` (existe) → `actual = Universidad`
   e imprime "Avanzando a: Estación Universidad".
2. `avanzar()`: `actual.sig` es `Aeropuerto` → `actual = Aeropuerto`.
3. `avanzar()`: `actual.sig` es `None` → imprime "Llegaste a la estación
   final de la línea" y `actual` no se mueve.
4. `retroceder()`: `actual.ant` es `Universidad` → `actual = Universidad`.

### c) Completar un viaje (el Viaje 3, en medio de la lista doble)

Estado: activos `V1 <-> V2 <-> V3 <-> V4`, el Viaje 3 ocupa el andén (0, 2).

1. `buscar_por_id(3)` recorre desde `cabeza` hasta encontrar el nodo del V3.
2. `eliminar_por_id(3)`: el vecino anterior (V2) apunta a `siguiente = V4` y
   el vecino siguiente (V4) apunta a `anterior = V2`. El nodo V3 queda con
   `sig = None` y `ant = None`. Lista resultante: `V1 <-> V2 <-> V4`.
3. `matriz.liberar(0, 2)`: la celda (0, 2) vuelve a `None` (andén libre).
4. `bitacora.insertar_final(V3)`: se recorre la bitácora hasta su último nodo
   y su `siguiente` apunta al nodo nuevo con el V3; `estado = "completado"`.
5. Se guarda la acción en la pila. Si se pulsa Deshacer, el V3 vuelve a la
   lista doble, recupera su andén y sale de la bitácora.

### d) La lista circular no se cicla al imprimir

`mostrar()` de `ListaCircular` usa un contador: recorre exactamente
`tamano` nodos y se detiene. Aunque `ultimo.siguiente = primero`, el
contador impide el ciclo infinito.

## 5. Casos borde que el programa ya maneja

- Cola vacía al despachar → "La cola está vacía".
- Matriz llena al despachar → el viaje sigue en la cola, nada se pierde.
- Pila vacía al deshacer → "No hay acciones para deshacer".
- Avanzar en la estación final / retroceder en la primera → aviso, sin moverse.
- Bitácora vacía al reportar → los reportes salen vacíos, sin errores.
- ID duplicado al programar → se rechaza.
- Hora mal escrita → se pide de nuevo en formato HH:MM.

## 6. Archivos del proyecto

- `nodos.py` — `NodoSimple` y `NodoDoble`.
- `modelos.py` — `Estacion` y `LineaMetro` (código original de Rubén),
  `Viaje`, `Conductor`, `Accion`.
- `estructuras.py` — `Matriz`, `Cola`, `Pila`, `ListaSimple`, `ListaDoble`,
  `ListaCircular`.
- `ordenamiento.py` — `burbuja`, `quicksort` y `comparar`.
- `main.py` — menú de consola, datos precargados (10 viajes, 3 líneas,
  4 conductores) y manejo de excepciones con `try/except`.
- `transcripcion-prueba.txt` — salida real de la prueba de todas las
  opciones del menú (solo en local, no se sube al repo).

## 7. Declaración de uso de IA

Declaramos que este proyecto fue desarrollado por nosotros como bina para la
Evaluación Final de Estructura de Datos. La inteligencia artificial se utilizó
como apoyo para organizar la arquitectura del proyecto (los 5 archivos),
revisar la lógica de punteros de las listas y redactar esta guía de
sustentación. El código fue revisado, probado y entendido por ambos
integrantes: sabemos explicar cada estructura, cada algoritmo y la traza de
punteros de la sección 4, y podemos modificar el código en vivo si el docente
lo pide. Las clases `Estacion` y `LineaMetro` son código propio previo de uno
de los integrantes, conservado sin cambios.

Nombre: Rubén Morales Reyes — Matrícula: 250854
Compañero/a de bina: ______
Fecha: ______
