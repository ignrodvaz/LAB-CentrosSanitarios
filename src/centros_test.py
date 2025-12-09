from centros import *

fichero = "./data/centrosSanitarios.csv"
datos = lee_Centros(fichero)
print(f"Leídos {len(datos)} datos.")
print("Mostrando los 2 primeros:")
for dato in datos[:2]:
    print(dato)
        
    print("Mostrando los 2 últimos:")
for dato in datos[-2:]:
    print(dato)
    
print(calcular_total_camas_centros_accesibles(datos))
mi_ubicacion = Coordenadas(36.520000, -6.151000)
print(obtener_centros_con_uci_cercanos_a(datos, mi_ubicacion, 10.0))
