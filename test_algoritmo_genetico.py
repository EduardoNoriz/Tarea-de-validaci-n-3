"""
Pruebas esenciales del algoritmo genético para el problema del viajante
"""

import unittest
import random
import numpy as np
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from municipios import Municipio, Aptitud, crear_lista_municipios_ejemplo
from poblacion import crear_ruta, poblacion_inicial, clasificar_rutas, seleccionar_rutas
from operadores_geneticos import cruzar, mutar, siguiente_generacion


class TestDistanciasMunicipios(unittest.TestCase):
    """Pruebas del cálculo de distancias entre municipios"""
    
    def test_distancia_euclidiana_correcta(self):
        """Verifica que el cálculo de distancia euclidiana sea correcto"""
        print("\n=== PRUEBA: Cálculo de distancia euclidiana ===")
        print("Objetivo: Validar que las distancias se calculen correctamente usando teorema de Pitágoras")
        
        # Puntos con distancia conocida (triángulo 3-4-5)
        punto_a = Municipio("A", 0, 0)
        punto_b = Municipio("B", 3, 4)
        
        print(f"Punto A: ({punto_a.x}, {punto_a.y})")
        print(f"Punto B: ({punto_b.x}, {punto_b.y})")
        
        distancia = punto_a.distancia(punto_b)
        distancia_esperada = 5.0  # √(3² + 4²) = 5
        
        print(f"Distancia calculada: {distancia:.6f}")
        print(f"Distancia esperada: {distancia_esperada:.6f}")
        
        self.assertAlmostEqual(distancia, distancia_esperada, places=6,
                             msg="ERROR: El cálculo de distancia euclidiana es incorrecto")
        print("RESULTADO: Cálculo de distancia CORRECTO")


class TestEvaluacionAptitud(unittest.TestCase):
    """Pruebas de la evaluación de aptitud de rutas"""
    
    def test_aptitud_inversamente_proporcional_distancia(self):
        """Verifica que la aptitud sea inversamente proporcional a la distancia"""
        print("\n=== PRUEBA: Relación aptitud-distancia ===")
        print("Objetivo: Validar que la aptitud sea exactamente 1/distancia")
        
        municipios = [
            Municipio("A", 0, 0),
            Municipio("B", 1, 0),
            Municipio("C", 1, 1),
            Municipio("D", 0, 1)
        ]
        
        print("Ruta de prueba: Cuadrado de 1x1 (distancia esperada: 4.0)")
        
        aptitud = Aptitud(municipios)
        distancia = aptitud.distancia_ruta()
        valor_aptitud = aptitud.ruta_apta()
        
        print(f"Distancia total de la ruta: {distancia:.6f}")
        print(f"Valor de aptitud calculado: {valor_aptitud:.6f}")
        print(f"Valor esperado (1/distancia): {1.0/distancia:.6f}")
        
        # La aptitud debe ser exactamente 1/distancia
        aptitud_esperada = 1.0 / distancia
        self.assertAlmostEqual(valor_aptitud, aptitud_esperada, places=6,
                             msg="ERROR: La aptitud no es inversamente proporcional a la distancia")
        print("RESULTADO: Relación aptitud-distancia CORRECTA")


class TestOperadoresGeneticos(unittest.TestCase):
    """Pruebas de los operadores genéticos"""
    
    def setUp(self):
        self.municipios = [
            Municipio("A", 0, 0),
            Municipio("B", 1, 0),
            Municipio("C", 2, 0),
            Municipio("D", 3, 0),
            Municipio("E", 4, 0)
        ]
        random.seed(42)  # Para resultados reproducibles
    
    def test_cruce_genera_ruta_valida(self):
        """Verifica que el cruce genere una ruta válida sin duplicados"""
        print("\n=== PRUEBA: Operador de cruce ===")
        print("Objetivo: Validar que el cruce produzca rutas válidas sin duplicados")
        
        padre1 = self.municipios.copy()
        padre2 = self.municipios[::-1]
        
        print(f"Padre 1: {[m.nombre for m in padre1]}")
        print(f"Padre 2: {[m.nombre for m in padre2]}")
        
        hijo = cruzar(padre1, padre2)
        
        print(f"Hijo: {[m.nombre for m in hijo]}")
        
        # El hijo debe contener todos los municipios sin duplicados
        municipios_hijo = [m.nombre for m in hijo]
        municipios_esperados = [m.nombre for m in self.municipios]
        
        print(f"Municipios en hijo: {sorted(municipios_hijo)}")
        print(f"Municipios esperados: {sorted(municipios_esperados)}")
        print(f"Duplicados en hijo: {len(municipios_hijo) - len(set(municipios_hijo))}")
        
        self.assertEqual(len(hijo), len(self.municipios),
                        "ERROR: El hijo no tiene la cantidad correcta de municipios")
        self.assertEqual(set(hijo), set(self.municipios),
                        "ERROR: El hijo no contiene todos los municipios necesarios")
        self.assertEqual(len(hijo), len(set(hijo)),
                        "ERROR: El hijo contiene municipios duplicados")
        print("RESULTADO: Operador de cruce CORRECTO")


