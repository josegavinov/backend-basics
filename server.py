import socket
import time
import threading
from concurrent.futures import ThreadPoolExecutor
    
def handle_client(connection, address):
    with connection:

        connection.settimeout(5)
        try:
            data = connection.recv(4096)
            if not data:
                return
            print(f"Procesando conexion: {address}")
            request = data.decode("utf-8")
            if request.startswith("GET /slow "):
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
        except TimeoutError: 
            print(f"Timeout del cliente: {address}")
        
        
        
        
        

with socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind(("127.0.0.1", 8000))
    server.listen()

    print("Servidor escuchando...")

    with ThreadPoolExecutor(max_workers=3) as executor:  
        while True:
            connection, address = server.accept()
            print(f"Conexion aceptada: {address}")
            # thread = threading.Thread(
            # target=handle_client,
            # args=(connection, address)
            # )

            # thread.start()
            

            
            executor.submit(handle_client,connection,address)
            print(f"Hilos activos: {threading.active_count()}")



# test en la terminal:  
# for i in {1..10}; do
#     curl -s http://127.0.0.1:8000/slow &
# done

# wait

        

