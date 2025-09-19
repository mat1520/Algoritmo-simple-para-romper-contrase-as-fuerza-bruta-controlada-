# Algoritmo Simple para Romper Contraseñas - Fuerza Bruta Controlada

Este programa implementa un algoritmo de fuerza bruta para encontrar contraseñas mediante la generación sistemática de todas las combinaciones posibles de caracteres.

## Descripción

El algoritmo utiliza la biblioteca `itertools` de Python para generar todas las combinaciones posibles de caracteres desde longitud 1 hasta un máximo especificado (por defecto 12 caracteres). El alfabeto incluye:
- Letras minúsculas (a-z)
- Números (0-9)
- Letras mayúsculas (A-Z)
- Símbolos especiales (!@#$%^&*()-_=+[]{};:,.<>?/|)

## Cómo ejecutar el programa

### Requisitos
- Python 3.x instalado

- Clonar el repositorio 
```bash
https://github.com/mat1520/Algoritmo-simple-para-romper-contrase-as-fuerza-bruta-controlada-   
```

### Ejecución
1. Abrir una terminal en el directorio del proyecto
2. Ejecutar el siguiente comando:

```bash
python bruteforce.py
```

3. El programa solicitará que ingreses la contraseña a encontrar
4. Presiona Enter y el programa comenzará la búsqueda

## Ejemplos de salida

### Ejemplo 1: Contraseña simple
```
Ingresa la contraseña: abc
Longitud 1...
Longitud 2...
Longitud 3...
Contraseña encontrada: abc
Tiempo transcurrido: 0.00 segundos
Intentos realizados: 8102
```

### Ejemplo 2: Contraseña con números
```
Enter the secret to brute-force: 1232
Found: 1232
Attempts: 39816595
Elapsed time: 3.720073 seconds
```


### Ejemplo 3: Contraseña con mayúsculas y símbolos
```
Enter the secret to brute-force: A@S
Found: A@S
Attempts: 224415
Elapsed time: 0.028708 seconds
```

## Reflexión: ¿Qué pasa si la contraseña tiene 8+ caracteres y usa mayúsculas, números y símbolos?

### Complejidad Exponencial
Cuando una contraseña tiene 8 o más caracteres y utiliza el conjunto completo de caracteres (mayúsculas, minúsculas, números y símbolos), el tiempo de ejecución se vuelve exponencialmente mayor debido a que:

1. **Tamaño del alfabeto**: El programa utiliza 87 caracteres diferentes
2. **Combinaciones posibles**: Para una contraseña de longitud n, hay 87^n combinaciones posibles
3. **Crecimiento exponencial**: 
   - 4 caracteres: ~57 millones de combinaciones[text](analisis_grafico.py)
   - 6 caracteres: ~4.3 mil millones de combinaciones
   - 8 caracteres: ~2.7 × 10^15 combinaciones (2.7 cuatrillones)

### Tiempos Estimados

- **2 caracteres**: El tiempo estimado es de  0.000720 segundos a 1.2134 segundos

- **4 caracteres**: El tiempo estimado es de 3.00 segundos a 5.60147 segundos

Para contraseñas de 8+ caracteres con caracteres complejos:
- **8 caracteres**: Días o semanas (dependiendo del hardware)

### Limitaciones del Enfoque
1. **Escalabilidad**: El algoritmo de fuerza bruta no es práctico para contraseñas seguras
2. **Recursos computacionales**: Requiere cantidades masivas de procesamiento
3. **Tiempo**: Se vuelve inviable para uso real