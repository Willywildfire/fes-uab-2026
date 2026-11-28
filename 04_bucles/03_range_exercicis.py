###
# EXERCICIS (range)
###

# Exercici 1: Imprimir números de l'1 al 10
# Imprimeix els números de l'1 al 10 (inclosos) fent servir un bucle for i range().
for i in range(1, 11):
    print(f'numero {i}')
# Exercici 2: Imprimir números senars de l'1 al 20
# Imprimeix tots els números senars entre 1 i 20 (inclosos) fent servir un bucle for i range().
for i in range(1, 11, 2):
    print(f'numero {i}')
# Exercici 3: Imprimir múltiples de 5
# Imprimeix els múltiples de 5 des del 5 fins al 50 (inclosos) fent servir un bucle for i range().
for i in range(5, 51):
    if i % 5 == 0:
         print(f'numero {i}')
        
    
# Exercici 4: Imprimir números en ordre invers
# Imprimeix els números del 10 a l'1 (inclosos) en ordre invers fent servir un bucle for i range().
for i in range(10, 0 , -1):
    print(f'numero {i}')
# Exercici 5: Suma de números en un rang
# Calcula la suma dels números de l'1 al 100 (inclosos) fent servir un bucle for i range().
suma = 0
for i in range(1, 101):
    suma += i
print(f'{suma}')
# Exercici 6: Taula de multiplicar
# Demana a l'usuari que introdueixi un número.
# Imprimeix la taula de multiplicar d'aquest número (de l'1 al 10) fent servir un bucle for i range().
numero = int(input("introdueix un numero de la taula de multiplicar"))
for i in range(1,11):
    multiplicacio = numero * i 
    print(f'{numero}x{i}={multiplicacio}')
