import time as tm
import numpy as np

#Usamos un diccionario para representar el grafo bi-direccional
matriz_adyacencia = = {
    "Arad": {"Sibiu": 140, "Timisoara": 118, "Zerind": 75},
    "Bucharest": {"Fagaras": 211, "Giurgiu": 90, "Pitesti": 101, "Urziceni": 85},
    "Craiova": {"Drobeta": 120, "Pitesti": 138, "Rimnicu Vilcea": 146},
    "Drobeta": {"Craiova": 120, "Mehadia": 75},
    "Eforie": {"Hirsova": 86},
    "Fagaras": {"Bucharest": 211, "Sibiu": 99},
    "Giurgiu": {"Bucharest": 90},
    "Hirsova": {"Eforie": 86, "Urziceni": 98},
    "Iasi": {"Neamt": 87, "Vaslui": 92},
    "Lugoj": {"Mehadia": 70, "Timisoara": 111},
    "Mehadia": {"Drobeta": 75, "Lugoj": 70},
    "Neamt": {"Iasi": 87},
    "Oradea": {"Sibiu": 151, "Zerind": 71},
    "Pitesti": {"Bucharest": 101, "Craiova": 138, "Rimnicu Vilcea": 97},
    "Rimnicu Vilcea": {"Craiova": 146, "Pitesti": 97, "Sibiu": 80},
    "Sibiu": {"Arad": 140, "Fagaras": 99, "Oradea": 151, "Rimnicu Vilcea": 80},
    "Timisoara": {"Arad": 118, "Lugoj": 111},
    "Urziceni": {"Bucharest": 85, "Hirsova": 98, "Vaslui": 142},
    "Vaslui": {"Iasi": 92, "Urziceni": 142},
    "Zerind": {"Arad": 75, "Oradea": 71}
}

#Leyendo la hora:
def pedir_hora():
    hora = float(input("Ingresa la hora en formato HH.MM (ej: 14.30): "))
    hh = int(hora)
    mm = round((hora - hh) * 100)
    hora_decimal = hh + mm / 60
    return hora_decimal

#
def calculo_tiempo(salida_horaria):
    if 0 <= salida_horaria <= 5.983:  # Hasta 5:59 → 5 + 59/60 = 5.983
            new_matrix = matriz_adyacencia * 1
            print("De 00:00 a 05:59 → Se mantienen los datos originales.")

    elif 6 <= salida_horaria <= 15.983:  # Hasta 15:59
        new_matrix = matriz_adyacencia * 2
        print("De 06:00 a 15:59 → Se multiplica por 2 el tiempo.")

    elif 16 <= salida_horaria <= 23.983:  # Hasta 23:59
        new_matrix = matriz_adyacencia * 1.5
        print("De 16:00 a 23:59 → Se multiplica por 1.5 el tiempo.")

    else:
        print("Hora ingresada no válida.")
        return


def main():
    salida_horaria = pedir_hora()

    print("\nNueva matriz de tiempos:")

main()
