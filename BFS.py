from collections import deque

def busqueda_exhaustiva(inicio, objetivo):
    """
    Implementa una búsqueda ciega en amplitud (Breadth-First Search).
    El robot explora todas las posiciones adyacentes antes de avanzar más lejos.
    """
    visitados = set()
    # La cola guarda tuplas de (posicion_actual, camino_recorrido)
    cola = deque([(inicio, [inicio])]) 

    print(f"--- Iniciando Búsqueda Exhaustiva (Ciega) ---")
    print(f"Posición inicial (B): {inicio} | Posición objetivo (A): {objetivo}\n")

    nodos_explorados = 0

    while cola:
        actual, camino = cola.popleft()
        nodos_explorados += 1
        
        print(f"Tanteando posición: {actual}")

        # Prueba de objetivo
        if actual == objetivo:
            print(f"\n✅ ¡Objetivo de montaje encontrado!")
            print(f"Camino mecánico realizado: {camino}")
            print(f"Total de tanteos (nodos explorados): {nodos_explorados}")
            return camino

        visitados.add(actual)

        # Generar sucesores (movimiento horizontal: 1 paso a la izquierda y 1 a la derecha)
        sucesores = [actual - 1, actual + 1]
        
        for sucesor in sucesores:
            # Evitar ciclos: no explorar nodos ya visitados o que ya están en la cola
            en_cola = any(sucesor == estado for estado, _ in cola)
            if sucesor not in visitados and not en_cola:
                cola.append((sucesor, camino + [sucesor]))

    return None

# Ejecución de prueba
busqueda_exhaustiva(inicio=10, objetivo=15)