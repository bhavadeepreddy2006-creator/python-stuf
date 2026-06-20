'''
1. Race condition
2. Synchronisation
3. Lock
4. Rlock
'''

# Why we need synchronisation

'''
balance = 1000

Thread-1 -- withdraw 500
Thread-2 -- wihtdraw 700

Both are accessing the same variable
without proper control

Incorrect Balence
wrong trancsctions
data corrupt

To Avoid the above wee will use :
SYNCHRONISATION

What is Synchronisation:
It is the process of controlling access to shared resources so that only one thrad modifies at a time.

Lock:
shared resources: any varibles, files, database, object

Example:

count = 0
if multiple threads modifies count simultaneously

# Race Condition:
occures when multiple threds access and modify shred data simultaniously causing unpredictable outputs

'''

# count =  0
# count += 1
# print(count)

# # Write with thread
# import threading
# count = 0
# def increment():
#     global count
#     count += 1

# threads = []
# for i in range(1000):
#     t = threading.Thread(target=increment)
#     threads.append(t)
#     t.start()

# for t in threads:
#     t.join()

# print(count)


'''
Critical section:
code section where shared resource are accessed is called criticale section
count +=1 --->Criticale section

To avoid the race coditon?
One thread should enter critical section at a time :

The one stop solution is (Lock)

What is a lock?
Synchronization mechanism that allows only one thread to execute a critical section at a time.


Thread A acquires Lock
Other Thread will wait
Thread A releses the lock
next Thread gets lock


import threading
lock = threading.Lock()

# To apply lock on the thread
lock.acquire()

# To release lock 
lock.release()


'''

# import threading
# count = 0
# lock = threading.Lock()

# def increment():
#     global count
#     for i in range(10000):
#         lock.acquire()
#         count += 1
#         lock.release()
# t1 =  threading.Thread(target=increment)
# t2 =  threading.Thread(target=increment)
# t1.start()
# t2.start()
# t1.join()
# t2.join()
# print(count)

'''         OR          '''

# import threading
# count = 0
# lock = threading.Lock()

# def increment():
#     global count
#     for i in range(10000):

#         with lock:
#             count += 1

# t1 =  threading.Thread(target=increment)
# t2 =  threading.Thread(target=increment)
# t1.start()
# t2.start()
# t1.join()
# t2.join()
# print(count)


# Bank example:
class Bank:
    def __init__(self):
        self.balance = 1000
    
    def withdraw(self,amount):
        if self.balance >= amount:
            self.balance -= amount


# T1 = 500
# T2 = 700      negative

import threading
class Bank:
    def __init__(self):
        self.balance = 1000  
        self.lock = threading.Lock()
    def withdraw(self,amount):
        with self.lock:
            if self.balance >=amount:
                self.balance -=amount 
                print(amount,"withdrawn")
            else:
                print("insufficent balance")             
bank = Bank()
t1 = threading.Thread(target=bank.withdraw,args=(700,))
t2 = threading.Thread(target=bank.withdraw,args=(500,))
t1.start()
t2.start()
t1.join()
t2.join()
print(bank.balance)