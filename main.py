"""
Archivo principal para ejecutar el algoritmo genético del problema del viajante.
"""

from municipios import Municipio, Aptitud, crear_lista_municipios_ejemplo
from poblacion import poblacion_inicial, clasificar_rutas
from operadores_geneticos import siguiente_generacion


def algoritmo_genetico(lista_municipios, tamano_poblacion=100, num_elitistas=20, 
                       probabilidad_mutacion=0.01, generaciones=500):
    """
    Ejecuta el algoritmo genético para resolver el problema del viajante.
    
    Args:
        lista_municipios (list): Lista de objetos Municipio a visitar
        tamano_poblacion (int): Tamaño de la población
        num_elitistas (int): Número de elitistas por generación
        probabilidad_mutacion (float): Probabilidad de mutación
        generaciones (int): Número de generaciones a evolucionar
        
    Returns:
        tuple: (mejor_ruta, distancia_final, historial_distancias)
    """
    # Crear población inicial
    poblacion = poblacion_inicial(tamano_poblacion, lista_municipios)
    
    # Mostrar distancia inicial
    mejor_aptitud_inicial = clasificar_rutas(poblacion)[0][1]
    distancia_inicial = 1 / mejor_aptitud_inicial
    print(f"Distancia Inicial: {distancia_inicial:.2f}")
    
    historial_distancias = [distancia_inicial]
    
    # Evolucionar por el número de generaciones especificado
    for i in range(generaciones):
        poblacion = siguiente_generacion(poblacion, num_elitistas, probabilidad_mutacion)
        
        # Registrar progreso
        if (i + 1) % 50 == 0 or i == 0 or i == generaciones - 1:
            mejor_aptitud = clasificar_rutas(poblacion)[0][1]
            distancia_actual = 1 / mejor_aptitud
            historial_distancias.append(distancia_actual)
            
            if (i + 1) % 100 == 0:
                print(f"Generación {i+1}: Distancia = {distancia_actual:.2f}")
    
    # Mostrar resultado final
    mejor_aptitud_final = clasificar_rutas(poblacion)[0][1]
    distancia_final = 1 / mejor_aptitud_final
    print(f"Distancia Final: {distancia_final:.2f}")
    
    # Obtener la mejor ruta
    indice_mejor_ruta = clasificar_rutas(poblacion)[0][0]
    mejor_ruta = poblacion[indice_mejor_ruta]
    
    return mejor_ruta, distancia_final, historial_distancias


def mostrar_ruta(ruta, distancia_total):
    """
    Muestra la ruta de forma legible.
    
    Args:
        ruta (list): Lista de municipios en la ruta
        distancia_total (float): Distancia total de la ruta
    """
    print("\n" + "="*60)
    print("MEJOR RUTA ENCONTRADA")
    print("="*60)
    
    for i, municipio in enumerate(ruta):
        print(f"{i+1:2d}. {municipio.nombre:12} ({municipio.x:.1f}, {municipio.y:.1f})")
    
    # Mostrar retorno al inicio
    print(f"{len(ruta)+1:2d}. {ruta[0].nombre:12} ({ruta[0].x:.1f}, {ruta[0].y:.1f})")
    print(f"\nDistancia total: {distancia_total:.2f} unidades")


def main():
    """
    Función principal que ejecuta el algoritmo genético.
    """
    print("ALGORITMO GENÉTICO - PROBLEMA DEL VIAJANTE")
    print("="*50)
    
    # Crear lista de municipios
    municipios = crear_lista_municipios_ejemplo()
    print(f"Número de municipios: {len(municipios)}")
    
    # Configurar parámetros del algoritmo
    configuracion = {
        'tamano_poblacion': 100,
        'num_elitistas': 20,
        'probabilidad_mutacion': 0.01,
        'generaciones': 100
    }
    
    print(f"\nConfiguración:")
    print(f"  - Tamaño de población: {configuracion['tamano_poblacion']}")
    print(f"  - Elitistas por generación: {configuracion['num_elitistas']}")
    print(f"  - Probabilidad de mutación: {configuracion['probabilidad_mutacion']}")
    print(f"  - Generaciones: {configuracion['generaciones']}")
    
    # Ejecutar algoritmo genético
    mejor_ruta, distancia_final, historial = algoritmo_genetico(
        lista_municipios=municipios,
        **configuracion
    )
    
    # Mostrar resultados
    mostrar_ruta(mejor_ruta, distancia_final)
    
    # Mostrar mejora
    mejora_porcentual = ((historial[0] - distancia_final) / historial[0]) * 100
    print(f"\nMejora: {mejora_porcentual:.1f}% de reducción en la distancia")
    print(f"Distancia inicial: {historial[0]:.2f}")
    print(f"Distancia final: {distancia_final:.2f}")


if __name__ == "__main__":
    main()