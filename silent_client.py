import socket
import time

with socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
) as client:

    client.connect(("127.0.0.1", 8000))

    print("Conectado al servidor")

    time.sleep(60)