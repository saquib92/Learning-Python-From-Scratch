import threading
import time


def worker(num):
    print(f"Thread {num}: starting")
    time.sleep(2)
    print(f"Thread {num}: finishing")


threads = []
for i in range(3):
    # i will go from 0 to 2, so we will have 3 threads
    thread = threading.Thread(target=worker, args=(i,))
    threads.append(thread)
    thread.start()
for thread in threads:
    thread.join()  # wait for all threads to finish

print("All threads finished.")

# the execution should have waited for 6 sec but in this case it will take only 2 sec because all threads are running in parallel
