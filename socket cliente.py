# cliente_socket
import socket
import json
import pandas as pd

HOST = "127.0.0.1"
PORT = 5000

archivo = r"C:\UPV\2º\Cuatrimestre A\ATD\proyecto\music_weather_data_tokyo_11.csv"

df = pd.read_csv(archivo)
datos = df.to_dict(orient="records")

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))
#s.sendall(json.dumps(datos).encode())  
s.sendall("STOP".encode())
s.close()

print("Enviado:", archivo)
