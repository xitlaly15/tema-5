# Algoritmos de Ordenamiento - Radix Sort Visual

## 📋 Datos del Equipo

**Integrantes:**
- 23230768 Aquino Callejas Andry Yair 
- 23230205 Antonio Martínez Teresa de Jesús 
- 23230213 Cruz Morales Jesús Daniel 
- 23230232 Jiménez Pelayo Erika Vieney
- 22230717 Torres Martínez Xitlaly Yoshimara

**Materia:** Estructura de Datos  
**Profesor:** Kevin David Molina Gomez  
**Fecha:**02/08/2025
**Semestre:** 3 semestre

## 🎯 Descripción del Proyecto

Este proyecto implementa el algoritmo **Radix Sort** con visualización interactiva usando matplotlib. El código está diseñado de forma modular y muestra cada paso del proceso de ordenamiento, incluyendo:

- **Visualización paso a paso** del algoritmo
- **Buckets por dígito** (0-9)
- **Información detallada** de cada operación
- **Navegación interactiva** con controles de teclado
- **Comparación de rendimiento** con otros algoritmos

## 🔢 Algoritmo Radix Sort

### ¿Qué es Radix Sort?

Radix Sort es un algoritmo de ordenamiento no comparativo que ordena números procesando dígito por dígito, desde el menos significativo hasta el más significativo. Es especialmente eficiente para números enteros.

### Características:
- **Complejidad temporal:** O(d * (n + k)) donde d es el número de dígitos, n es el tamaño del array, y k es el rango de valores
- **Complejidad espacial:** O(n + k)
- **Estable:** Mantiene el orden relativo de elementos iguales
- **No comparativo:** No compara elementos directamente

### Proceso del Algoritmo:

1. **Encontrar el máximo:** Determina el número de dígitos del elemento más grande
2. **Ordenar por dígitos:** Para cada posición de dígito (de derecha a izquierda):
   - Crear 10 buckets (0-9)
   - Distribuir elementos según el dígito actual
   - Reconstruir el array desde los buckets
3. **Resultado:** Array completamente ordenado

## 🚀 Instalación y Uso

### Requisitos:
```bash
pip install matplotlib numpy
```

### Ejecutar el programa:
```bash
python radix_sort_visual.py
```

## 🎮 Controles de Navegación

Una vez que se abra la ventana de visualización:

- **→ Flecha derecha:** Siguiente paso
- **← Flecha izquierda:** Paso anterior  
- **Espacio:** Siguiente paso
- **R:** Reiniciar al inicio
- **Q:** Salir del programa

## 📊 Características de la Visualización

### 1. Array Principal
- Muestra el estado actual del array
- Elementos resaltados en rojo durante operaciones
- Valores mostrados encima de cada barra

### 2. Buckets por Dígito
- Visualización de los 10 buckets (0-9)
- Cantidad de elementos en cada bucket
- Contenido de buckets no vacíos

### 3. Información del Paso
- Descripción detallada de la operación actual
- Progreso del algoritmo
- Dígito actual siendo procesado
- Elemento y dígito extraído

## 🔍 Casos de Prueba

El programa incluye varios casos de prueba:

1. **Números con diferentes dígitos:** `[170, 45, 75, 90, 802, 24, 2, 66]`
2. **Números aleatorios:** Generados automáticamente
3. **Comparación de rendimiento:** Con otros algoritmos

## 📈 Análisis de Complejidad

### Ventajas de Radix Sort:
- ✅ Eficiente para números enteros
- ✅ Complejidad lineal O(d * (n + k))
- ✅ Algoritmo estable
- ✅ Funciona bien con datos distribuidos uniformemente

### Limitaciones:
- ❌ Solo funciona con números enteros
- ❌ Requiere espacio adicional para buckets
- ❌ No es eficiente para números con muchos dígitos diferentes

## 🏗️ Estructura del Código

### Clases Principales:

#### `RadixSortVisual`
- **`__init__(arr)`:** Inicializa el visualizador
- **`radix_sort_step_by_step(arr)`:** Implementa el algoritmo paso a paso
- **`visualizar_paso()`:** Muestra el paso actual
- **`navegar(event)`:** Maneja la navegación con teclado
- **`ejecutar_visualizacion()`:** Ejecuta la visualización completa

### Métodos Auxiliares:
- **`get_max_digits(arr)`:** Obtiene el número máximo de dígitos
- **`get_digit(num, position)`:** Extrae un dígito específico
- **`visualizar_array_principal()`:** Visualiza el array principal
- **`visualizar_buckets()`:** Visualiza los buckets
- **`visualizar_informacion()`:** Muestra información del paso

## 🧪 Funciones de Prueba

### `probar_radix_sort()`
Ejecuta casos de prueba con diferentes arrays y muestra la visualización.

### `comparar_con_otros_algoritmos()`
Compara el rendimiento de Radix Sort con otros algoritmos como Bubble Sort.

## 📝 Ejemplo de Uso

```python
# Crear un array de prueba
numeros = [170, 45, 75, 90, 802, 24, 2, 66]

# Crear visualizador
visualizador = RadixSortVisual(numeros)

# Ejecutar visualización
resultado = visualizador.ejecutar_visualizacion()

print(f"Array original: {numeros}")
print(f"Array ordenado: {resultado}")
```

## 🎓 Aprendizaje

Este proyecto demuestra:

1. **Implementación modular** de algoritmos complejos
2. **Visualización interactiva** de procesos algorítmicos
3. **Análisis de complejidad** temporal y espacial
4. **Comparación de algoritmos** de ordenamiento
5. **Interfaz de usuario** con controles intuitivos

## 🔧 Personalización

Para personalizar el algoritmo:

1. **Cambiar colores:** Modifica el diccionario `self.colors`
2. **Añadir más información:** Extiende los métodos de visualización
3. **Nuevos casos de prueba:** Agrega arrays en `probar_radix_sort()`
4. **Comparar con más algoritmos:** Implementa otros algoritmos de ordenamiento

## 📚 Referencias

- [Radix Sort - Wikipedia](https://en.wikipedia.org/wiki/Radix_sort)
- [Visualización de Algoritmos](https://visualgo.net/en/sorting)
- [Matplotlib Documentation](https://matplotlib.org/)

---

**Desarrollado con ❤️ para el aprendizaje de Estructura de Datos** 