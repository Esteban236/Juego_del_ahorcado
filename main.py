
import random

# Lista inicial de palabras del juego
palabras = ["python", "computadora", "software", "teclado"]

# Seleccionar una palabra aleatoria
palabra_secreta = random.choice(palabras)

# Número inicial de intentos
intentos = 6

# Presentación inicial
print("================================")
print("       JUEGO DEL AHORCADO")
print("================================")

print("La partida está preparada.")
print("La palabra tiene", len(palabra_secreta), "letras.")
print("Intentos disponibles:", intentos)
