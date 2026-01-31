import socket
import json
import pandas as pd

HOST = "127.0.0.1"
PORT = 5000

datos_totales = []

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Servidor escuchando...")

while True:
    conn, addr = server.accept()
    print("Datos recibidos de", addr)

    buffer = b""
    while True:
        parte = conn.recv(4096)
        if not parte:
            break
        buffer += parte

    mensaje = buffer.decode()

    if mensaje == "STOP":
        print("Cerrando servidor...")
        conn.close()
        server.close()
        break

    recibido = json.loads(mensaje)
    datos_totales.extend(recibido)

    df = pd.DataFrame(datos_totales)
    df.to_csv("datos_unificados.csv", index=False)

    conn.close()
