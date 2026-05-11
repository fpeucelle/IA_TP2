import heapq

def heuristica(actual, objetivo):
    """
    Simula la lectura del escáner 2D/3D.
    Calcula la distancia absoluta en línea recta hacia el orificio de montaje.
    """
    return abs(actual - objetivo)

def busqueda_heuristica_a_estrella(inicio, objetivo):
    """
    Implementa el algoritmo A*.
    Minimiza f(n) = g(n) + h(n) para encontrar la ruta mecánicamente más eficiente.
    """
    # La cola de prioridad guarda tuplas: (f_n, g_n, posicion_actual, camino_recorrido)
    cola_prioridad = []
    
    # Estado inicial
    h_inicial = heuristica(inicio, objetivo)
    heapq.heappush(cola_prioridad, (h_inicial, 0, inicio, [inicio]))
    visitados = set()

    print(f"--- Iniciando Búsqueda Heurística (A*) ---")
    print(f"Posición inicial (B): {inicio} | Posición objetivo (A): {objetivo}\n")

    nodos_explorados = 0

    while cola_prioridad:
        f_n, g_n, actual, camino = heapq.heappop(cola_prioridad)
        nodos_explorados += 1
        
        # Mostramos la evidencia matemática de la toma de decisión
        h_n = heuristica(actual, objetivo)
        print(f"Analizando posición: {actual} | Costo g(n): {g_n} | Distancia estimada h(n): {h_n} | f(n) total: {f_n}")

        # Prueba de objetivo
        if actual == objetivo:
            print(f"\n✅ ¡Objetivo de montaje encontrado!")
            print(f"Camino mecánico óptimo: {camino}")
            print(f"Total de tanteos (nodos explorados): {nodos_explorados}")
            return camino

        visitados.add(actual)

        # Generar sucesores (movimiento horizontal)
        sucesores = [actual - 1, actual + 1]
        
        for sucesor in sucesores:
            if sucesor not in visitados:
                # El costo de moverse un paso físico es 1
                nuevo_g = g_n + 1
                nuevo_h = heuristica(sucesor, objetivo)
                nuevo_f = nuevo_g + nuevo_h
                
                heapq.heappush(cola_prioridad, (nuevo_f, nuevo_g, sucesor, camino + [sucesor]))

    return None

# Ejecución de prueba
busqueda_heuristica_a_estrella(inicio=10, objetivo=15)