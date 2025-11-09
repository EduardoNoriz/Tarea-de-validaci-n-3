"""
Módulo para los operadores genéticos: cruce y mutación.
"""

import random


def cruzar(progenitor1, progenitor2):
    """
    Realiza cruce ordenado (OX) entre dos rutas progenitoras.
    
    Args:
        progenitor1 (list): Primera ruta progenitora
        progenitor2 (list): Segunda ruta progenitora
        
    Returns:
        list: Ruta hija resultante del cruce
    """
    hijo = []
    
    # Seleccionar segmento aleatorio del primer progenitor
    punto_inicio = int(random.random() * len(progenitor1))
    punto_fin = int(random.random() * len(progenitor2))
    
    inicio_segmento = min(punto_inicio, punto_fin)
    fin_segmento = max(punto_inicio, punto_fin)
    
    # Tomar segmento del primer progenitor
    segmento_hijo = progenitor1[inicio_segmento:fin_segmento]
    
    # Completar con municipios del segundo progenitor en orden
    for municipio in progenitor2:
        if municipio not in segmento_hijo:
            hijo.append(municipio)
    
    # Insertar el segmento en la posición correcta
    hijo[inicio_segmento:inicio_segmento] = segmento_hijo
    
    return hijo


def cruzar_poblacion(grupo_apareamiento, num_elitistas):
    """
    Realiza cruce en toda la población de apareamiento.
    
    Args:
        grupo_apareamiento (list): Grupo de rutas para aparear
        num_elitistas (int): Número de elitistas a preservar sin cambios
        
    Returns:
        list: Nueva población de rutas cruzadas
    """
    hijos = []
    tamano = len(grupo_apareamiento) - num_elitistas
    espacio_apareamiento = random.sample(grupo_apareamiento, len(grupo_apareamiento))
    
    # Preservar elitistas
    for i in range(num_elitistas):
        hijos.append(grupo_apareamiento[i])
    
    # Cruzar el resto
    for i in range(tamano):
        hijo = cruzar(espacio_apareamiento[i], espacio_apareamiento[len(grupo_apareamiento) - i - 1])
        hijos.append(hijo)
    
    return hijos


def mutar(individuo, probabilidad_mutacion):
    """
    Aplica mutación por intercambio a un individuo (ruta).
    
    Args:
        individuo (list): Ruta a mutar
        probabilidad_mutacion (float): Probabilidad de mutación por elemento
        
    Returns:
        list: Ruta mutada
    """
    for i in range(len(individuo)):
        if random.random() < probabilidad_mutacion:
            # Seleccionar posición aleatoria para intercambiar
            j = int(random.random() * len(individuo))
            
            # Intercambiar municipios
            individuo[i], individuo[j] = individuo[j], individuo[i]
    
    return individuo


def mutar_poblacion(poblacion, probabilidad_mutacion):
    """
    Aplica mutación a toda la población.
    
    Args:
        poblacion (list): Población de rutas
        probabilidad_mutacion (float): Probabilidad de mutación
        
    Returns:
        list: Población mutada
    """
    poblacion_mutada = []
    
    for individuo in poblacion:
        # Crear copia para no modificar el original
        individuo_copia = individuo.copy()
        individuo_mutado = mutar(individuo_copia, probabilidad_mutacion)
        poblacion_mutada.append(individuo_mutado)
    
    return poblacion_mutada


def siguiente_generacion(generacion_actual, num_elitistas, probabilidad_mutacion):
    """
    Genera una nueva generación a partir de la actual.
    
    Args:
        generacion_actual (list): Población actual
        num_elitistas (int): Número de elitistas a preservar
        probabilidad_mutacion (float): Probabilidad de mutación
        
    Returns:
        list: Nueva generación de rutas
    """
    from poblacion import clasificar_rutas, seleccionar_rutas, crear_grupo_apareamiento
    
    # Clasificar rutas por aptitud
    poblacion_clasificada = clasificar_rutas(generacion_actual)
    
    # Seleccionar candidatos para apareamiento
    indices_seleccionados = seleccionar_rutas(poblacion_clasificada, num_elitistas)
    
    # Crear grupo de apareamiento
    grupo_apareamiento = crear_grupo_apareamiento(generacion_actual, indices_seleccionados)
    
    # Generar nueva población mediante cruce
    hijos = cruzar_poblacion(grupo_apareamiento, num_elitistas)
    
    # Aplicar mutación
    nueva_generacion = mutar_poblacion(hijos, probabilidad_mutacion)
    
    return nueva_generacion