import threading
import time

def task(name,seconds):
    print(f"Iniciando tarea {name}")

    time.sleep(seconds)

    print(f"Finalizando tarea {name}")

print("Antes de crear el hilo")

thread = threading.Thread(
    target=task,
    args=("A",5)
)


print("Hilo creado")

thread.start()
thread.join()

# thread_a = threading.Thread(
#     target=task,
#     args=("A",5)

# )

# thread_b = threading.Thread(
#     target=task,
#     args=("B",10)
# )

# task("A", 5)
# task("B", 10)

# thread_a.start()
# thread_a.join()
# thread_b.start()
# thread_b.join()

print("Programa finalizado")