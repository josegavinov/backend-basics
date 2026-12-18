import time 
from concurrent.futures import ThreadPoolExecutor


def multiply(a,b):
    time.sleep(3)
    return a * b

def notify(future):
    print("Trabajo terminado")

    print(f"Resultado: {future.result()}")

with ThreadPoolExecutor(max_workers=2) as executor:
    # executor.submit(multiply,5,3)
    future = executor.submit(multiply,5,3)
    
    future.add_done_callback(notify)

    print("El hilo principal continua trabajando")