import threading
import time
def task():
    for i in range(3):
        print("araviiiiii...")
        time.sleep(3)

t = threading.Thread(target=task)
t.start()
t.join()