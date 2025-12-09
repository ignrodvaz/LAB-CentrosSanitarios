from coordenadas import *

def test_calcular_distancia(coordenada1, coordenada2):
    distancia = calcular_distancia(coordenada1, coordenada2)
    print(f"La distancia entre ambas coordenadas es de: {distancia}")

def test_calcular_media_coordenadas(lista_coordenadas):
    media = calcular_media_coordenadas(lista_coordenadas)
    print(f"La media de las coordenadas es: {media}")


def main():
    coordenada1 = Coordenadas(36.135051666002795, -5.843455923196172) #CONSULTORIO ZAHARA DE LOS ATUNES BARBATE
    coordenada2 = Coordenadas(36.72460010332263, -5.931456684613025) #CONSULTORIO JEDULA ARCOS DE LA FRONTERA
    
    lista_coordenadas = [coordenada1, coordenada2]
    
    test_calcular_distancia(coordenada1, coordenada2)
    test_calcular_media_coordenadas(lista_coordenadas)
    
if __name__ == "__main__":
    main()