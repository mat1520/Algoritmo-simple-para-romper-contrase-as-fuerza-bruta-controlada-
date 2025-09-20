## Archivo para crear graficas del analisis de tiempo y longitud de contraseñas, basado en los datos obtenidos de test_bruteforce.py

import matplotlib.pyplot as plt
import time
from bruteforce import fuerza_bruta

# Configurar matplotlib para que no muestre ventanas
import matplotlib
matplotlib.use('Agg')  # Usar backend que no requiere ventana ya que daba error en mi entorno de fedora

def generar_graficas_simples():

    # Agregamos analsis del archivo test_bruteforce.py dentro de una lista
    datos = [
        ("a", 1, 0.0000, 1),
        ("12", 2, 0.0003, 2521),
        ("abc", 3, 0.0006, 8102),
        ("abcd", 4, 0.0703, 721082),
        ("1234", 4, 1.8894, 19971542),
        ("acb1@", 5, 6.1012, 64875546)
    ]
    
# Separamos los datos en listas individuales para graficar 
    passwords = [d[0] for d in datos]
    longitudes = [d[1] for d in datos]
    tiempos = [d[2] for d in datos]
    intentos = [d[3] for d in datos]
    
    # Gráfica 1: Tiempo vs Longitud
    plt.figure(figsize=(12, 5))
    plt.subplot(1, 2, 1)
    plt.plot(longitudes, tiempos, 'bo-', linewidth=2, markersize=8)
    plt.xlabel('Longitud de Contraseña (caracteres)')
    plt.ylabel('Tiempo (segundos)')
    plt.title('Tiempo de Ejecución vs Longitud')
    plt.grid(True, alpha=0.3)
    
    # Agregar valores en cada punto de la gráfica 
    for i, (x, y) in enumerate(zip(longitudes, tiempos)):
        plt.annotate(f'{y:.3f}s', (x, y), textcoords="offset points", 
                    xytext=(0,10), ha='center')
    
    # Gráfica 2: Intentos vs Longitud (escala logarítmica)
    plt.subplot(1, 2, 2)
    plt.semilogy(longitudes, intentos, 'ro-', linewidth=2, markersize=8)
    plt.xlabel('Longitud de Contraseña (caracteres)')
    plt.ylabel('Número de Intentos (escala log)')
    plt.title('Intentos vs Longitud')
    plt.grid(True, alpha=0.3)

    # Agregar valores en cada punto de la gráfica
    for i, (x, y) in enumerate(zip(longitudes, intentos)):
        plt.annotate(f'{y:,}', (x, y), textcoords="offset points", 
                    xytext=(0,10), ha='center', fontsize=8)
    
    plt.tight_layout()
    plt.savefig('analisis_tiempo_longitud.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Gráfica 1 guardada: analisis_tiempo_longitud.png")
    
    # Gráfica 2: Comparación por contraseña
    plt.figure(figsize=(12, 6))
    colores = ['lightblue', 'lightgreen', 'lightcoral', 'khaki', 'plum', 'lightsalmon']
    barras = plt.bar(passwords, tiempos, color=colores)
    plt.xlabel('Contraseña')
    plt.ylabel('Tiempo (segundos)')
    plt.title('Tiempo de Ejecución por Contraseña')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3, axis='y')
    
    # Agregar valores en las barras de la gráfica
    for barra, tiempo in zip(barras, tiempos):
        plt.text(barra.get_x() + barra.get_width()/2, barra.get_height() + max(tiempos)*0.01,
                f'{tiempo:.3f}s', ha='center', va='bottom', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('comparacion_passwords.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Gráfica 2 guardada: comparacion_passwords.png")

    # Gráfica 3: Crecimiento exponencial
    plt.figure(figsize=(10, 6))
    
    plt.semilogy(longitudes, intentos, 'go-', linewidth=3, markersize=10, label='Intentos reales')
    plt.xlabel('Longitud de Contraseña')
    plt.ylabel('Número de Intentos (escala logarítmica)')
    plt.title('Crecimiento Exponencial: Intentos vs Longitud')
    plt.grid(True, alpha=0.3)
    plt.legend()
    
    # Agregar anotaciones con el nombre de la contraseña y el número de intentos
    for i, (x, y, pwd) in enumerate(zip(longitudes, intentos, passwords)):
        plt.annotate(f'{pwd}\n{y:,}', (x, y), textcoords="offset points", 
                    xytext=(15,15), ha='left', fontsize=9,
                    bbox=dict(boxstyle="round,pad=0.3", facecolor=colores[i], alpha=0.7))
    
    plt.tight_layout()
    plt.savefig('crecimiento_exponencial.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Gráfica 3 guardada: crecimiento_exponencial.png")
    return datos

if __name__ == "__main__":
    generar_graficas_simples()