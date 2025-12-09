from typing import NamedTuple, List
import csv
import math

Coordenadas = NamedTuple('Coordenadas',[
    ('latitud', float), ('longitud', float)
])

fichero = "/data/centrosSanitarios.csv"
    

def calcular_distancia(coordenadas1:Coordenadas, coordenadas2:Coordenadas) -> float:
    '''
    calcular_distancia: recibe dos coordenadas de tipo Coordenadas(float, float) 
    y devuelve un float que representa la distancia euclídea entre esas dos coordenadas.
    '''
    
    suma_cuadrados = (coordenadas2.latitud - coordenadas1.latitud)** 2 + ((coordenadas2.longitud-coordenadas1.longitud)**2)
    
    return math.sqrt(suma_cuadrados)

def calcular_media_coordenadas(lista_coordenadas: List[Coordenadas]) -> Coordenadas:
    '''
    calcular_media_coordenadas: recibe una lista de Coordenadas(float, float) 
    y devuelve una tupla de tipo Coordenadas(float, float) cuya latitud es la 
    media de las latitudes de la lista y cuya longitud es la media de las longitudes de la lista.
    '''
    
    n = len(lista_coordenadas)
    
    suma_latitudes = sum(coordenada.latitud for coordenada in lista_coordenadas)
    suma_longitudes = sum(coordenada.longitud for coordenada in lista_coordenadas)
    
    return Coordenadas(suma_latitudes/n, suma_longitudes/n)