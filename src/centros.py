import csv 
from coordenadas import *
from typing import NamedTuple, List

CentroSanitario = NamedTuple('CentroSanitario', [
    ('nombre', str),
    ('localidad', str),
    ('coordenadas', Coordenadas),
    ('estado', str),
    ('num_camas', int),
    ('tiene_acceso_discapacitados', bool),
    ('tiene_uci', bool)
])

def lee_Centros(fichero:str)->list[CentroSanitario]:
    with open(fichero, encoding="utf-8") as f:
        lista_centros_sanitarios = []
        lector = csv.reader(f, delimiter=";")
        next(lector)
        for(nombre, localidad, latitud, longitud, estado, num_camas, tiene_acceso_discapacitados, tiene_uci) in lector:
            lat = float(latitud)
            lon = float(longitud)
            coordenadas = Coordenadas(lat, lon)
            num_camas = int(num_camas)
            tiene_acceso_discapacitados = parsea_tiene_acceso_discapacitados(tiene_acceso_discapacitados)
            tiene_uci = parsea_tiene_uci(tiene_uci)
            centros_sanitarios = CentroSanitario(nombre, localidad, coordenadas, estado, num_camas, tiene_acceso_discapacitados, tiene_uci)
            lista_centros_sanitarios.append(centros_sanitarios)
    return lista_centros_sanitarios

def parsea_tiene_acceso_discapacitados(tiene_acceso_discapacitados: str)->bool:
    valor = tiene_acceso_discapacitados.strip().lower()
    
    if valor == "true":
        return True
    else:
        return False

def parsea_tiene_uci(tiene_uci: str)->bool:
    valor = tiene_uci.strip().lower()
    
    if valor == "true":
        return True
    else:
        return False

def calcular_total_camas_centros_accesibles(lista_centros_sanitarios: list[CentroSanitario]) -> int:
    res = 0
    for centro in lista_centros_sanitarios:
        if centro.tiene_acceso_discapacitados == True:
            res += centro.num_camas
    return res

def obtener_centros_con_uci_cercanos_a(lista_centros_sanitarios: list[CentroSanitario], punto: Coordenadas, umbral:float)->list[tuple[str, str, Coordenadas]]:
    lista_resultado = []
    for centro in lista_centros_sanitarios:
        if centro.tiene_uci == True:
            distancia_km = calcular_distancia(centro.coordenadas, punto)
            if  distancia_km <= umbral:
                tupla = (centro.nombre, centro.localidad, centro.coordenadas)
                lista_resultado.append(tupla)
    return lista_resultado