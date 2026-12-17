import time 
from concurrent.futures import ThreadPoolExecutor

def divide(a, b):
    return a / b

# def multiply(a,b):
#     time.sleep(5)
#     return a * b


with ThreadPoolExecutor(max_workers=2) as executor:

    future = executor.submit(divide, 10, 0)

    try:
        result = future.result()
    except ZeroDivisionError:
        print("No se puede dividr entre 0")
    

    print("Trabajo enviado")




# with ThreadPoolExecutor(max_workers=2) as executor:
#     future = executor.submit(multiply,5,3)

#     print("Trabajo enviado")
#     print(f"?Termino?{future.done()}")
    
#     result = future.result()

#     print(f"Resultado: {result}")

#     print(f"?Termino?: {future.done()}")