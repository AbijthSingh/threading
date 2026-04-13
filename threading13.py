import threading
def numbers():
    print("numbers:",6*5)
t1 = threading.Thread(target=numbers)
t1.start()
t1.join()