class TestProcesoEvolutivo(unittest.TestCase):
    """Pruebas del proceso evolutivo completo"""
    
    def setUp(self):
        self.municipios = crear_lista_municipios_ejemplo()[:6]
        random.seed(42)
    
    def test_elitismo_preserva_mejor_solucion(self):
        """Verifica que el elitismo preserve la mejor solución entre generaciones"""
        print("\n=== PRUEBA: Elitismo entre generaciones ===")
        print("Objetivo: Validar que la mejor solución no empeore gracias al elitismo")
        
        poblacion = poblacion_inicial(20, self.municipios)
        
        # Evaluar población inicial
        clasificacion_inicial = clasificar_rutas(poblacion)
        mejor_aptitud_inicial = clasificacion_inicial[0][1]
        
        print(f"Mejor aptitud inicial: {mejor_aptitud_inicial:.6f}")
        
        # Ejecutar una generación
        nueva_poblacion = siguiente_generacion(poblacion, num_elitistas=5, probabilidad_mutacion=0.01)
        
        # Evaluar nueva población
        clasificacion_final = clasificar_rutas(nueva_poblacion)
        mejor_aptitud_final = clasificacion_final[0][1]
        
        print(f"Mejor aptitud final: {mejor_aptitud_final:.6f}")
        print(f"Diferencia: {mejor_aptitud_final - mejor_aptitud_inicial:+.6f}")
        
        # Con elitismo, la aptitud no debe empeorar
        self.assertGreaterEqual(mejor_aptitud_final, mejor_aptitud_inicial,
                              "ERROR: El elitismo no preservó la mejor solución")
        print("RESULTADO: Elitismo FUNCIONANDO CORRECTAMENTE")


class TestCreacionPoblacion(unittest.TestCase):
    """Pruebas de la creación y gestión de poblaciones"""
    
    def test_poblacion_inicial_valida(self):
        """Verifica que la población inicial contenga rutas válidas"""
        print("\n=== PRUEBA: Creación de población inicial ===")
        print("Objetivo: Validar que todas las rutas iniciales sean válidas")
        
        municipios = crear_lista_municipios_ejemplo()[:5]
        tamano_poblacion = 10
        
        print(f"Configuración: {tamano_poblacion} rutas con {len(municipios)} municipios")
        print(f"Municipios: {[m.nombre for m in municipios]}")
        
        poblacion = poblacion_inicial(tamano_poblacion, municipios)
        
        # Verificar tamaño correcto
        print(f"Tamaño de población creada: {len(poblacion)}")
        self.assertEqual(len(poblacion), tamano_poblacion,
                        "ERROR: La población no tiene el tamaño correcto")
        
        # Verificar que todas las rutas son válidas
        rutas_invalidas = 0
        for i, ruta in enumerate(poblacion):
            municipios_ruta = [m.nombre for m in ruta]
            tiene_todos = set(ruta) == set(municipios)
            sin_duplicados = len(ruta) == len(set(ruta))
            
            if not tiene_todos or not sin_duplicados:
                rutas_invalidas += 1
                print(f"  Ruta {i+1}: INVALIDA - {municipios_ruta}")
        
        print(f"Rutas inválidas encontradas: {rutas_invalidas}")
        
        self.assertEqual(rutas_invalidas, 0,
                        f"ERROR: Se encontraron {rutas_invalidas} rutas inválidas")
        print("RESULTADO: Población inicial TODAS LAS RUTAS VÁLIDAS")


def main():
    """Función principal para ejecutar las pruebas con formato personalizado"""
    print("=" * 70)
    print("PRUEBAS DEL ALGORITMO GENÉTICO")
    print("=" * 70)
    
    # Crear suite de pruebas
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Agregar pruebas en orden
    suite.addTest(TestDistanciasMunicipios('test_distancia_euclidiana_correcta'))
    suite.addTest(TestEvaluacionAptitud('test_aptitud_inversamente_proporcional_distancia'))
    suite.addTest(TestOperadoresGeneticos('test_cruce_genera_ruta_valida'))
    suite.addTest(TestProcesoEvolutivo('test_elitismo_preserva_mejor_solucion'))
    suite.addTest(TestCreacionPoblacion('test_poblacion_inicial_valida'))
    
    # Ejecutar pruebas
    runner = unittest.TextTestRunner(verbosity=0)
    result = runner.run(suite)
    
    # Mostrar resumen final
    print("\n" + "=" * 70)
    print("RESUMEN FINAL DE PRUEBAS")
    print("=" * 70)
    print(f"Pruebas ejecutadas: {result.testsRun}")
    print(f"Fallos: {len(result.failures)}")
    print(f"Errores: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("TODAS LAS PRUEBAS PASARON EXITOSAMENTE")
        print("El algoritmo genético está funcionando correctamente en sus componentes esenciales")
    else:
        print("ALGUNAS PRUEBAS FALLARON")
        print("Revisar los mensajes de error anteriores para identificar los problemas")
    
    print("=" * 70)


if __name__ == "__main__":
    main()