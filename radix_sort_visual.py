import matplotlib.pyplot as plt
import numpy as np
import time
from collections import defaultdict

class RadixSortVisual:
    """
    Implementación modular del algoritmo Radix Sort con visualización
    """
    
    def __init__(self, arr):
        self.original_array = arr.copy()
        self.current_array = arr.copy()
        self.pasos = []
        self.paso_actual = 0
        self.total_pasos = 0
        
        # Configuración de colores
        self.colors = {
            'normal': 'lightblue',
            'current_digit': 'orange',
            'bucket': 'lightgreen',
            'sorted': 'lightcoral',
            'highlight': 'red'
        }
        
        # Configurar matplotlib
        plt.rcParams['font.size'] = 10
        self.fig, self.ax = plt.subplots(figsize=(14, 8))
        self.fig.suptitle('Radix Sort - Visualización Interactiva', fontsize=16, fontweight='bold')
        
    def get_max_digits(self, arr):
        """Obtiene el número máximo de dígitos en el array"""
        return len(str(max(arr))) if arr else 0
    
    def get_digit(self, num, position):
        """Obtiene el dígito en la posición especificada"""
        return (num // (10 ** position)) % 10
    
    def radix_sort_step_by_step(self, arr):
        """
        Implementación de Radix Sort que guarda cada paso para visualización
        """
        if not arr:
            return []
        
        # Encontrar el número máximo de dígitos
        max_digits = self.get_max_digits(arr)
        current_arr = arr.copy()
        
        # Guardar estado inicial
        self.pasos.append({
            'array': current_arr.copy(),
            'buckets': [],
            'current_digit_pos': -1,
            'description': 'Estado inicial',
            'highlight_indices': [],
            'bucket_assignments': []
        })
        
        # Ordenar por cada dígito, empezando por el menos significativo
        for digit_pos in range(max_digits):
            # Crear buckets para dígitos 0-9
            buckets = [[] for _ in range(10)]
            bucket_assignments = []
            
            # Distribuir elementos en buckets según el dígito actual
            for i, num in enumerate(current_arr):
                digit = self.get_digit(num, digit_pos)
                buckets[digit].append(num)
                bucket_assignments.append((i, digit))
                
                # Guardar paso de asignación a bucket
                self.pasos.append({
                    'array': current_arr.copy(),
                    'buckets': [bucket.copy() for bucket in buckets],
                    'current_digit_pos': digit_pos,
                    'description': f'Asignando {num} al bucket {digit} (dígito {digit_pos + 1})',
                    'highlight_indices': [i],
                    'bucket_assignments': bucket_assignments.copy(),
                    'current_element': num,
                    'current_digit': digit
                })
            
            # Reconstruir array desde los buckets
            new_arr = []
            for bucket_idx, bucket in enumerate(buckets):
                new_arr.extend(bucket)
                
                # Guardar paso de reconstrucción
                if bucket:
                    self.pasos.append({
                        'array': new_arr.copy(),
                        'buckets': [bucket.copy() for bucket in buckets],
                        'current_digit_pos': digit_pos,
                        'description': f'Reconstruyendo desde bucket {bucket_idx}',
                        'highlight_indices': [],
                        'bucket_assignments': [],
                        'reconstructing_bucket': bucket_idx
                    })
            
            current_arr = new_arr
            
            # Guardar paso final de esta iteración
            self.pasos.append({
                'array': current_arr.copy(),
                'buckets': [bucket.copy() for bucket in buckets],
                'current_digit_pos': digit_pos,
                'description': f'Completado ordenamiento por dígito {digit_pos + 1}',
                'highlight_indices': [],
                'bucket_assignments': [],
                'iteration_complete': True
            })
        
        # Guardar estado final
        self.pasos.append({
            'array': current_arr.copy(),
            'buckets': [],
            'current_digit_pos': -1,
            'description': '¡Ordenamiento completado!',
            'highlight_indices': [],
            'bucket_assignments': [],
            'final': True
        })
        
        self.total_pasos = len(self.pasos)
        return current_arr
    
    def visualizar_paso(self):
        """Visualiza el paso actual del algoritmo"""
        if self.paso_actual >= len(self.pasos):
            return
            
        self.ax.clear()
        paso = self.pasos[self.paso_actual]
        
        # Crear subplots
        gs = self.fig.add_gridspec(2, 2, height_ratios=[2, 1], width_ratios=[3, 1])
        
        # Subplot 1: Array principal
        ax1 = self.fig.add_subplot(gs[0, 0])
        self.visualizar_array_principal(ax1, paso)
        
        # Subplot 2: Buckets
        ax2 = self.fig.add_subplot(gs[0, 1])
        self.visualizar_buckets(ax2, paso)
        
        # Subplot 3: Información del paso
        ax3 = self.fig.add_subplot(gs[1, :])
        self.visualizar_informacion(ax3, paso)
        
        plt.tight_layout()
        self.fig.canvas.draw()
    
    def visualizar_array_principal(self, ax, paso):
        """Visualiza el array principal"""
        arr = paso['array']
        highlight_indices = paso.get('highlight_indices', [])
        
        # Crear barras
        x_pos = range(len(arr))
        colors = []
        
        for i in range(len(arr)):
            if i in highlight_indices:
                colors.append(self.colors['highlight'])
            elif paso.get('final', False):
                colors.append(self.colors['sorted'])
            else:
                colors.append(self.colors['normal'])
        
        bars = ax.bar(x_pos, arr, color=colors, alpha=0.8, edgecolor='black')
        
        # Añadir valores encima de las barras
        for i, valor in enumerate(arr):
            ax.text(i, valor + 0.5, str(valor), ha='center', va='bottom', 
                   fontweight='bold', fontsize=11)
        
        ax.set_title('Array Principal', fontweight='bold')
        ax.set_xlabel('Posición')
        ax.set_ylabel('Valor')
        ax.grid(True, alpha=0.3)
        
        # Mostrar dígito actual si aplica
        if paso.get('current_digit_pos', -1) >= 0:
            ax.text(0.02, 0.98, f'Dígito actual: {paso["current_digit_pos"] + 1}', 
                   transform=ax.transAxes, fontsize=10, 
                   bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.8))
    
    def visualizar_buckets(self, ax, paso):
        """Visualiza los buckets"""
        buckets = paso.get('buckets', [])
        
        if not buckets:
            ax.text(0.5, 0.5, 'Sin buckets', ha='center', va='center', 
                   transform=ax.transAxes, fontsize=12)
            ax.set_title('Buckets')
            return
        
        # Crear visualización de buckets
        bucket_data = []
        bucket_labels = []
        
        for i, bucket in enumerate(buckets):
            if bucket:
                bucket_data.append(len(bucket))
                bucket_labels.append(f'Bucket {i}\n({len(bucket)} elem.)')
            else:
                bucket_data.append(0)
                bucket_labels.append(f'Bucket {i}\n(0 elem.)')
        
        x_pos = range(len(bucket_data))
        colors = ['lightgreen' if count > 0 else 'lightgray' for count in bucket_data]
        
        bars = ax.bar(x_pos, bucket_data, color=colors, alpha=0.8, edgecolor='black')
        
        # Añadir etiquetas
        ax.set_xticks(x_pos)
        ax.set_xticklabels(bucket_labels, fontsize=9)
        
        # Mostrar contenido de buckets no vacíos
        for i, bucket in enumerate(buckets):
            if bucket:
                ax.text(i, len(bucket) + 0.1, str(bucket), ha='center', va='bottom', 
                       fontsize=8, fontweight='bold')
        
        ax.set_title('Buckets por Dígito', fontweight='bold')
        ax.set_ylabel('Cantidad de elementos')
        ax.grid(True, alpha=0.3)
    
    def visualizar_informacion(self, ax, paso):
        """Visualiza información del paso actual"""
        ax.axis('off')
        
        info_text = f"""
        📊 INFORMACIÓN DEL PASO {self.paso_actual + 1}/{self.total_pasos}
        
        📝 Descripción: {paso['description']}
        
        🔢 Array actual: {paso['array']}
        
        📈 Progreso: {(self.paso_actual / (self.total_pasos - 1)) * 100:.1f}%
        """
        
        if paso.get('current_digit_pos', -1) >= 0:
            info_text += f"\n 🎯 Dígito actual: {paso['current_digit_pos'] + 1}"
        
        if paso.get('current_element'):
            info_text += f"\n 🔍 Elemento actual: {paso['current_element']}"
        
        if paso.get('current_digit') is not None:
            info_text += f"\n 💡 Dígito extraído: {paso['current_digit']}"
        
        ax.text(0.05, 0.95, info_text, transform=ax.transAxes, fontsize=11,
               verticalalignment='top', bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))
    
    def navegar(self, event):
        """Maneja la navegación con teclado"""
        if event.key == 'right' or event.key == ' ':  # Siguiente paso
            if self.paso_actual < self.total_pasos - 1:
                self.paso_actual += 1
                self.visualizar_paso()
                print(f"Paso {self.paso_actual + 1}: {self.pasos[self.paso_actual]['description']}")
        
        elif event.key == 'left':  # Paso anterior
            if self.paso_actual > 0:
                self.paso_actual -= 1
                self.visualizar_paso()
                print(f"Paso {self.paso_actual + 1}: {self.pasos[self.paso_actual]['description']}")
        
        elif event.key == 'r':  # Reiniciar
            self.paso_actual = 0
            self.visualizar_paso()
            print("Reiniciado al inicio")
        
        elif event.key == 'q':  # Salir
            plt.close()
            print("¡Hasta luego!")
    
    def ejecutar_visualizacion(self):
        """Ejecuta la visualización completa"""
        # Ejecutar Radix Sort y guardar pasos
        resultado = self.radix_sort_step_by_step(self.original_array)
        
        # Configurar navegación
        self.fig.canvas.mpl_connect('key_press_event', self.navegar)
        
        # Mostrar primer paso
        self.visualizar_paso()
        
        # Instrucciones
        print("🎮 Controles de Radix Sort:")
        print("← Flecha izquierda: Paso anterior")
        print("→ Flecha derecha: Paso siguiente")
        print("Espacio: Siguiente paso")
        print("R: Reiniciar")
        print("Q: Salir\n")
        
        plt.show()
        return resultado

