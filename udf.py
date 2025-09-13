# no argument , no return
def myfunction():
    print("hello world")
myfunction()

# with argument ,no return

def mydata(a,b):
    total=a%b
    print(total)
mydata(40,30)
    
# no argument,with return
def myFun():
     return 25*5

st = myFun()
print(st)

# with argu , with return

def myFunction(a,b):
     return a*b
st = myFunction(12,10)
print(st)


# optional parameter


def myFun(a=78,b=0):
    total=a+b
    print(total)
myFun()