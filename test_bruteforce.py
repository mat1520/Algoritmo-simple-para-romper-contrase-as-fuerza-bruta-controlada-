#ARCHIVO PARA HACER PRUEBAS UNITARIAS DE LA FUNCION DE FUERZA BRUTA PARA APLICAR EN EL ANALISIS DE TIEMPO Y LONGITUD DE CONTRASEÑA

import unittest # Importar el modulo unittest para crear pruebas unitarias de la funcion de que esta creada en bruteforce.py
from bruteforce import fuerza_bruta

class TestFuerzaBruta(unittest.TestCase):     
    def test_password_1234(self):
        # Prueba contraseña "1234"
        resultado, intentos = fuerza_bruta("1234")
        self.assertEqual(resultado, "1234")
        print(f"Contraseña '1234' encontrada en {intentos} intentos")

    def test_password_abc(self):
        # Prueba contraseña "abc"
        resultado, intentos = fuerza_bruta("abc")
        self.assertEqual(resultado, "abc")
        print(f"Contraseña 'abc' encontrada en {intentos} intentos")
    
    def test_password_abcd(self):
        # Prueba contraseña "abcd"
        resultado, intentos = fuerza_bruta("abcd")
        self.assertEqual(resultado, "abcd")
        print(f"Contraseña 'abcd' encontrada en {intentos} intentos")

    def test_password_acb1_signo(self):
        # Prueba contraseña "acb1@"
        resultado, intentos = fuerza_bruta("acb1@")
        self.assertEqual(resultado, "acb1@")
        print(f"Contraseña 'acb1@' encontrada en {intentos} intentos")
if __name__ == '__main__':
    unittest.main()