# servidor con hilos

import socket
import threading

HOST = "127.0.0.1"
PUERTO = 5000


def procesar_tarea(conexion, direccion):
    # recibo lo que manda el cliente
    datos = conexion.recv(1024)
    tarea = datos.decode("utf-8")
    print("cliente " + str(direccion) + " mando: " + tarea)

    # intento convertir a numero y calcular la suma
    try:
        numero = int(tarea)
        resultado = 0
        for i in range(1, numero + 1):
            resultado = resultado + i
        respuesta = "La suma de 1 a " + str(numero) + " es " + str(resultado)
    except ValueError:
        respuesta = "Error: tenes que enviar un numero entero"

    # mando la respuesta y cierro
    conexion.send(respuesta.encode("utf-8"))
    conexion.close()


def iniciar_servidor():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind((HOST, PUERTO))
    servidor.listen(5)
    print("Servidor escuchando en " + HOST + ":" + str(PUERTO))

    while True:
        conexion, direccion = servidor.accept()
        print("se conecto: " + str(direccion))

        # creo un hilo nuevo para atender a este cliente
        hilo = threading.Thread(target=procesar_tarea, args=(conexion, direccion))
        hilo.start()


if __name__ == "__main__":
    try:
        iniciar_servidor()
    except KeyboardInterrupt:
        print("\nServidor detenido")
