import random
from datetime import *

def generar_nombre():
    personajes = ["Link", "Zelda", "Ganon", "Sidon"]
    return random.choice(personajes)

def generar_clase():
    clases = ["Guerrero", "Mago", "Arquero", "Alquimista"]
    return random.choice(clases)

def generar_hp():
    return random.randint(80, 120)

def mostrar_fecha():
    return print(datetime.now())

print("=== Generador de aventura ===")
mostrar_fecha()
print("")

print("=== Heroe Generador ===")
for i in range(3):
    print(f"Heroe {i+1}: {generar_nombre()} | Clase: {generar_clase()} | HP: {generar_hp()}")