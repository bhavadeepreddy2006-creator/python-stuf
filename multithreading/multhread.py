'''
join():Mains thread -- owner
        worker thread
'''

import threading
import time

# def task():
#     time.sleep(3)
#     print("Threading Finished")

# t = threading.Thread(target=task)
# t.start()
# t.join()
# print("Main thread ends here")


# Multiple threading with join
# def task(name):
#     print(name,"started")
#     time.sleep(3)
#     print(name,"finished")

# t1 = threading.Thread(target=task,args=("nani",))
# t2 = threading.Thread(target=task,args=("nari",))
# t1.start()
# t2.start()
# t1.join()
# t2.join()
# print("All threads completed")

# def task():
#     print(threading.current_thread().name,"Started")
#     time.sleep(2)
#     print(threading.current_thread().name,"finished")
# t1 = threading.Thread(target=task,name="Download thread")
# t2 = threading.Thread(target=task,name="Upload thread")
# t1.start()
# t2.start()
