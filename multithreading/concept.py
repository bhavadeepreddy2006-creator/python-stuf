'''
What is program ?
A program is a set of istructions stored on a disk

print("hello")

storing on a disk ????


python hello.py
hello

what is process?
when a program starts executing it becomes a process 
running ?
python hello.py
hello

os--Operating system

Chrome:
vscode:
spotify:
each one is a separate process


characteristics:
1. Independent
2. Separate memory
chrome:1.8GB, VS-code-500MB
3. Heavy a weight:
Memory allocaion
resource allocation
cpu scheduling


What is a thread ?
A thread is smallest unit of execution inside a process


Restarunt == process
worker inside res = threads

worker 1 - Taking the order
worker 2 - Cokking
worker 3 - Billing
worker 4 - cleaning

Visually:
process:
Chrome:
    +thread1
    +thread2
    +thread3

    process                 Thread
1. Independent              Part of process
2. Heavy weight             Light weight
3. Separate memory          Shared memory
4. Slow                     Fast
5. Expensive                Cheap
6. Communication difficult  Eassy


why threads are faster?
Threads will shre the memory 

Why process is slow ?
Process need separate memory allocation


concurrency?
teacher checking the notebooks
student A
student B
student C

concurrency:
A
B
C
A
B
C
one at a time
rapidly switching
appear simultaneously

parallelism:
cashier 1 --> customer 1
cashier 2 --> customer 2
cashier 3 --> customer 3
truly simultaneous

CPU1 --> Task a
CPU2 --> Task b
CPU3 --> Task c

A
B
A
B
A
B

parallelism:
cpu1 - AAA
cpu2 - BBB


One chef cooking:
soup
noodles
fried rice

parallelism:
Chef 1 - soup
Chef 2 - noodles
Chef 3 - fried rice

Python threads will use -- Concurency
due to GIL - Global interpreter lock

'''

# creation if threads:

# import threading

# # Function is created which do's nothing
# def display():
#     print("Hello")

# # Thread object creation
# t = threading.Thread(target= display())

# # Start Thread
# t.start()

# Multiple Threading

# import threading

# def task():
#     print("Thread is runing")

# t1 = threading.Thread(target= task)
# t2 = threading.Thread(target= task)
# t3 = threading.Thread(target= task)

# t1.start()
# t2.start()
# t3.start()

'''
Main Thread
    + t1
    + t2
    + t3

    all executes independetly
'''

# Thread with loops:

# def numbers():
#     for i in range(5):
#         print(i)

# t = threading.Thread(target=numbers)
# t.start()

# Two threads with diff task

# def even():
#     for i in range(0,10,2):
#         print("even:",i)

# def odd():
#     for i in range(1,10,2):
#         print("Odd:",i)

# t1 = threading.Thread(target=even)
# t2 = threading.Thread(target=odd)
# t1.start()
# t2.start()

''' os scheduler decides which thread to run first  '''
# import threading
# print(threading.current_thread())

# # naming of thread
# import threading
# def task():
#     print(threading.current_thread().name)
# t = threading.Thread(target=task,name="student_thread")
# t.start()

# # passing arguments
# def square(n):
#     print(n*n)

# t = threading.Thread(target=square,args=(5,))
# t.start()

# import time

# time.sleep(3)
# print("end")

import threading
import time
def task():
    for i in range(5):
        print(i)
        time.sleep(1)
t = threading.Thread(target=task)
t.start()

# Retry mechanism

# while True:
#     try:
#         connect()
