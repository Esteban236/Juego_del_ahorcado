import random

# Lista de palabras que puede seleccionar el juego
PALABRAS = [
    "python",
    "computadora",
    "software",
    "teclado",
    "programacion",
    "ingenieria"
]

# Cantidad máxima de intentos permitidos
MAX_INTENTOS = 6


def seleccionar_palabra():
    """Selecciona una palabra aleatoria de la lista."""
    return random.choice(PALABRAS)


def mostrar_palabra(palabra, letras_adivinadas):
    """Muestra las letras descubiertas y oculta las restantes."""
    resultado = ""

    # Recorre cada letra de la palabra secreta
    for letra in palabra:
        if letra in letras_adivinadas:
            resultado += letra + " "
        else:
            resultado += "_ "

    return resultado.strip()


def solicitar_letra(letras_utilizadas):
    """Solicita una letra y comprueba que la entrada sea válida."""
    while True:
        letra = input("\nIngresa una letra: ").lower().strip()

        # Comprueba que se haya escrito una sola letra
        if len(letra) != 1 or not letra.isalpha():
            print("Entrada no válida. Ingresa solamente una letra.")
        elif letra in letras_utilizadas:
            print("Ya ingresaste esa letra. Intenta con otra.")
        else:
            return letra


def jugar_partida():
    """Controla el desarrollo de una partida."""
    palabra_secreta = seleccionar_palabra()
    letras_adivinadas = []
    letras_utilizadas = []
    intentos = MAX_INTENTOS

    print("\n========== JUEGO DEL AHORCADO ==========")
    print("Adivina la palabra ingresando una letra a la vez.")

    # El ciclo continúa mientras queden intentos y no se complete la palabra
    while intentos > 0:
        print("\nPalabra:", mostrar_palabra(palabra_secreta, letras_adivinadas))
        print("Intentos restantes:", intentos)
        print("Letras utilizadas:", ", ".join(letras_utilizadas) if letras_utilizadas else "Ninguna")

        letra = solicitar_letra(letras_utilizadas)
        letras_utilizadas.append(letra)

        # Comprueba si la letra ingresada pertenece a la palabra
        if letra in palabra_secreta:
            print("¡Correcto! La letra se encuentra en la palabra.")
            letras_adivinadas.append(letra)
        else:
            print("La letra no se encuentra en la palabra.")
            intentos -= 1

        # Comprueba si todas las letras de la palabra fueron descubiertas
        if all(letra_secreta in letras_adivinadas for letra_secreta in palabra_secreta):
            print("\n¡Felicidades! Has ganado.")
            print("La palabra era:", palabra_secreta)
            return

    # Si se terminan los intentos, el jugador pierde
    print("\nTe has quedado sin intentos. Has perdido.")
    print("La palabra correcta era:", palabra_secreta)


def main():
    """Inicia el programa y permite repetir las partidas."""
    while True:
        jugar_partida()

        respuesta = input("\n¿Deseas jugar nuevamente? (s/n): ").lower().strip()

        if respuesta == "s":
            print("\nPreparando una nueva partida...")
        elif respuesta == "n":
            print("\nGracias por jugar. ¡Hasta pronto!")
            break
        else:
            print("Respuesta no válida. El juego finalizará.")
            break


# Punto de entrada del programa
if __name__ == "__main__":
    main()
