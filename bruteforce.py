#ARCHIVO PRINCIPAL DEL PROYECTO

import itertools
import time

#Inicio de la funcion de fuerza bruta
def fuerza_bruta(contrasenia, long_max=8):
    # Definir el alfabeto a utilizar con mayusculas, minusculas, numeros y simbolos
    alphabet = "abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()-_=+[]{};:,.<>?/|"
    #inicializar contador de intentos para imprimirlo al final
    attempts = 0
    # Iterar sobre todas las combinaciones posibles de la longitud dada 
    for longitud in range(1, long_max + 1):
        print(f"Longitud {longitud}...")
        # Generar todas las combinaciones posibles de la longitud dada
        for intento in itertools.product(alphabet, repeat=longitud):
            #sumar 1 al contador de intentos
            attempts += 1
            # Unir la tupla en una cadena
            intento_s = ''.join(intento)
            if intento_s == contrasenia:
                # Si la contraseña coincide, devolverla junto con el numero de intentos realizados
                return intento_s, attempts
    return None, attempts

# Código principal que solo se ejecuta si se llama directamente
if __name__ == "__main__":
    # Solicitar al usuario que ingrese la contraseña
    contrasenia = input("Ingresa la contraseña: ")
    # Medir el tiempo que tarda en encontrar la contraseña
    start_time = time.time()
    encontrada, attempts = fuerza_bruta(contrasenia, long_max=12)
    end_time = time.time()
    elapsed_time = end_time - start_time

    # Imprimir el resultado
    print(f"Contraseña encontrada: {encontrada}")
    print(f"Tiempo transcurrido: {elapsed_time:.2f} segundos")
    print(f"Intentos realizados: {attempts}")