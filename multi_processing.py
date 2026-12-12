#Multi processing : it is a programong technique two or more process doing work at exactly same time use CPU cores
#it also do in cuncurrently in parallelism 
import multiprocessing
import time
def task1(name):
    print(f"{name} is started")
    time.sleep(2)
    print(f"{name} is completed")

def task2(name):
    print(f"{name} is started")
    time.sleep(2)
    print(f"{nmae} is completed")

if __name__=="__main__":
    t1=multiprocessing.Process(target=task1,args=("amazon",))
    t2=multiprocessing.Process(target=task1,args=("google",))

    t1.start()
    t2.start()

    t1.join()
    t2.join()