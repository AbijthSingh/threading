import threading
def square(n):
    for i in range(1,n+1):
        print(i*i)
num=int(input("enter the number:"))
t1 = threading.Thread(target=square,args=(num,))
t1.start()
t1.join()