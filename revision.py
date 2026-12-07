print("=======Revision of python concepts===========")
print("Hello world")

#variables: is use to store and hold the values in program and different types of data types 
x=10
y=20
x,*y=10,20,30    #unpacking y holds 20 and 30 and x holds 10
print(f"{x} and {y} ")   #formatted string type conversion
*a,b,c=10,50,60,20,70   #unpacking a is [10,50,60] b is 20 and c is 70
print(f" a:{a} and b:{b} and c:{c}")

#datatypes : int ,float,string,bool,list,tuples,etcc
a,b,c,d=10,12.5,"shruthisha",True
print(type(a) , type(b), type(c) ,type(d))

#How python execute the code and work
"""
#step 1:Tokenization: it divide the word or values into small pices. ex:pyhton it divide the word into small piece p,y,t,h,o,n
#step 2:Parsing : it give a strucure and meaning of the code 
#step 3:byte code compiler : it convert python source code into  byte code
#step 4:pvm :python virtual machine is execute the byte code
#step 5:result /output

"""

#conditional statements : these statements check the condition execute desired output(true or false )
age=20                           #it print 20 bcz it check the first data(age) stored or not then move to condition
if age:
    print(20)
else:
    print(10)

name="shruthisha"               
#it print done bcz first move to if name=="ramu" false but it no assign the name variable to "summu"
#ot treat as non empty string(true) thats why it give true same apply in intger it act as non zero values are true
if name=="ramu" or "summu":
    print("done")
else:
    print("not done")

#if we acces both use [in] condition
Name="shruthisha"
if name in ("shruthish","summu"):     #it act as OR operator only. (in) means assign name==shruthish or name==summu
    print("done")
else:
    print("not done")

#nested if else condition : if statement conatin inside another  if else
a=input("enter a person name: ")
if len(a)==10:
    if a.startswith("s") and a.startswith("a"):
        print("identification is correct")
    elif a.endswith("a"):
        print("identify correct")
    else:
        print("incorrect identify")
else:
    print(f"the person name length is : {len(a)} ")

=======
if name in ("shruthish","summu"):     #it act as OR operator only (in) name==shruthish or name==summu
    print("done")
else:
    print("not done")

