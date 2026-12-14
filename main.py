import tkinter as tk
import random

PALABRAS = {
    "Basico": ["casa", "perro", "gato", "mesa", "libro"],
    "Medio": ["teclado", "escuela", "ventana", "celular", "musica"],
    "Dificil": ["programacion", "computadora", "ingenieria",
                "desarrollo", "electricidad"]
}
MAX_INTENTOS = 6

nivel_actual = ""
palabra_secreta = ""
letras_adivinadas = []
letras_utilizadas = []
intentos = MAX_INTENTOS

ventana = tk.Tk()
ventana.title("Juego del Ahorcado")
ventana.geometry("560x650")
ventana.resizable(False, False)

etiqueta_palabra = None
etiqueta_intentos = None
etiqueta_letras = None
etiqueta_mensaje = None
entrada = None
lienzo = None


def limpiar_ventana():
    for elemento in ventana.winfo_children():
        elemento.destroy()


def bienvenida():
    limpiar_ventana()
    tk.Label(ventana, text="JUEGO DEL AHORCADO",
             font=("Arial", 24, "bold")).pack(pady=55)
    tk.Label(ventana, text="Adivina la palabra antes de quedarte sin intentos.",
             font=("Arial", 12)).pack(pady=15)
    tk.Button(ventana, text="INGRESAR", width=22,
              command=seleccionar_nivel).pack(pady=15)
    tk.Button(ventana, text="SALIR", width=22,
              command=ventana.destroy).pack(pady=10)


def seleccionar_nivel():
    limpiar_ventana()
    tk.Label(ventana, text="SELECCIONA UN NIVEL",
             font=("Arial", 21, "bold")).pack(pady=40)
    tk.Button(ventana, text="BASICO", width=22,
              command=lambda: iniciar_juego("Basico")).pack(pady=12)
    tk.Button(ventana, text="MEDIO", width=22,
              command=lambda: iniciar_juego("Medio")).pack(pady=12)
    tk.Button(ventana, text="DIFICIL", width=22,
              command=lambda: iniciar_juego("Dificil")).pack(pady=12)
    tk.Button(ventana, text="VOLVER", command=bienvenida).pack(pady=25)


def mostrar_palabra():
    resultado = ""
    for letra in palabra_secreta:
        if letra in letras_adivinadas:
            resultado += letra + " "
        else:
            resultado += "_ "
    etiqueta_palabra.config(text=resultado.strip())


def dibujar_ahorcado():
    lienzo.delete("all")
    lienzo.create_line(35, 255, 195, 255, width=4)
    lienzo.create_line(75, 255, 75, 25, width=4)
    lienzo.create_line(75, 25, 165, 25, width=4)
    lienzo.create_line(165, 25, 165, 55, width=4)
    errores = MAX_INTENTOS - intentos
    if errores >= 1:
        lienzo.create_oval(145, 55, 185, 95, width=3)
    if errores >= 2:
        lienzo.create_line(165, 95, 165, 165, width=3)
    if errores >= 3:
        lienzo.create_line(165, 112, 130, 140, width=3)
    if errores >= 4:
        lienzo.create_line(165, 112, 200, 140, width=3)
    if errores >= 5:
        lienzo.create_line(165, 165, 135, 210, width=3)
    if errores >= 6:
        lienzo.create_line(165, 165, 195, 210, width=3)


def actualizar_juego():
    mostrar_palabra()
    dibujar_ahorcado()
    etiqueta_intentos.config(text="Intentos restantes: " + str(intentos))
    texto = ", ".join(letras_utilizadas) if letras_utilizadas else "Ninguna"
    etiqueta_letras.config(text="Letras utilizadas: " + texto)


def iniciar_juego(nivel):
    global nivel_actual, palabra_secreta
    global letras_adivinadas, letras_utilizadas, intentos
    global etiqueta_palabra, etiqueta_intentos, etiqueta_letras
    global etiqueta_mensaje, entrada, lienzo

    nivel_actual = nivel
    palabra_secreta = random.choice(PALABRAS[nivel_actual])
    letras_adivinadas = []
    letras_utilizadas = []
    intentos = MAX_INTENTOS

    limpiar_ventana()
    tk.Label(ventana, text="JUEGO DEL AHORCADO",
             font=("Arial", 21, "bold")).pack(pady=10)
    tk.Label(ventana, text="Nivel: " + nivel_actual,
             font=("Arial", 12)).pack(pady=3)

    etiqueta_palabra = tk.Label(ventana, text="", font=("Arial", 23, "bold"))
    etiqueta_palabra.pack(pady=12)
    etiqueta_intentos = tk.Label(ventana, text="", font=("Arial", 12))
    etiqueta_intentos.pack(pady=3)
    etiqueta_letras = tk.Label(ventana, text="Letras utilizadas: Ninguna",
                               font=("Arial", 10), wraplength=500)
    etiqueta_letras.pack(pady=5)

    lienzo = tk.Canvas(ventana, width=240, height=275, bg="white")
    lienzo.pack(pady=8)

    tk.Label(ventana, text="Escribe una letra:", font=("Arial", 11)).pack()
    entrada = tk.Entry(ventana, font=("Arial", 16), width=8, justify="center")
    entrada.pack(pady=5)
    entrada.bind("<Return>", comprobar_letra)
    entrada.focus_set()

    tk.Button(ventana, text="COMPROBAR LETRA",
              command=comprobar_letra).pack(pady=5)
    etiqueta_mensaje = tk.Label(ventana, text="", font=("Arial", 11),
                                wraplength=500)
    etiqueta_mensaje.pack(pady=7)
    tk.Button(ventana, text="VOLVER AL MENU",
              command=seleccionar_nivel).pack(pady=5)
    actualizar_juego()


def comprobar_letra(evento=None):
    global intentos
    letra = entrada.get().lower().strip()
    entrada.delete(0, tk.END)

    if len(letra) != 1 or not letra.isalpha():
        etiqueta_mensaje.config(
            text="Entrada no valida. Escribe solamente una letra.", fg="red")
        return

    if letra in letras_utilizadas:
        etiqueta_mensaje.config(
            text="Esa letra ya fue ingresada. Prueba con otra.", fg="red")
        return

    letras_utilizadas.append(letra)
    if letra in palabra_secreta:
        letras_adivinadas.append(letra)
        etiqueta_mensaje.config(
            text="Correcto. La letra esta en la palabra.", fg="green")
    else:
        intentos -= 1
        etiqueta_mensaje.config(
            text="La letra no se encuentra en la palabra.", fg="red")

    actualizar_juego()

    if all(letra_secreta in letras_adivinadas
           for letra_secreta in palabra_secreta):
        resultado(True)
    elif intentos == 0:
        resultado(False)


def resultado(gano):
    limpiar_ventana()
    if gano:
        titulo, color = "¡FELICIDADES! HAS GANADO", "green"
    else:
        titulo, color = "HAS PERDIDO", "red"

    tk.Label(ventana, text=titulo, font=("Arial", 22, "bold"),
             fg=color).pack(pady=35)
    tk.Label(ventana, text="La palabra era: " + palabra_secreta,
             font=("Arial", 16)).pack(pady=15)
    tk.Button(ventana, text="JUGAR NUEVAMENTE", width=25,
              command=lambda: iniciar_juego(nivel_actual)).pack(pady=12)
    tk.Button(ventana, text="CAMBIAR DE NIVEL", width=25,
              command=seleccionar_nivel).pack(pady=12)
    tk.Button(ventana, text="SALIR", width=25,
              command=ventana.destroy).pack(pady=12)


bienvenida()
ventana.mainloop()