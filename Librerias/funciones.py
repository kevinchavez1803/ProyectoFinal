
import random


# Funcion para mostrar el encabezado
def mostrarEncabezado():

    print("==============================")
    print("      ADIVINA EL NUMERO       ")
    print("==============================")
    print("Adivina un numero del 1 al 100")


# Funcion para generar un numero aleatorio
def generarNumero():

    return random.randint(1, 100)


# Funcion para ingresar y validar numeros
def ingresarNumero():

    while True:

        try:

            numero = int(input("Ingrese un numero: "))

            if numero >= 1 and numero <= 100:
                return numero
            else:
                print("Ingrese un numero entre 1 y 100")

        except ValueError:

            print("Error: Ingrese un numero entero")


# Funcion para comparar los numeros
def compararNumeros(numeroUsuario, numeroAleatorio):

    if numeroUsuario == numeroAleatorio:

        print("Felicidades! Adivinaste el numero")
        return True

    elif numeroUsuario < numeroAleatorio:

        print("El numero secreto es mayor")
        return False

    else:

        print("El numero secreto es menor")
        return False


# Funcion para mostrar resultados
def mostrarResultados(numeroAleatorio, intentos):

    print("==============================")
    print("Numero correcto:", numeroAleatorio)
    print("Cantidad de intentos:", intentos)
    print("==============================")


# Funcion para volver a jugar
def continuarJuego():

    while True:

        opcion = input("Desea jugar nuevamente? (S/N): ")
        opcion = opcion.upper().strip()

        if opcion == "S" or opcion == "N":
            return opcion
        else:
            print("Error: Ingrese S o N")
