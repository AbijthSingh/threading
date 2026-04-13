import threading
def greet(name):
    print("hello", name)
t1 = threading.Thread(target=greet,args=("aravi",))
t1.start()
t1.join()