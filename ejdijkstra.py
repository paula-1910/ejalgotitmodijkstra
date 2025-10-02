import heapq

def dijkstra(grafo, origen):
    # Inicializamos distancias infinitas
    distancias = {nodo: float('inf') for nodo in grafo}
    distancias[origen] = 0
    
    # Cola de prioridad (min-heap)
    cola = [(0, origen)]
    
    # Diccionario para guardar el camino
    previo = {nodo: None for nodo in grafo}

    while cola:
        dist_actual, nodo_actual = heapq.heappop(cola)

        # Si la distancia es mayor que la ya registrada, saltamos
        if dist_actual > distancias[nodo_actual]:
            continue

        # Revisamos vecinos
        for vecino, peso in grafo[nodo_actual].items():
            nueva_dist = dist_actual + peso

            # Si encontramos un camino más corto
            if nueva_dist < distancias[vecino]:
                distancias[vecino] = nueva_dist
                previo[vecino] = nodo_actual
                heapq.heappush(cola, (nueva_dist, vecino))

    return distancias, previo


# Ejemplo de uso
grafo = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 5, 'D': 10},
    'C': {'A': 2, 'B': 5, 'D': 3},
    'D': {'B': 10, 'C': 3}
}

origen = 'A'
distancias, previo = dijkstra(grafo, origen)

print("Distancias mínimas desde el nodo", origen)
print(distancias)

print("\nNodo previo en el camino más corto:")
print(previo)
