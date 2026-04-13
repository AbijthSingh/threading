import threading
def hii(n1):
    if n1 % 2 == 0:
        print("even number")
def hello(n2):
    if n2 % 2 > 0:
        print("odd number")
    
num = int(input("enter a number:"))


t1 = threading.Thread(target=hii, args=(num,))
t1 = threading.Thread(target=hello, args=(num,))

t1.start()

t1.join()