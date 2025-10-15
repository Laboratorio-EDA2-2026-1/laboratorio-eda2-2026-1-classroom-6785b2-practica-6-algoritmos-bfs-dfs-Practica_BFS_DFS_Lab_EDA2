import time as tm
import numpy as np
from collections import deque

#Matriz de adyacencia
matriz_adyacencia = np.array([
    [0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0, 140, 118,   0,   0,  75], # Arad
    [0,   0,   0,   0,   0, 211,  90,   0,   0,   0,   0,   0,   0, 101,   0,   0,   0,  85,   0,   0], # Bucarest
    [0,   0,   0, 120,   0,   0,   0,   0,   0,   0,   0,   0,   0, 138, 146,   0,   0,   0,   0,   0], # Craiova
    [0,   0, 120,   0,   0,   0,   0,   0,   0,   0,  75,   0,   0,   0,   0,   0,   0,   0,   0,   0], # Drobeta
    [0,   0,   0,   0,   0,   0,   0,  86,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0], # Eforie
    [0, 211,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,  99,   0,   0,   0,   0], # Fagaras
    [0,  90,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0], # Giurgiu
    [0,   0,   0,   0,  86,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,  98,   0,   0], # Hirsova
    [0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,  87,   0,   0,   0,   0,   0,   0,  92,   0], # Iasi
    [0,   0,   0,   0,   0,   0,   0,   0,   0,   0,  70,   0,   0,   0,   0,   0, 111,   0,   0,   0], # Lugoj
    [0,   0,   0,  75,   0,   0,   0,   0,   0,  70,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0], # Mehadia
    [0,   0,   0,   0,   0,   0,   0,   0,  87,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0], # Neamt
    [0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0, 151,   0,   0,   0,  71], # Oradea
    [0, 101, 138,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,  97,   0,   0,   0,   0,   0], # Pitesti
    [0,   0, 146,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,  97,   0,  80,   0,   0,   0,   0], # R. Vilcea
    [140, 0,   0,   0,   0,  99,   0,   0,   0,   0,   0,   0, 151,   0,  80,   0,   0,   0,   0,   0], # Sibiu
    [118, 0,   0,   0,   0,   0,   0,   0,   0, 111,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0], # Timisoara
    [0,  85,   0,   0,   0,   0,   0,  98,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0, 142,   0], # Urziceni
    [0,   0,   0,   0,   0,   0,   0,   0,  92,   0,   0,   0,   0,   0,   0,   0,   0, 142,   0,   0], # Vaslui
    [75,  0,   0,   0,   0,   0,   0,   0,   0,   0,   0,   0,  71,   0,   0,   0,   0,   0,   0,   0]  # Zerind
])

#Creando una lista de ciudades para facilitar la eleccion de ciudad a ciudad al usuario
lista_ciudades_disponibles = [
    "Arad", "Bucarest", "Craiova", "Drobeta", "Eforie", "Fagaras", "Giurgiu", 
    "Hirsova", "Iasi", "Lugoj", "Mehadia", "Neamt", "Oradea", "Pitesti", 
    "R. Vilcea", "Sibiu", "Timisoara", "Urziceni", "Vaslui", "Zerind"
]

#Pidiendo al usuario la ruta a seguir:
def pedir_ruta(ciudades_disponibles):
    """Muestra las ciudades y pide al usuario un origen y destino."""
    print("--- Ciudades Disponibles ---")
    # Muestra la lista numerada de ciudades
    for num, ciudad in enumerate(ciudades_disponibles):
        print(f"[{num}] {ciudad}")
    print("----------------------------")
    
    # Pide el número de origen y lo convierte a entero
    origen_idx = int(input("Selecciona el número de la ciudad de ORIGEN: "))
            
    # Pide el número de destino y lo convierte a entero
    destino_idx = int(input("Selecciona el número de la ciudad de DESTINO: "))
            
    return origen_idx, destino_idx


#Leyendo la hora:
def pedir_hora():
    hora = float(input("Ingresa la hora en formato HH.MM (ej: 14.30): "))
    hh = int(hora)
    mm = round((hora - hh) * 100)
    hora_decimal = hh + mm / 60
    return hora_decimal

#Calculando los tiempos
def calculo_tiempo(salida_horaria):
    while():
        switch
    if 0 <= salida_horaria <= 5.983:  # Hasta 5:59 → 5 + 59/60 = 5.983
            matrix_horaria = matriz_adyacencia * 1
            print("De 00:00 a 05:59 → Se mantienen los datos originales.")

    elif 6 <= salida_horaria <= 15.983:  # Hasta 15:59
        matrix_horaria = matriz_adyacencia * 2
        print("De 06:00 a 15:59 → Se multiplica por 2 el tiempo.")

    elif 16 <= salida_horaria <= 23.983:  # Hasta 23:59
        matrix_horaria = matriz_adyacencia * 1.5
        print("De 16:00 a 23:59 → Se multiplica por 1.5 el tiempo.")

    else:
        print("Hora ingresada no válida.")

    return matrix_horaria

#Implementando algoritmo de busqueda por anchura BFS
def bfs(matriz_tiempos, inicio, fin):
    """
    Calcula la ruta con el menor número de paradas usando BFS.
    Devuelve la ruta como una lista de índices.
    """
    num_ciudades = len(matriz_tiempos)
    
    # Cola para BFS: almacena las rutas parciales
    cola = deque([[inicio]])
    visitados = {inicio}
    
    while cola:
        ruta_actual = cola.popleft()
        ultima_ciudad = ruta_actual[-1]
        
        if ultima_ciudad == fin:
            return ruta_actual # Encontramos la primera (y más corta en paradas) ruta
            
        # Explorar vecinos
        for vecino, tiempo in enumerate(matriz_tiempos[ultima_ciudad]):
            if tiempo > 0 and vecino not in visitados:
                visitados.add(vecino)
                nueva_ruta = list(ruta_actual)
                nueva_ruta.append(vecino)
                cola.append(nueva_ruta)
                


def main():
    #Pidiendo la ruta a seguir
    origen, destino = pedir_ruta(lista_ciudades_disponibles)
    print(f"\nRuta seleccionada: De {lista_ciudades_disponibles[origen]} a {lista_ciudades_disponibles[destino]}.")

    #Pidiendo la hora de salida
    salida_horaria_decimal = pedir_hora()
    
    #Calculando la nueva matriz con los horarios corregidos segun la hora
    matrix_tiempos_calculados = calculo_tiempo(salida_horaria_decimal)

    #Ejecutando BFS, busqueda por anchura, para obtener el tiempo:
    ruta_indices = bfs(matrix_tiempos_calculados, origen, destino)

    if not ruta_indices:
        print("No se encontró una ruta.")
    else:
        # Calcular el tiempo total de la ruta encontrada
        tiempo_total = 0
        for i in range(len(ruta_indices) - 1):
            ciudad_actual = ruta_indices[i]
            siguiente_ciudad = ruta_indices[i+1]
            tiempo_total += matrix_tiempos_calculados[ciudad_actual][siguiente_ciudad]
        
        # Calcular la hora de llegada
        tiempo_llegada_decimal = salida_horaria_decimal + (tiempo_total / 60)
        horas_llegada = int(tiempo_llegada_decimal)
        minutos_llegada = int((tiempo_llegada_decimal - horas_llegada) * 60)
        
        # Ajustar por si pasa de la medianoche
        if horas_llegada >= 24:
            horas_llegada %= 24
        
        # Imprimir únicamente la hora de llegada formateada
        print(f"{horas_llegada:02d}:{minutos_llegada:02d}")


main()