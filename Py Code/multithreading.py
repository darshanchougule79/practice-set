# import threading
# from threading import *


# print(threading.current_thread().name)
# print(threading.current_thread().ident)
# ###----->change thread name
# threading.current_thread().name='python'
# print(threading.current_thread().name) #------->updated name

# def demo():
#     for i in range(5):
#         print('child')
# t =Thread(target=demo)
# t.start()
# for i in range(5):
#     print('parent')


#
from threading import *
import time

from numpy.version import release

#
# def display():
#     print(current_thread().name,'start')
#     time.sleep(3)
#     print(current_thread().name,'stop')
# print('total active count',active_count())
# t=Thread(target=display)
# t2=Thread(target=display)
# t3=Thread(target=display)
# t.start()
# t2.start()
# t3.start()
# print('total active count',active_count())
# t.join()
# t2.join()
# t3.join()
# print('total active count',active_count())
##

# def job():
#     print('job is loading')
# t=Thread(target=job)
# t.start()
# # print(t.daemon)
# t.setDaemon(True) ##------>it work when before the start the thread it show runtime error
#
##-------->lock() function -->beacause out will be mismacted thats way we use
#  # it hold 1-1 thread at a time and release 1-1
# l=Lock()
# def greet(name):
#     l.acquire()
#     for i in range(2):
#
#         print('hello',name)
#         time.sleep(1)
#         print(name)
#     l.release()
#
# t=Thread(target=greet,args=('virat',))
# t2=Thread(target=greet,args=('buvi',))
# t3=Thread(target=greet,args=('sk',))
# t.start()
# t2.start()
# t3.start()
# t.join()
# t2.join()
# t3.join()

#
##------->Rlock() it hold 2-2 threads and release 1-1 thread
# l=RLock()
# def demo(name):
#     l.acquire()
#     for i in range(2):
#         print("Starting " ,name)
#         time.sleep(1)
#         print(name)
#     l.release()
# t=Thread(target=demo, args=("gooo",))
# # t2=Thread(target=demo, args=("bad",))
# # t3=Thread(target=demo, args=("bye",))
# t.start()
# # t2.start()
# # t3.start()
#
##------->
# l=Semaphore(3)
# def demo(name):
#     l.acquire()
#     for i in range(2):
#         print("Starting " ,name)
#         time.sleep(1)
#         print(name)
#     l.release()
# t=Thread(target=demo, args=("gooo",))
# t2=Thread(target=demo, args=("bad",))
# t3=Thread(target=demo, args=("bye",))
# t.start()
# t2.start()
# t3.start()


















