

import random


numero_secreto = random

numero_secreto = random.randint(1,100)
adivinado = False
cant_max_intentos = 5
cant_intentos = 0

print ("Bienvenido al juego de adivinar el numero secreto")

while not adivinado and cant_intentos < cant_max_intentos:
    entrada = input("Introduce un numero del 1 al 99: ")
    numero = int(entrada)

    if numero == numero_secreto:
     print("Felicitaciones has adivinado el numero secreto")
     adivinado = True
    elif numero < numero_secreto:
       print("El numero es mayor al ingresado")
    else:
       print("El numero es menor al ingresado")
        
    cant_intentos += 1

if not cant_intentos < cant_max_intentos:
   print ("Perdiste, perdiste, no hay nadie peor que vos")


