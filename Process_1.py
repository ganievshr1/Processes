import threading
import time

def sum1():

    for i in range(1,11):
        print(i ** 2)
        time.sleep(0.1)




def sum2():


    for i in range(1,11):
        print(i ** 3)
        time.sleep(0.1)




thread1 = threading.Thread(target=sum1)
thread2 = threading.Thread(target=sum2)
print("Поток квадратов начинает работу")
thread1.start()
time.sleep(1)
print("Поток кубов начинает работу")
thread2.start()
thread1.join()
print("Поток квадратов заканчивает работу")
thread2.join()
print("Поток кубов заканчивает работу")


