import tkinter as tk
from random import randint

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

    def ruleta(self):
        try:
            apuesta = int(self.entry_apuesta.get())
        except ValueError:
            self.etiqueta_resultado.config(text="Ingresa una cantidad válida.")
            return

        numero = randint(0, 36)
        resultado_texto = f"🎡 La ruleta giró y cayó en el número: {numero}\n"

        if numero == 0:
            resultado_texto += "¡Felicidades, ganaste la ruleta! 🏆"
            self.dinero += apuesta * 35
        else:
            resultado_texto += "Lo siento, perdiste. 💸"
            self.dinero -= apuesta

        self.etiqueta_resultado.config(text=resultado_texto)
        self.etiqueta_dinero.config(text=f"Dinero: ${self.dinero}")

    def blackjack(self):
        carta_jugador = randint(1, 11)
        carta_banca = randint(1, 11)
        resultado_texto = f"🃏 Tu carta: {carta_jugador}, Carta de la banca: {carta_banca}\n"

        if carta_jugador > carta_banca:
            resultado_texto += "¡Ganaste el Blackjack! 🏆"
            self.dinero += 10
        elif carta_jugador < carta_banca:
            resultado_texto += "Perdiste el Blackjack. 💸"
            self.dinero -= 10
        else:
            resultado_texto += "Empate. ¡Buena suerte la próxima vez! 🤝"

        self.etiqueta_resultado.config(text=resultado_texto)
        self.etiqueta_dinero.config(text=f"Dinero: ${self.dinero}")

    def slots(self):
        simbolos = ["🍒", "🔔", "💎", "🍋", "🍉"]
        resultado = [simbolos[randint(0, 4)] for _ in range(3)]
        resultado_texto = f"🎰 Resultado: {' | '.join(resultado)}\n"

        if resultado[0] == resultado[1] == resultado[2]:
            resultado_texto += "¡Jackpot! Ganaste en los Slots! 🏆"
            self.dinero += 50
        else:
            resultado_texto += "No ganaste esta vez. 💸"
            self.dinero -= 10

        self.etiqueta_resultado.config(text=resultado_texto)
        self.etiqueta_dinero.config(text=f"Dinero: ${self.dinero}")

    def jugar(self):
        self.ventana.mainloop()

if __name__ == "__main__":
    casino = Casino()
    casino.jugar()
