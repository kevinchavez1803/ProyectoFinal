
from Librerias.funciones import *

jugar = "S"

# Bucle principal del juego
while jugar == "S":

    mostrarEncabezado()

    numeroAleatorio = generarNumero()
    intentos = 0
    adivinado = False

    # Bucle para adivinar el numero
    while adivinado == False:

        numeroUsuario = ingresarNumero()

        intentos = intentos + 1

        adivinado = compararNumeros(
            numeroUsuario,
            numeroAleatorio
        )

    # Mostrar resultados
    mostrarResultados(numeroAleatorio, intentos)

    # Preguntar si desea continuar
    jugar = continuarJuego()

print("==============================")
print("      GRACIAS POR JUGAR       ")
print("==============================")
