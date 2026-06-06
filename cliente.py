# cliente que se conecta al servidor y le manda una tarea

import socket

HOST = "127.0.0.1"
PUERTO = 5000


def enviar_tarea(tarea):
    # creo el socket y me conecto
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.connect((HOST, PUERTO))

    # mando la tarea
    cliente.send(tarea.encode("utf-8"))

    # espero la respuesta
    datos = cliente.recv(1024)
    respuesta = datos.decode("utf-8")
    print("Resultado: " + respuesta)

    cliente.close()


if __name__ == "__main__":
    print("Escribi un numero, el servidor calcula la suma hasta ese numero.")
    print("Escribi 'salir' para terminar.")

    while True:
        tarea = input("numero: ")

        if tarea == "salir":
            print("Chau!")
            break

        enviar_tarea(tarea)
