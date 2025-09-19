import itertools
import time

def fuerza_bruta(contrasenia, long_max=12):
    alphabet = "abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()-_=+[]{};:,.<>?/|"
    attempts = 0
    
    for longitud in range(1, long_max + 1):
        print(f"Longitud {longitud}...")
        for intento in itertools.product(alphabet, repeat=longitud):
            attempts += 1
            intento_s = ''.join(intento)
            if intento_s == contrasenia:
                return intento_s, attempts
    return None, attempts


contrasenia = input("Ingresa la contraseña: ")

start_time = time.time()
encontrada, attempts = fuerza_bruta(contrasenia, long_max=12)
end_time = time.time()
elapsed_time = end_time - start_time

print(f"Contraseña encontrada: {encontrada}")
print(f"Tiempo transcurrido: {elapsed_time:.2f} segundos")
print(f"Intentos realizados: {attempts}")