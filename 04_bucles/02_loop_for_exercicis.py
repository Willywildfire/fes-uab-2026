###
# EXERCICIS (for)
###

# Exercici 1: Imprimir números parells
# Imprimeix tots els números parells del 2 al 20 (inclosos) fent servir un bucle for.
for num in range(2, 21, 2):
    print(num)

# Exercici 2: Calcular la mitjana d'una llista
# Donada la llista de números següent:
numeros = [10, 20, 30, 40, 50]
# Calcula la mitjana dels números fent servir un bucle for.
total= 0
for num in numeros : 
    print(f"{num}\n") 
    total+= num
mitjana = float(total / len(numeros))
print(f"{mitjana}")

# Exercici 3: Buscar el màxim d'una llista
# Donada la llista de números següent:
numeros = [15, 5, 25, 10, 20]
# Troba el número màxim de la llista fent servir un bucle for.
num2 = numeros[0]
for num in numeros :
    if num > num2 :
        num2 = num

# Exercici 4: Filtrar cadenes per longitud
# Donada la llista de paraules següent:

# Crea una llista nova que contingui només les paraules amb més de 5 lletres
# fent servir un bucle for i list comprehension.
paraules = ["casa", "arbre", "sol", "elefant", "lluna"]

parau = [paraula for paraula in paraules if len(paraula) >= 5]

for paraula in parau:
    print(f"{paraula}")
# Exercici 5: Comptar paraules que comencen per una lletra
# Donada la llista de paraules següent:
paraules = ["casa", "arbre", "sol", "elefant", "lluna", "cotxe"] 
# Demana a l'usuari que introdueixi una lletra.
# Compta quantes paraules de la llista comencen per aquesta lletra (sense diferenciar majúscules/minúscules).
lletra = input("introdueix una lletra")
contador = 0
for paraula in paraules :
    if paraula.startswith(lletra):
        contador += 1 
print(f"hi ha {contador} paraules que comencen per {lletra}")    

# Exercici 6: Mesures de tensió d'un sensor
# Durant una prova s'han registrat les tensions següents (en volts):
tensions = [4.8, 5.0, 5.1, 4.9, 5.2]
# Fent servir un bucle for, calcula la tensió mitjana i imprimeix-la.
contador = 0 
total_tensions = 0 
mitjana = 0
for tensio in tensions:
    total_tensions += tensio
    contador += 1
mitjana = float(total_tensions / contador)
print(f'la mitjana de tensions es {mitjana}')

# Exercici 7: Corrent en resistències
# En un circuit s'aplica una tensió de 12 V a aquestes resistències:
resistencies = [100, 220, 470, 1000]
voltatge = 12 
# Fent servir la llei d'Ohm (I = V / R) i un bucle for, calcula i imprimeix
# el corrent que circula per cada resistència, en ampers.
numero = 0
for resistencia in resistencies:
    intensitat = voltatge / resistencia
    numero += 1
    print(f'corrent que pasa per la resistencia nuemro {numero} és {intensitat:.4f}A \n')


# Exercici 8: Mostres que superen el llindar de soroll
# Un receptor ha mesurat aquests nivells de soroll (en dBm):
nivells_soroll = [-92, -85, -78, -95, -81, -88]
# Compta, amb un bucle for, quantes mostres superen el llindar de -80 dBm
# (és a dir, tenen un valor més gran que -80) i imprimeix el resultat.
contador = 0 
for nivell in nivells_soroll:
    if nivell > -80:
        contador += 1
print(f' superen el llindar {contador}')


# Exercici 9: Càlcul de la taxa d'error de bits
# Compara els bits transmesos i rebuts:
bits_transmesos = [1, 0, 1, 1, 0, 0, 1, 0]
bits_rebuts =     [1, 0, 0, 1, 0, 1, 1, 0]
# Fent servir un bucle for i els índexs de les llistes, compta quants bits
# són diferents. Calcula i imprimeix la taxa d'error (bits diferents / total de bits).
for bit_t in bits_transmesos:
    for bit_r in bits_rebuts:
        if bit_t != bit_r:
            contador += 1
print(f'numero de bits diferents {contador}')
# Exercici 10: Període d'un senyal
# Donades les freqüències següents, en hertzs:
frequencies = [50, 100, 500, 1000]
# Fent servir un bucle for, calcula el període de cada senyal amb la fórmula
periode = []
i = 0
for f in frequencies:
    T = 1 / f 
    periode.append(T)
    i += 1
for period in periode:
    print(f'{period}\n')