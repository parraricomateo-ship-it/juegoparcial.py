import random

# =========================
# CLASE BASE
# =========================
class Personaje:
    def __init__(self, nombre, vida, ataque, defensa):
        self.nombre = nombre
        self.__vida = 0
        self.set_vida(vida)
        self.__ataque = ataque
        self.__defensa = defensa

    # GETTERS
    def get_vida(self):
        return self.__vida

    def get_ataque(self):
        return self.__ataque

    def get_defensa(self):
        return self.__defensa

    # SETTERS
    def set_vida(self, vida):
        if 0 <= vida <= 100:
            self.__vida = vida
        else:
            self.__vida = 100

    def recibir_daño(self, daño):
        nueva_vida = self.get_vida() - daño
        if nueva_vida < 0:
            nueva_vida = 0
        self.__vida = nueva_vida

    def esta_vivo(self):
        return self.get_vida() > 0

    # MÉTODO A SOBRESCRIBIR
    def atacar(self, objetivo):
        daño = self.get_ataque() - objetivo.get_defensa()
        if daño < 0:
            daño = 0
        objetivo.recibir_daño(daño)
        print(f"{self.nombre} ataca a {objetivo.nombre} causando {daño} de daño.")


# =========================
# CLASES HIJAS
# =========================

class Guerrero(Personaje):
    def atacar(self, objetivo):
        daño_base = self.get_ataque() - objetivo.get_defensa()
        daño = int(daño_base * 1.2)  # +20%
        if daño < 0:
            daño = 0

        objetivo.recibir_daño(daño)
        print(f"⚔️ {self.nombre} (Guerrero) golpea con fuerza y hace {daño} de daño.")


class Mago(Personaje):
    def atacar(self, objetivo):
        daño = self.get_ataque()  # ignora defensa
        objetivo.recibir_daño(daño)
        print(f"🔮 {self.nombre} (Mago) lanza hechizo e ignora defensa causando {daño} de daño.")


class Arquero(Personaje):
    def atacar(self, objetivo):
        if self.get_ataque() > objetivo.get_defensa():
            daño = self.get_ataque() * 2
            print(f"🏹 {self.nombre} (Arquero) hace un disparo crítico!")
        else:
            daño = self.get_ataque() - objetivo.get_defensa()

        if daño < 0:
            daño = 0

        objetivo.recibir_daño(daño)
        print(f"{self.nombre} causa {daño} de daño.")


# =========================
# FUNCIÓN PARA CREAR PERSONAJES
# =========================

def crear_personaje(nombre):
    print(f"\nElige el tipo de personaje para {nombre}:")
    print("1. Guerrero")
    print("2. Mago")
    print("3. Arquero")

    opcion = input("Opción: ")

    if opcion == "1":
        return Guerrero(nombre, 100, 30, 20)
    elif opcion == "2":
        return Mago(nombre, 80, 40, 10)
    elif opcion == "3":
        return Arquero(nombre, 90, 35, 15)
    else:
        print("Opción inválida, se asigna Guerrero por defecto.")
        return Guerrero(nombre, 100, 30, 20)


# =========================
# JUEGO PRINCIPAL
# =========================

def juego():
    print("🔥 GUARDIANS OF THE ANCIENT KINGDOM 🔥")

    nombre1 = input("Nombre del jugador 1: ")
    jugador1 = crear_personaje(nombre1)

    nombre2 = input("Nombre del jugador 2: ")
    jugador2 = crear_personaje(nombre2)

    turno = 1

    while jugador1.esta_vivo() and jugador2.esta_vivo():
        print("\n" + "="*30)
        print(f"🔄 TURNO {turno}")
        print(f"{jugador1.nombre}: {jugador1.get_vida()} ❤️")
        print(f"{jugador2.nombre}: {jugador2.get_vida()} ❤️")

        input("\nPresiona ENTER para atacar...")

        # Turno jugador 1
        jugador1.atacar(jugador2)
        if not jugador2.esta_vivo():
            break

        # Turno jugador 2
        jugador2.atacar(jugador1)

        turno += 1

    print("\n" + "="*30)
    print("🏁 FIN DEL JUEGO")

    if jugador1.esta_vivo():
        print(f"🏆 {jugador1.nombre} gana!")
    else:
        print(f"🏆 {jugador2.nombre} gana!")


# EJECUTAR
juego()
