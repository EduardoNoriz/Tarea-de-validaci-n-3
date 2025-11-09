# Algoritmo Genético para el Problema del Viajante

## Descripción

Este proyecto implementa un algoritmo genético para resolver el Problema del Viajante (TSP). El objetivo es encontrar la ruta más corta que visite un conjunto de municipios exactamente una vez y regrese al punto de partida.

## Características

- **Representación de municipios**: Cada municipio tiene coordenadas x e y
- **Evaluación de aptitud**: La aptitud es inversamente proporcional a la distancia total de la ruta
- **Selección por ruleta**: Combinación de selección elitista y por ruleta
- **Cruce ordenado (OX)**: Preserva el orden de los municipios en la descendencia
- **Mutación por intercambio**: Intercambia posiciones aleatorias en la ruta

### Funciones Principales

- `crear_ruta()`: Genera una ruta aleatoria
- `poblacion_inicial()`: Crea la población inicial
- `clasificar_rutas()`: Evalúa y ordena las rutas por aptitud
- `seleccionar_rutas()`: Selecciona rutas para reproducción
- `cruzar()`: Realiza cruce entre dos rutas
- `mutar()`: Aplica mutación a una ruta
- `algoritmo_genetico()`: Función principal que orquesta el algoritmo

algoritmo_genetico/
│
├── municipios.py               # Clases Municipio y Aptitud
├── poblacion.py                # Gestión de poblaciones y selección
├── operadores_geneticos.py     # Operadores de cruce y mutación
├── main.py                     # Programa principal
├── test_algoritmo_genetico.py  # Pruebas unitarias
└── requirements.txt            # Dependencias

## Dependencias

- Python 3.6+
- NumPy
- Pandas

## Instalación de Dependencias

```bash
pip install numpy pandas
```
