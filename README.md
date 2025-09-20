# Algoritmo Simple para Romper Contraseñas - Fuerza Bruta Controlada


### Actividad Practica: FUNDAMENTOS DE LA SEGURIDAD DE LOS SISTEMAS INFORMATICOS Y DE LA INFORMACION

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

## Tests Unitarios

Tambien decidi agregar `test_bruteforce.py` que contiene pruebas unitarias para medir el rendimiento de la función de fuerza bruta. Estos tests evalúan:

- **Número de intentos**: Cuántas combinaciones se probaron antes de encontrar la contraseña
- **Tiempo de ejecución**: Cuánto tiempo toma crackear cada contraseña
- **Verificación de resultados**: Confirma que la función encuentra correctamente las contraseñas

### Ejecutar los tests

```bash
python test_bruteforce.py
```

### Contraseñas de prueba incluidas

Los tests evalúan las siguientes contraseñas:
- `"1234"` - Contraseña de 4 caracteres numéricos
- `"abc"` - Contraseña de 3 caracteres alfabéticos
- `"abcd"` - Contraseña de 4 caracteres alfabéticos
- `"acb1@"` - Contraseña de 5 caracteres mixtos (letras + número + símbolo)

### Ejemplo de salida de tests

```
Longitud 1...
Longitud 2...
Longitud 3...
Longitud 4...
Contraseña '1234' encontrada en 19971542 intentos
.Longitud 1...
Longitud 2...
Longitud 3...
Contraseña 'abc' encontrada en 8102 intentos
.Longitud 1...
Longitud 2...
Longitud 3...
Longitud 4...
Contraseña 'abcd' encontrada en 721082 intentos
.Longitud 1...
Longitud 2...
Longitud 3...
Longitud 4...
Longitud 5...
Contraseña 'acb1@' encontrada en 64875546 intentos
.
----------------------------------------------------------------------
Ran 4 tests in 7.549s

OK
```

## Análisis Gráfico de Rendimiento

Se incluye un análisis visual que muestra cómo crece el tiempo de ejecución y el número de intentos conforme aumenta la longitud y complejidad de las contraseñas.

### Generar las gráficas

Para generar las gráficas de análisis, ejecuta:

```bash
python crear_graficas.py
```

### Resultados del Análisis

**Datos obtenidos en las pruebas:**

| Contraseña | Longitud | Tiempo (segundos) | Intentos |
|------------|----------|-------------------|----------|
| `a` | 1 | 0.0000 | 1 |
| `12` | 2 | 0.0003 | 2,521 |
| `abc` | 3 | 0.0006 | 8,102 |
| `abcd` | 4 | 0.0703 | 721,082 |
| `1234` | 4 | 1.8894 | 19,971,542 |
| `acb1@` | 5 | 6.1012 | 64,875,546 |

### Gráficas Generadas

#### 1. Tiempo vs Longitud de Contraseña
![Análisis Tiempo vs Longitud](analisis_tiempo_longitud.png)

Esta gráfica muestra:
- **Izquierda**: Cómo aumenta el tiempo de ejecución con la longitud
- **Derecha**: Cómo crece exponencialmente el número de intentos (escala logarítmica)

#### 2. Comparación por Tipo de Contraseña
![Comparación de Contraseñas](comparacion_passwords.png)

Compara los tiempos de ejecución entre diferentes tipos de contraseñas del mismo proyecto.

#### 3. Crecimiento Exponencial
![Crecimiento Exponencial](crecimiento_exponencial.png)

Visualiza claramente el crecimiento exponencial del número de intentos conforme aumenta la longitud.

### Conclusiones del Análisis

🔍 **Hallazgos principales:**

1. **Crecimiento exponencial**: El tiempo NO crece linealmente, sino exponencialmente
2. **Impacto de símbolos**: Los símbolos especiales (`@`) aumentan drásticamente la complejidad
3. **Diferencia entre tipos**: `1234` (números) vs `abcd` (letras) - ambos de 4 caracteres pero muy diferentes tiempos
4. **Escalabilidad**: Una contraseña de solo 5 caracteres mixtos ya requiere +64 millones de intentos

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
   - 4 caracteres: ~57 millones de combinaciones
   - 6 caracteres: ~4.3 mil millones de combinaciones
   - 8 caracteres: ~2.7 × 10^15 combinaciones (2.7 cuatrillones)

### Tiempos Estimados

- **2 caracteres**: El tiempo estimado es de  0.000720 segundos a 1.2134 segundos

- **4 caracteres**: El tiempo estimado es de 3.00 segundos a 5.60147 segundos

Para contraseñas de 8+ caracteres con caracteres complejos:
- **8 caracteres**: Días o semanas (dependiendo del hardware)