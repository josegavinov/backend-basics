import socket
import time
import threading
    
def handle_client(connection, address):
    with connection:
        data = connection.recv(4096)
        print(f"Conexion aceptada: {address}")
        request = data.decode("utf-8")
        if request.startswith("GET /slow"):
            print("Procesando solicitud lenta")
            time.sleep(10)

        body =  "Bienvenido a TaskFlow API".encode("utf-8")

        response = (
            "HTTP/1.1 200 OK\r\n"
            "Content-Type: text/plain; charset=utf-8\r\n"
            f"Content-Length: {len(body)}\r\n"
            "Connection: close\r\n"
            "\r\n"
        ).encode("utf-8") + body

        connection.sendall(response)

with socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind(("127.0.0.1", 8000))
    server.listen()

    print("Servidor escuchando...")

    
    while True:
        connection, address = server.accept()
        

        thread_a = threading.Thread(
            target=handle_client,
            args=(connection,address)
        )

        thread_a.start()
        print(f"Hilos activos: {threading.active_count()}")

        

