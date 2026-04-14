def calcular_dano(ataque, defensa):
    dano = ataque - defensa
    if dano < 0:
        return 0
    else:
        return dano


def aplicar_dano(hp_actual, dano):
    hp = hp_actual - dano
    if hp < 0:
        return 0
    else:
        return hp


def mostrar_estado(nombre, hp, hp_max=100):
    print(f"{nombre}: {hp}/{hp_max}")


def realizar_ataque(atacante, defensor, dano):
    print(f"{atacante} ataca a {defensor} por {dano} de dano!")


hp_heroe = 100
hp_villano = 50

print("=== Estado inicial ===")
mostrar_estado("Heroe", hp_heroe)
mostrar_estado("Villano", hp_villano)
print("")

dano_hecho = calcular_dano(ataque=25, defensa=10)
realizar_ataque("Heroe", "Enemigo", dano_hecho)
nuevo_hp = aplicar_dano(hp_villano, dano_hecho)
mostrar_estado("Villano", nuevo_hp)
print("")

realizar_ataque("Heroe", "Enemigo", dano_hecho)
nuevo_hp = aplicar_dano(nuevo_hp, dano_hecho)
mostrar_estado("Villano", nuevo_hp)
print("")

realizar_ataque("Heroe", "Enemigo", dano_hecho)
nuevo_hp = aplicar_dano(nuevo_hp, dano_hecho)
mostrar_estado("Villano", nuevo_hp)
print("")

realizar_ataque("Heroe", "Enemigo", dano_hecho)
nuevo_hp = aplicar_dano(nuevo_hp, dano_hecho)
mostrar_estado("Villano", nuevo_hp)
print("")