def probar_radix_sort():
    """Función para probar Radix Sort con diferentes casos"""
    print("🔢 Radix Sort - Visualización Interactiva\n")
    
    # Caso de prueba 1: Números con diferentes cantidades de dígitos
    print("📋 Caso 1: Números con diferentes dígitos")
    numeros1 = [170, 45, 75, 90, 802, 24, 2, 66]
    print(f"Array original: {numeros1}\n")
    
    visualizador1 = RadixSortVisual(numeros1)
    resultado1 = visualizador1.ejecutar_visualizacion()
    print(f"Resultado: {resultado1}\n")
    
    # Caso de prueba 2: Números aleatorios
    print("📋 Caso 2: Números aleatorios")
    numeros2 = np.random.randint(100, 999, 8).tolist()
    print(f"Array original: {numeros2}\n")
    
    visualizador2 = RadixSortVisual(numeros2)
    resultado2 = visualizador2.ejecutar_visualizacion()
    print(f"Resultado: {resultado2}\n")

def comparar_con_otros_algoritmos():
    """Compara Radix Sort con otros algoritmos de ordenamiento"""
    import random
    import time
    
    print("⚡ Comparación de Algoritmos de Ordenamiento\n")
    
    # Generar array de prueba
    test_array = [random.randint(100, 999) for _ in range(100)]
    
    # Radix Sort
    inicio = time.time()
    visualizador = RadixSortVisual(test_array.copy())
    resultado_radix = visualizador.radix_sort_step_by_step(test_array.copy())
    tiempo_radix = time.time() - inicio
    
    # Bubble Sort (para comparación)
    def bubble_sort(arr):
        arr_copy = arr.copy()
        n = len(arr_copy)
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr_copy[j] > arr_copy[j + 1]:
                    arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]
        return arr_copy
    
    inicio = time.time()
    resultado_bubble = bubble_sort(test_array.copy())
    tiempo_bubble = time.time() - inicio
    
    print(f"📊 Resultados de la comparación:")
    print(f"Radix Sort: {tiempo_radix:.6f} segundos")
    print(f"Bubble Sort: {tiempo_bubble:.6f} segundos")
    print(f"Mejora: {tiempo_bubble/tiempo_radix:.2f}x más rápido\n")

if __name__ == "__main__":
    # Ejecutar pruebas
    probar_radix_sort()
    # comparar_con_otros_algoritmos()  # Descomenta para ver comparación 