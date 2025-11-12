from collections import namedtuple

EstacionSevici = namedtuple("EstacionSevici", 
    "nombre, direccion, latitud, longitud, capacidad, puestos_libres, bicicletas_disponibles")

def selecciona_color(estacion:EstacionSevici) -> str:
    """
    Devuelve el color en que debe pintarse cada estación según su disponibilidad.

    Parámetros:
    estacion: EstacionSevici

    Devuelve:
    str: "green", "orange", "red" o "gray"
    """
    num_bicicletas = estacion.bicicletas_disponibles
    cap_estacion = estacion.capacidad
    if estacion.capacidad <= 0:
        return "gray"
    disponibilidad = num_bicicletas/cap_estacion
    if disponibilidad >= 2/3:
        return "green"
    elif disponibilidad >= 1/3:
        return "orange"
    elif disponibilidad < 1/3 and disponibilidad > 0:
        return "red"
    else: 
        return "gray"
    

def calcula_estadisticas(estaciones: list[EstacionSevici]) -> tuple[int, int, float, int]:
    """
    Calcula estadísticas de las estaciones.
    Parametros:
    estaciones: lista de EstacionSevici
    Devuelve:
    tupla con (total de bicicletas libres, total de capacidad, porcentaje de ocupación, total de estaciones)
    """
    total_estaciones = 0
    total_bicis_libres = 0
    total_capacidad = 0
    porcentaje_ocupacion = 0
    for e in estaciones:
        total_estaciones += 1
        total_bicis_libres += e.bicicletas_disponibles
        total_capacidad += e.capacidad
    ocupacion = total_capacidad - total_bicis_libres 
    porcentaje_ocupacion = ocupacion/total_capacidad*100
    return (total_bicis_libres, total_capacidad, porcentaje_ocupacion, total_estaciones)    

    
    
def busca_estaciones_direccion(estaciones: list[EstacionSevici], direccion_parcial: str) -> list[EstacionSevici]:
    """
    Busca las estaciones que contengan en su dirección (subcadena, sin distinguir mayúsculas/minúsculas) la dirección parcial dada.    

    Parametros:
    estaciones: lista de EstacionSevici
    direccion_parcial: subcadena a buscar en la dirección de las estaciones

    Devuelve:
    lista de EstacionSevici que cumplen el criterio
    """
    estaciones_encontradas = []
    for e in estaciones: 
        if direccion_parcial.lower() in e.direccion.lower():
            estaciones_encontradas.append(e) 
    return estaciones_encontradas        



    

def busca_estaciones_con_disponibilidad(estaciones:list[EstacionSevici], min_disponibilidad: float = 0.5) -> list[EstacionSevici]:
    """
    Devuelve una lista de EstacionSevici con al menos el porcentaje mínimo de bicicletas disponible
    indicado.

    Parametros:
    estaciones: lista de EstacionSevici
    min_disponibilidad: porcentaje mínimo de bicicletas disponibles (0.0 a 1.0)
    
    Devuelve:
    lista de EstacionSevici
    """
    disponibilidad_mayor = []
    num_bicicletas = 0
    cap_estacion = 0
    disponibilidad = 0
    for e in estaciones:
        num_bicicletas = e.bicicletas_disponibles
        cap_estacion = e.capacidad
        if cap_estacion > 0:
          disponibilidad = num_bicicletas/cap_estacion
        if disponibilidad > min_disponibilidad:
            disponibilidad_mayor.append(e)   
        disponibilidad = 0      
    return disponibilidad_mayor         
    
import math
def calcula_distancia(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    """
    Calcula la distancia euclídea entre dos puntos (latitud, longitud).

    Parámetros:
    p1: tupla (latitud, longitud) del primer punto
    p2: tupla (latitud, longitud) del segundo punto

    Devuelve:
    float: distancia euclídea entre los dos puntos
    """
    lat1 = float(p1[0])
    lon1 = float(p1[1])
    lat2 = float(p2[0])
    lon2 = float(p2[1])
    
    # Aplicamos la fórmula con los valores convertidos
    distancia = math.sqrt((lat1 - lat2)**2 + (lon1 - lon2)**2)
    return distancia
    
def busca_estacion_mas_cercana(estaciones:list[EstacionSevici], punto:tuple[float, float]) -> EstacionSevici | None:
    """
    Devuelve la estación más cercana al punto dado (latitud, longitud) que tenga al menos una bicicleta disponible.
    
    Parametros:
    estaciones: lista de EstacionSevici
    punto: tupla (latitud, longitud)

    Devuelve:
    EstacionSevici más cercana con al menos una bicicleta disponible, o None si no hay ninguna.
    """ 
    distancia_minima = float('inf')
    estacion_cercana = None

    for e in estaciones:
        if e.bicicletas_disponibles > 0:
            coordenadas_estacion = (e.latitud, e.longitud)
            distancia = calcula_distancia(punto, coordenadas_estacion)
            if distancia < distancia_minima:
                distancia_minima = distancia
                estacion_cercana = e
    return estacion_cercana        


   

def calcula_ruta(estaciones:list[EstacionSevici], origen:tuple[float, float], destino:tuple[float, float]) -> tuple[EstacionSevici | None, EstacionSevici | None]   :
    """
    Devuelve las estaciones más cercanas al punto de origen y destino dados, que tengan al menos una bicicleta disponible.

    Parametros: 
    estaciones: lista de EstacionSevici
    origen: tupla (latitud, longitud) del punto de origen
    destino: tupla (latitud, longitud) del punto de destino

    Devuelve:
    tupla con (estacion_origen, estacion_destino)
    """
    estaciones_con_bicicletas = []
    for e in estaciones:
        if e.bicicletas_disponibles > 0:
            estaciones_con_bicicletas.append(e)
    estacion_carcana_origen = busca_estacion_mas_cercana(origen, estaciones_con_bicicletas)   
    estacion_cercana_destino = busca_estacion_mas_cercana(origen, estaciones)     
    

