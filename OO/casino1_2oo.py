import tkinter as tk
from random import randint

class Juego:
    def __init__(self, casino):
        self.casino = casino

    def jugar(self):
        pass

class Ruleta(Juego):
    def jugar(self, apuesta):
        numero = randint(0, 36)
        resultado_texto = f"🎡 La ruleta giró y cayó en el número: {numero}\n"

        if numero == 0:
            resultado_texto += "¡Felicidades, ganaste la ruleta! 🏆"
            self.casino.dinero += apuesta * 35
        else:
            resultado_texto += "Lo siento, perdiste. 💸"
            self.casino.dinero -= apuesta

        return resultado_texto

class Blackjack(Juego):
    def jugar(self):
        carta_jugador = randint(1, 11)
        carta_banca = randint(1, 11)
        resultado_texto = f"🃏 Tu carta: {carta_jugador}, Carta de la banca: {carta_banca}\n"

        if carta_jugador > carta_banca:
            resultado_texto += "¡Ganaste el Blackjack! 🏆"
            self.casino.dinero += 10
        elif carta_jugador < carta_banca:
            resultado_texto += "Perdiste el Blackjack. 💸"
            self.casino.dinero -= 10
        else:
            resultado_texto += "Empate. ¡Buena suerte la próxima vez! 🤝"

        return resultado_texto

class Slots(Juego):
    def jugar(self):
        simbolos = ["🍒", "🔔", "💎", "🍋", "🍉"]
        resultado = [simbolos[randint(0, 4)] for _ in range(3)]
        resultado_texto = f"🎰 Resultado: {' | '.join(resultado)}\n"

        if resultado[0] == resultado[1] == resultado[2]:
            resultado_texto += "¡Jackpot! Ganaste en los Slots! 🏆"
            self.casino.dinero += 50
        else:
            resultado_texto += "No ganaste esta vez. 💸"
            self.casino.dinero -= 10

        return resultado_texto

class Casino:
    def __init__(self):
        self.dinero = 100
        self.ventana = tk.Tk()
        self.ventana.title("Casino 🎰")

        # Etiqueta de dinero
        self.etiqueta_dinero = tk.Label(self.ventana, text=f"Dinero: ${self.dinero}", font=("Arial", 14))
        self.etiqueta_dinero.pack(pady=10)

        # Botón para Ruleta
        self.boton_ruleta = tk.Button(self.ventana, text="🎡 Jugar Ruleta", command=self.ruleta, width=20, height=2)
        self.boton_ruleta.pack(pady=5)

        # Botón para Blackjack
        self.boton_blackjack = tk.Button(self.ventana, text="🃏 Jugar Blackjack", command=self.blackjack, width=20, height=2)
        self.boton_blackjack.pack(pady=5)

        # Botón para Slots
        self.boton_slots = tk.Button(self.ventana, text="🎰 Jugar Slots", command=self.slots, width=20, height=2)
        self.boton_slots.pack(pady=5)

        # Etiqueta de resultado
        self.etiqueta_resultado = tk.Label(self.ventana, text="", font=("Arial", 12))
        self.etiqueta_resultado.pack(pady=10)

        # Entrada de apuesta
        self.etiqueta_apuesta = tk.Label(self.ventana, text="Introduce tu apuesta:", font=("Arial", 12))
        self.etiqueta_apuesta.pack(pady=5)
        self.entry_apuesta = tk.Entry(self.ventana)
        self.entry_apuesta.pack(pady=5)

        # Instancias de juegos
        self.juego_ruleta = Ruleta(self)
        self.juego_blackjack = Blackjack(self)
        self.juego_slots = Slots(self)

    def ruleta(self):
        try:
            apuesta = int(self.entry_apuesta.get())
        except ValueError:
            self.etiqueta_resultado.config(text="Ingresa una cantidad válida.")
            return

        resultado = self.juego_ruleta.jugar(apuesta)
        self.mostrar_resultado(resultado)

    def blackjack(self):
        resultado = self.juego_blackjack.jugar()
        self.mostrar_resultado(resultado)

    def slots(self):
        resultado = self.juego_slots.jugar()
        self.mostrar_resultado(resultado)

    def mostrar_resultado(self, resultado):
        self.etiqueta_resultado.config(text=resultado)
        self.etiqueta_dinero.config(text=f"Dinero: ${self.dinero}")

    def jugar(self):
        self.ventana.mainloop()

if __name__ == "__main__":
    casino = Casino()
    casino.jugar()
