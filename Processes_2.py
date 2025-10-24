import threading
import time


def func_1(z):
    for i in range(1,11):
        print(f'{z} - {i}')
        time.sleep(1)

k = []
a = 3
for i in range(a):
    thread_1 = threading.Thread(target=func_1,args= (f'Поток - {i + 1}',))
    k.append(thread_1)
    print(f"Запущен поток {i}")
    thread_1.start()


for i in k:
    i.join()
    print(f"Завершен поток {i}")


