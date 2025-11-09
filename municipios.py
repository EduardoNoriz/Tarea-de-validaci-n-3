"""
Módulo para la representación de municipios y cálculo de distancias.
"""

import numpy as np


class Municipio:
    """
    Clase que representa un municipio con coordenadas x e y.
    Proporciona funcionalidad para calcular distancias entre municipios.
    """
    
    def __init__(self, nombre, x, y):
        """
        Inicializa un municipio con nombre y coordenadas.
        
        Args:
            nombre (str): Nombre del municipio
            x (float): Coordenada x del municipio
            y (float): Coordenada y del municipio
        """
        self.nombre = nombre
        self.x = x
        self.y = y
    
    def distancia(self, otro_municipio):
        """
        Calcula la distancia euclidiana entre este municipio y otro.
        
        Args:
            otro_municipio (Municipio): Otro municipio para calcular la distancia
            
        Returns:
            float: Distancia euclidiana entre los dos municipios
        """
        x_diff = abs(self.x - otro_municipio.x)
        y_diff = abs(self.y - otro_municipio.y)
        distancia = np.sqrt((x_diff ** 2) + (y_diff ** 2))
        return distancia
    
    def __repr__(self):
        """
        Representación en string del municipio.
        
        Returns:
            str: Representación del municipio
        """
        return f"{self.nombre}({self.x},{self.y})"
    
    def __str__(self):
        """Representación legible para usuarios."""
        return self.nombre


class Aptitud:
    """
    Clase que evalúa la aptitud de una ruta (secuencia de municipios).
    La aptitud es inversamente proporcional a la distancia total de la ruta.
    """
    
    def __init__(self, ruta):
        """
        Inicializa la evaluación de aptitud para una ruta.
        
        Args:
            ruta (list): Lista de objetos Municipio que forman una ruta
        """
        self.ruta = ruta
        self.distancia = 0
        self.f_aptitud = 0.0
    
    def distancia_ruta(self):
        """
        Calcula la distancia total de la ruta (incluyendo el retorno al inicio).
        
        Returns:
            float: Distancia total de la ruta
        """
        if self.distancia == 0:
            distancia_total = 0
            for i in range(len(self.ruta)):
                # Obtener municipio actual y siguiente
                municipio_actual = self.ruta[i]
                if i + 1 < len(self.ruta):
                    municipio_siguiente = self.ruta[i + 1]
                else:
                    # Si es el último municipio, volver al primero
                    municipio_siguiente = self.ruta[0]
                
                # Sumar distancia entre municipios
                distancia_total += municipio_actual.distancia(municipio_siguiente)
            
            self.distancia = distancia_total
        
        return self.distancia
    
    def ruta_apta(self):
        """
        Calcula la aptitud de la ruta (inversa de la distancia).
        
        Returns:
            float: Valor de aptitud de la ruta
        """
        if self.f_aptitud == 0:
            self.f_aptitud = 1 / float(self.distancia_ruta())
        
        return self.f_aptitud


def crear_lista_municipios_ejemplo():
    """
    Crea una lista de ejemplo de municipios españoles para pruebas.
    
    Returns:
        list: Lista de objetos Municipio
    """
    return [
        Municipio("Madrid", 40.4168, -3.7038),
        Municipio("Barcelona", 41.3784, 2.1925),
        Municipio("Valencia", 39.4699, -0.3763),
        Municipio("Sevilla", 37.3891, -5.9845),
        Municipio("Zaragoza", 41.6488, -0.8891),
        Municipio("Málaga", 36.7213, -4.4214),
        Municipio("Murcia", 37.9922, -1.1307),
        Municipio("Palma", 39.5696, 2.6502),
        Municipio("Bilbao", 43.2630, -2.9350),
        Municipio("Alicante", 38.3453, -0.4830)
    ]