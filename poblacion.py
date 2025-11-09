"""
Módulo para la gestión de poblaciones y operaciones genéticas básicas.
"""

import random
import operator
import numpy as np
import pandas as pd
from municipios import Aptitud


def crear_ruta(lista_municipios):
    """
    Crea una ruta aleatoria visitando todos los municipios una vez.
    
    Args:
        lista_municipios (list): Lista de objetos Municipio
        
    Returns:
        list: Ruta aleatoria que visita todos los municipios
    """
    ruta = random.sample(lista_municipios, len(lista_municipios))
    return ruta


def poblacion_inicial(tamano_poblacion, lista_municipios):
    """
    Crea una población inicial de rutas aleatorias.
    
    Args:
        tamano_poblacion (int): Número de rutas en la población
        lista_municipios (list): Lista de objetos Municipio
        
    Returns:
        list: Población inicial de rutas
    """
    poblacion = []
    
    for i in range(tamano_poblacion):
        poblacion.append(crear_ruta(lista_municipios))
    
    return poblacion


def clasificar_rutas(poblacion):
    """
    Evalúa y clasifica todas las rutas de la población por su aptitud.
    
    Args:
        poblacion (list): Lista de rutas (cada ruta es una lista de Municipios)
        
    Returns:
        list: Lista de tuplas (índice, aptitud) ordenadas por aptitud descendente
    """
    resultados_aptitud = {}
    
    for i in range(len(poblacion)):
        resultados_aptitud[i] = Aptitud(poblacion[i]).ruta_apta()
    
    # Ordenar por aptitud descendente
    return sorted(resultados_aptitud.items(), key=operator.itemgetter(1), reverse=True)


def seleccionar_rutas(poblacion_clasificada, num_seleccionados):
    """
    Selecciona rutas para el apareamiento usando selección por ruleta.
    
    Args:
        poblacion_clasificada (list): Población clasificada por aptitud
        num_seleccionados (int): Número de individuos a seleccionar directamente
        
    Returns:
        list: Lista de índices de rutas seleccionadas
    """
    resultados_seleccion = []
    
    # Crear DataFrame para facilitar cálculos
    df = pd.DataFrame(np.array(poblacion_clasificada), columns=["Indice", "Aptitud"])
    df['suma_acumulada'] = df.Aptitud.cumsum()
    df['porcentaje_acumulado'] = 100 * df.suma_acumulada / df.Aptitud.sum()
    
    # Selección elitista: tomar los mejores directamente
    for i in range(num_seleccionados):
        resultados_seleccion.append(poblacion_clasificada[i][0])
    
    # Selección por ruleta para el resto
    for i in range(len(poblacion_clasificada) - num_seleccionados):
        seleccion_aleatoria = 100 * random.random()
        
        for j in range(len(poblacion_clasificada)):
            if seleccion_aleatoria <= df.iat[j, 3]:
                resultados_seleccion.append(poblacion_clasificada[j][0])
                break
    
    return resultados_seleccion


def crear_grupo_apareamiento(poblacion, indices_seleccionados):
    """
    Crea el grupo de apareamiento a partir de los índices seleccionados.
    
    Args:
        poblacion (list): Población completa de rutas
        indices_seleccionados (list): Índices de rutas seleccionadas
        
    Returns:
        list: Grupo de apareamiento (rutas seleccionadas)
    """
    grupo_apareamiento = []
    
    for indice in indices_seleccionados:
        grupo_apareamiento.append(poblacion[indice])
    
    return grupo_apareamiento