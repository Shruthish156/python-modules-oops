#Threading: it allow program to perform multiple tasks or work concurrently 

import threading
import time
def tea():
    print("Tea is preparing")
    time.sleep(2)               #wait two second then move to next line
    print("Tea is prepared")

def coffee():
    print("Coffee is preparing")
    time.sleep(2)
    print("Coffee is prapared")

def chai():
    print("Chai is preparing")
    time.sleep(2)
    print("Chai is prepared")

#child thread creating 
t1=threading.Thread(target=tea)
t2=threading.Thread(target=coffee)
t3=threading.Thread(target=chai)

t1.start()  #start executin child thread
t2.start()

print("main threading")

#wait main thread untill completion of child thread work

t1.join()
t2.join()

print("ALL are complted")

"""flow :
first  start he execution of child threading while main threading also running when goin() is come main thread is wating 
untill completion the child thread working"""

#Asynchronous programing 