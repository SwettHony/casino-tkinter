# Casino Escritorio (Tkinter)

Aplicación de escritorio de casino (ruleta, blackjack, slots) con Tkinter. Incluye dos versiones para mostrar la evolución del diseño: de procedural a orientado a objetos con herencia.

## Estructura

- `procedural/casino1_2pros.py` — toda la lógica dentro de una sola clase `Casino`, sin herencia entre juegos.
- `poo/casino1_2oo.py` — refactor con clase base `Juego` y subclases `Ruleta`, `Blackjack`, `Slots`, cada una con su propio método `jugar()`.

## Juegos

Mismos tres juegos: ruleta, blackjack (versión simplificada de una carta), slots.

## Requisitos

Python 3 con Tkinter (incluido de fábrica en Windows; en Linux puede requerir `sudo apt install python3-tk`).

## Ejecución

\`\`\`bash
python casino1_2oo.py
\`\`\`
