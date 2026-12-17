import threading
import time

semaphore = threading.Semaphore(2)

def task(name):

    print(f"{name}: Esperando permiso")

    with semaphore:
        time.sleep(5)
        print(f"{name}: Permiso obtenido")


threads = []

for i in range(5):
    thread = threading.Thread(
        target=task,
        args=(f"Tarea {i + 1}",)
    )

    threads.append(thread)
    thread.start()


for thread in threads:
    thread.join()

print("Programa finalizado")