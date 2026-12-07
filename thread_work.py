#Threading: it is technique that allow multiple thread to complete the tash or work concurently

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

print()
#Asynchronous programing : it is programing one event loop manage multiple task
#coroutine : it is a specific function pause the execution allow another work later resume the previous work from where it is stopped
#main key words
#1.async :create corotine function
#2.awit :waiting
#3.asyncio.run(main()):Run the event loop
#4.event loop : it asc as head(manager)

import asyncio
async def shirt(shop):                                #create the corotine function
    print(f"shirt is preparing from {shop} shop")
    await asyncio.sleep(5)                              #wait 5 sec 
    print("shirt is prepared")

async def tshirt(shop):
    print("Tshirt is preparing!!")
    await asyncio.sleep(4)
    print(f"Tshirt is preapred from {shop}")

async def main():
    await asyncio.gather(shirt("amazon"),tshirt("amazon"))       #multiple corotine work concurrently(gather)

asyncio.run(main())            #event loop start

"""use case of asynchronous and threading if use normal function it execute step by by take above example it take 9 sec 
but these are completed with only 5 sec"""

